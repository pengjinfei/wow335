import json
import math
import re
import sys
from collections import Counter
from pathlib import Path


def guid(text):
    return int(re.search(r'Low: (\d+)', text)[1])


def pose(text):
    pattern = (r'guid=(.*?) entry=(\d+) owner=(.*?) pos=([\d.,-]+) o=([\d.-]+)'
               r' alive=(\w+) moving=(\w+) front=(\w+) dist2d=([\d.-]+)'
               r' spline_active=(\w+) spline=(\d+) end=([\d.,-]+)')
    m = re.fullmatch(pattern, text)
    assert m, text
    raw_guid, entry, owner, pos, heading, alive, moving, front, distance, active, spline, end = m.groups()
    return dict(guid=guid(raw_guid), raw_guid=raw_guid, entry=int(entry), owner=guid(owner),
                pos=list(map(float, pos.split(','))), heading=float(heading), alive=alive == 'true',
                moving=moving == 'true', front=front == 'true', distance_2d=float(distance),
                spline_active=active == 'true', spline=int(spline), end=list(map(float, end.split(','))))


def parse(path):
    records = []
    for line_number, line in enumerate(path.read_text().splitlines(), 1):
        kind = re.search(r'tribunal-cleave-(\w+)', line)[1]
        at = int(re.search(r'app_ms=(\d+)', line)[1])
        record = dict(line=line_number, kind=kind, app_ms=at)
        for label, value in re.findall(r'(\w+)=\[([^]]*)\]', line):
            record[label] = None if value == 'none' else pose(value)
        if kind in ('member', 'result'):
            record['guard_guid'] = guid(re.search(r'guard=(.*?) (?:selected|primary)=', line)[1])
        else:
            record['guard_guid'] = record['guard']['guid']
        if kind == 'member':
            record['selected_guid'] = guid(re.search(r'selected=(.*?) member=', line)[1])
        if kind == 'result':
            m = re.search(r'primary=(.*?) target=(.*?) miss=(\d+) reflect=(\d+) mask=(\d+)', line)
            assert m, line
            record.update(primary_guid=guid(m[1]), target_guid=guid(m[2]), miss=int(m[3]), reflect=int(m[4]), mask=int(m[5]))
        if kind == 'damage':
            record['amount'] = int(re.search(r'amount=(\d+)', line)[1])
        records.append(record)
    casts = []
    for record in records:
        matches = [c for c in casts if c['guard_guid'] == record['guard_guid'] and abs(record['app_ms'] - c['app_ms']) <= 50]
        assert len(matches) <= 1
        if not matches:
            casts.append(dict(guard_guid=record['guard_guid'], app_ms=record['app_ms'], records=[]))
            matches = [casts[-1]]
        matches[0]['records'].append(record)
    for cast in casts:
        selections = [r for r in cast['records'] if r['kind'] == 'select']
        cast['primary_guid'] = selections[0]['primary']['guid'] if selections and selections[0]['primary'] else None
        cast['primary_entry'] = selections[0]['primary']['entry'] if selections and selections[0]['primary'] else None
        cast['hits'] = []
        for damage in (r for r in cast['records'] if r['kind'] == 'damage'):
            victim = damage['victim']['guid']
            selected = [r for r in selections if r['selected']['guid'] == victim]
            assert len(selected) == 1, (cast, victim)
            select = selected[0]
            caster, unit, primary = select['guard'], select['selected'], select['primary']
            end_valid = unit['spline_active'] or any(unit['end'])
            dx, dy = unit['end'][0] - caster['pos'][0], unit['end'][1] - caster['pos'][1]
            delta = (math.atan2(dy, dx) - caster['heading'] + math.pi) % (2 * math.pi) - math.pi
            primary_distance = math.dist(primary['pos'][:2], unit['end'][:2]) if primary else None
            cast['hits'].append(dict(victim=victim, amount=damage['amount'], primary=victim == cast['primary_guid'],
                                     front_at_selection=unit['front'], moving_at_selection=unit['moving'],
                                     spline_active=unit['spline_active'], position=unit['pos'], end=unit['end'],
                                     end_distance=round(math.dist(unit['pos'], unit['end']), 3) if end_valid else None,
                                     end_angle_from_guard_deg=round(math.degrees(delta), 3) if end_valid else None,
                                     end_front_at_selection=abs(delta) <= math.pi / 2 if end_valid else None,
                                     end_distance_from_primary=round(primary_distance, 3) if primary_distance is not None and end_valid else None,
                                     select_line=select['line'], damage_line=damage['line']))
    return dict(counts=dict(Counter(r['kind'] for r in records)), casts=casts)


if __name__ == '__main__':
    result = parse(Path(sys.argv[1]))
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(result, indent=2) + '\n')
    print(result['counts'])
    for cast in result['casts']:
        if cast['hits']:
            print(cast['app_ms'], 'guard', cast['guard_guid'], 'primary', cast['primary_guid'], 'entry', cast['primary_entry'], cast['hits'])
