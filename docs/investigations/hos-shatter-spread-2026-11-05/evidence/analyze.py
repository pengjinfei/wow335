"""Audit frozen single-boss events; positions are sampled, never inferred from MoveTo success."""
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def analyze(phase, realm):
    roles = {}
    for file in (ROOT / 'rosters' / phase / f'realm{realm}').glob('*.tsv'):
        values = dict(line.split('\t', 1) for line in file.read_text().splitlines() if '\t' in line)
        roles[int(values['guid'].split('Low: ')[1])] = values['spec']
    assert len(roles) == 5
    events = []
    for line in (ROOT / f'{phase}-realm{realm}-events.tsv').read_text().splitlines():
        row = line.split('\t', 7)
        assert len(row) == 8
        events.append(dict(zip(('ms', 'type', 'source', 'target', 'spell', 'entry', 'value', 'detail'),
                               [int(row[0]), row[1], *map(int, row[2:7]), row[7]])))
    positions, hits, deaths, coordinates = {}, [], [], []
    for e in events:
        if e['type'] == 'state' and e['source'] in roles and e['value'] == 599 and e['detail'].startswith('pos:'):
            pos = tuple(map(float, e['detail'][4:].split(',')))
            positions[e['source']] = (e['ms'], pos)
            coordinates.append(pos)
        if e['type'] == 'damage' and e['spell'] == 61547 and e['target'] in roles:
            hit = dict(ms=e['ms'], source=roles.get(e['source'], f"entry:{e['entry']}/guid:{e['source']}"),
                       target=roles[e['target']], damage=e['value'])
            a, b = positions.get(e['source']), positions.get(e['target'])
            if a and b:
                hit.update(distance_2d=round(math.dist(a[1][:2], b[1][:2]), 2),
                           position_ages_ms=[e['ms'] - a[0], e['ms'] - b[0]])
            hits.append(hit)
        if e['type'] == 'death' and e['source'] in roles:
            previous = [x for x in events if x['type'] == 'damage' and x['target'] == e['source'] and x['ms'] <= e['ms']]
            deaths.append(dict(ms=e['ms'], victim=roles[e['source']], killer=roles.get(e['target'], e['target']),
                               detail=e['detail'], last_damage=previous[-1] if previous else None))
    spread = []
    pattern = r'app_ms=(\d+) bot=(\S+) pos=\(([^)]+)\) boss_dist=([\d.]+) nearest=([\d.]+) range_rejected=(\d+) ground_rejected=(\d+) best=([-\d.]+) dest=\(([^)]+)\) moved=(true|false)'
    for line in (ROOT / f'{phase}-realm{realm}-spread.txt').read_text().splitlines():
        if not line.strip():
            continue
        match = re.search(pattern, line)
        assert match, line
        spread.append(dict(app_ms=int(match[1]), bot=match[2], pos=list(map(float, match[3].split(','))),
                           boss_distance=float(match[4]), nearest=float(match[5]), range_rejected=int(match[6]),
                           ground_rejected=int(match[7]), best=float(match[8]),
                           dest=list(map(float, match[9].split(','))), moved=match[10] == 'true'))
    duplicates = []
    for i, a in enumerate(spread):
        for b in spread[i + 1:]:
            if 0 <= b['app_ms'] - a['app_ms'] <= 100 and a['bot'] != b['bot'] and a['moved'] and b['moved'] and a['dest'] == b['dest']:
                duplicates.append([a, b])
    profile = json.loads((ROOT / f'{phase}-realm{realm}-pmon.json').read_text())
    assert profile['timeUnit'] == 'microseconds'
    pmon = [r for m in profile['metrics'] if m['type'] == 'Action' for r in m['rows'] if r['name'] == 'shatter spread']
    assert len(pmon) <= 1
    if not pmon:
        pmon = [dict(name='shatter spread', count=0, totalTime=0, avgTime=None, maxTime=None, observed=False)]
    priest = [h for h in hits if h['target'] == 'priest_disc']
    return dict(phase=phase, realm=realm, terminal=(ROOT / f'{phase}-realm{realm}-terminal.tsv').read_text().strip(),
                roles=roles, hits=hits, deaths=deaths, healer_max_single_hit=max([h['damage'] for h in priest], default=0),
                healer_pulse_totals={str(t): sum(h['damage'] for h in priest if h['ms'] == t) for t in sorted({h['ms'] for h in priest})},
                min_map599_z=min(p[2] for p in coordinates), spread_records=len(spread),
                outside35=[r for r in spread if r['boss_distance'] > 35],
                all_range_rejected=sum(r['range_rejected'] == 12 for r in spread),
                duplicate_destinations_within100ms=duplicates, pmon=pmon[0])


if __name__ == '__main__':
    reports = [analyze('s0', 7), *(analyze('s1', n) for n in range(1, 6))]
    (ROOT / 'analysis.json').write_text(json.dumps(reports, ensure_ascii=False, indent=2) + '\n')
    for r in reports:
        print(r['phase'], r['realm'], r['terminal'], 'healer_max', r['healer_max_single_hit'],
              'deaths', [(d['victim'], d['last_damage']['spell'], d['last_damage']['value']) for d in r['deaths']],
              'range12', r['all_range_rejected'], 'dup', len(r['duplicate_destinations_within100ms']), 'minZ', r['min_map599_z'])
