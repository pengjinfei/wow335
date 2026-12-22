"""Count Sjonnir ring hits per sampled channel. Include absorbs and both endpoints."""
import gzip
import json
import math
from pathlib import Path
import sys


def examine(lane):
    roles = {}
    for f in lane.glob('rosters/*-slot-*.tsv'):
        r = dict(line.split('\t', 1) for line in f.read_text().splitlines() if '\t' in line)
        roles[r['guid'].split()[-1]] = r['spec'].split('_')[0]
    channels, hits, ranges, dispels = [], [], [], []
    positions = {}
    with gzip.open(lane/'events.tsv.gz', 'rt') as stream:
        for line in stream:
            ms, kind, src, dst, spell, entry, value, detail = line.split('\t', 7)
            t = int(ms)
            role = roles.get(src)
            if role in ('priest', 'paladin') and detail.startswith('pos:'):
                positions[role] = t, tuple(map(float, detail.split(':')[1].split(',')))
                if len(positions) == 2:
                    (a, p), (b, q) = positions.values()
                    if abs(a-b) < 100:
                        ranges.append((t, math.dist(p, q)))
            if role == 'priest' and kind == 'spell' and spell == '988':
                dispels.append(t)
            if entry != '27978':
                continue
            if detail.startswith('unit:pos=') and 'casting=' in detail:
                cast = detail.split('casting=')[1].split()[0]
                if cast in ('59848', '59861'):
                    if not channels or channels[-1][0] != cast or t-channels[-1][2] > 2000:
                        channels.append([cast, t, t])
                    channels[-1][2] = t
            if kind == 'damage' and spell == '59849' and dst in roles:
                hits.append((t, roles[dst], int(value)))
    for spell, start, end in channels:
        window = [(role, dmg) for t, role, dmg in hits if start-1100 <= t <= end+1100]
        rogue = [dmg for role, dmg in window if role == 'rogue']
        yield [spell, start, end, len(rogue), sum(rogue), sum(r == 'paladin' for r,d in window),
               sum(r not in ('rogue','paladin') for r,d in window),
               round(max((d for t,d in ranges if start-100 <= t <= end+100), default=-1), 1),
               sum(start-1100 <= t <= end+1100 for t in dispels)]


if __name__ == '__main__':
    print('batch lane spell firstMs lastMs rogueHits rogueDamage tankHits rangedHits maxHealDist dispel988'.replace(' ', '\t'))
    for batch in sys.argv[2:]:
        root = Path(sys.argv[1])/batch
        assert (root/'closure.json').exists()
        for p in sorted(root.glob('realm*/terminal.json')):
            if json.loads(p.read_text())['scenario'] != 'heroic-hos-run-h5g':
                continue
            rows = list(examine(p.parent))
            if batch == 'hfull561' and p.parent.name == 'realm8':
                assert any(r[0] == '59861' and r[3:5] == [6, 15876] for r in rows)
            for row in rows:
                print(batch, p.parent.name, *row, sep='\t')
