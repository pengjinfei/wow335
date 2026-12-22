"""Slag pit, by run. Bounding box from hol-run-2026-12-14/pithole.py. Count samples, not elapsed seconds."""
from collections import Counter
import gzip
import json
from pathlib import Path
import sys


def scan(lane):
    roles = {}
    for roster in lane.glob('rosters/*-slot-*.tsv'):
        fields = dict(line.split('\t', 1) for line in roster.read_text().splitlines() if '\t' in line)
        roles[fields['guid'].split()[-1]] = fields['spec'].split('_')[0]
    assert len(roles) == 5 and 'paladin' in roles.values() and 'priest' in roles.values()
    under, deaths, res = Counter(), [], []
    layer = {}
    split = 0
    with gzip.open(lane/'events.tsv.gz', 'rt') as stream:
        for line in stream:
            ms,kind,source,target,spell,entry,value,detail = line.split('\t',7)
            if source not in roles:
                continue
            role = roles[source]
            if detail.startswith('pos:'):
                x,y,z = map(float,detail[4:].split(','))
                in_pit = 1320 < x < 1370 and -215 < y < -130
                lower = in_pit and 17 < z < 22
                layer[role] = (int(ms), lower)
                under[role] += lower
                if role == 'shaman' and in_pit and 22.3 < z < 24.3:
                    split += all(k in layer and 0 <= int(ms)-layer[k][0] < 100
                                 and layer[k][1] for k in ('paladin','priest'))
            elif kind == 'death' and 'unit_pos=' in detail:
                x,y,z = map(float,detail.split('unit_pos=')[1].split()[0].split(','))
                if 1320 < x < 1370 and -215 < y < -130 and 17 < z < 25:
                    deaths.append(f'{role}@{ms}')
            elif kind == 'spell' and spell == '21169':
                res.append(ms)
    return [under[k] for k in ('paladin','priest','rogue','mage','shaman')] + [split, ','.join(deaths) or '-', ','.join(res) or '-']


if __name__ == '__main__':
    root = Path(sys.argv[1])
    print('batch lane paladin priest rogue mage shaman split pitDeath selfRes'.replace(' ', '\t'))
    for terminal in sorted(root.glob('*/realm*/terminal.json')):
        lane = terminal.parent
        if len(sys.argv) > 2 and lane.parent.name not in sys.argv[2:]:
            continue
        if json.loads(terminal.read_text())['scenario'] != 'heroic-hol-run-h5g' or not (lane/'events.tsv.gz').is_file():
            continue
        print(lane.parent.name, lane.name, *scan(lane), sep='\t')
