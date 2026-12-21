"""One row per successful control. Negative delays indicate that a mob was already engaged."""
from pathlib import Path
import gzip
import json
import math
import re
import sys

spells = {'12826':'sheep','51514':'hex','10955':'shackle','9484':'shackle','9485':'shackle',
          '51724':'sap','6770':'sap','2070':'sap','11297':'sap'}


def inspect(lane, key):
    tank = int(next(row.split()[-1] for row in next((lane/'rosters').glob('*slot-0.tsv')).read_text().splitlines()
                    if row.startswith('guid\t')))
    opened, casts = {}, []
    with gzip.open(lane/'events.tsv.gz', 'rt', errors='replace') as log:
        for line in log:
            if 'creature_engage:' not in line and '\tspell\t' not in line:
                continue
            t, kind, u, v, s, _, _, x = line.rstrip('\n').split('\t', 7)
            t, u, v = int(t), int(u), int(v)
            if x.startswith('creature_engage:'):
                pos = tuple(map(float, x.split(' pos=')[1].split()[0].split(',')))
                spawn = re.search(r'spawn_id=(\d+)', x)
                opened.setdefault(u, (t, v, pos, int(spawn[1]) if spawn else 0))
            if kind == 'spell' and s in spells and 'miss=0 ' in x:
                casts.append((t, u, v, spells[s]))
    for t, caster, target, cc in casts:
        if target not in opened:
            print(lane.parent.name, lane.name, key, cc, t, target, '-', '-', '-', '-', '-')
            continue
        a, first, pos, spawn = opened[target]
        nearby = sorted((b-t, w) for i, (b, w, p, _) in opened.items() if i != target and
                        t-100 <= b < t+15000 and math.dist(p, pos) <= 15)
        def role(who):
            return 'tank' if who == tank else 'caster' if who == caster else 'other'
        print(lane.parent.name, lane.name, key, cc, t, target, spawn, a-t, role(first),
              nearby[0][0] if nearby else '-', role(nearby[0][1]) if nearby else '-')


if __name__ == '__main__':
    root = Path(sys.argv[1])
    for batch in sys.argv[2:]:
        for path in sorted((root/batch).glob('realm*/terminal.json')):
            inspect(path.parent, json.loads(path.read_text())['scenario'].split('-')[1])
