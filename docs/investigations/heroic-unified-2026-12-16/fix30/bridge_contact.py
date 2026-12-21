"""Low positions around the Gundrak bridge. Times relative to rhino engagement, before and after landing separated."""
from pathlib import Path
import gzip
import sys
import re
from collections import defaultdict


def inspect(lane):
    roles = {}
    for r in lane.glob('rosters/*-slot-*.tsv'):
        fields = dict(x.split('\t', 1) for x in r.read_text().splitlines() if '\t' in x)
        roles[int(fields['guid'].split()[-1])] = fields['spec'].split('_')[0]
    tank, = [u for u in roles if roles[u] == 'paladin']
    pos, landed, active, casts = {}, {}, {}, defaultdict(list)
    low = defaultdict(list)
    start = reach = None
    selected = '-'
    with gzip.open(lane/'events.tsv.gz', 'rt') as f:
        for line in f:
            ms, kind, a, b, sid, _, _, x = line.split('\t', 7)
            t, u = int(ms), int(a)
            if start is None and 'creature_engage:' in x and 'spawn_id=127207 ' in x:
                start = t
                initial = [roles[g] for g, p in pos.items() if p[2] < 114]
            if start is not None and t-start > 90000:
                break
            if u not in roles:
                continue
            if x.startswith('resource:'):
                active[u] = 'in_combat=true' in x
            if x.startswith('tank_state:'):
                selected = x.split(' entry=')[1].split()[0] if ' entry=' in x else '-'
            if 'A:reach melee - OK' in x:
                reach = t
            if kind == 'spell' and 'cast_ms=' in x:
                duration = int(re.search(r'cast_ms=(\d+)', x)[1])
                if duration:
                    casts[u].append((t-duration, t, sid))
            if not x.startswith('pos:'):
                continue
            p = tuple(map(float, x[4:].split(',')[:3]))
            last = pos.get(u)
            pos[u] = p
            if start is None:
                continue
            X, Y, Z = p
            if X >= 1800 and Z >= 117:
                landed.setdefault(u, t)
            if 1750 <= X <= 1810 and 730 <= Y <= 765 and Z < 114:
                low[(u, u in landed)].append((t, X, Y, Z, last, active.get(u), selected, reach))
    if start is None:
        return
    print(lane.parent.name, lane.name, 'all', start, len(landed), len(initial), len(low))
    for (u, after), rows in low.items():
        t, X, Y, Z, last, combat, target, reach = rows[0]
        nearby = [sid for a, b, sid in casts[u] if b >= t-2000 and a <= t]
        print(lane.parent.name, lane.name, roles[u], t, t-start, int(after), len(rows), int(combat), X, Y, Z,
              last[2], target, t-reach if reach else '-', ','.join(nearby) or '-')


if __name__ == '__main__':
    root = Path(sys.argv[1])
    for b in sys.argv[2:]:
        for run in sorted((root/b).glob('realm*/terminal.json')):
            if 'heroic-gd-' in run.read_text():
                inspect(run.parent)
