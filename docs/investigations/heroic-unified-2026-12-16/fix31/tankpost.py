"""Tribunal waves: where the tank stands when a wave of protectors (27983) first shows a victim, and what the wave then does to the others.

Usage: tankpost.py DATA runs.tsv...   A wave = protectors first seen within 3 s of each other. Post = the hold (915, 355)."""
import csv, gzip, math, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import mean

D = Path(sys.argv[1])

def lane(k):
    path = D/k[0]/k[1]
    party = {}
    for f in path.glob('rosters/*slot-*.tsv'):
        guid = next(s.split()[-1] for s in f.read_text().splitlines() if s.startswith('guid\t'))
        party[guid] = int(f.stem.rsplit('slot-', 1)[1].split('-')[0])
    tank = next(g for g, s in party.items() if s == 0)
    pos, waves, seen, dmg = {}, [], set(), []
    with gzip.open(path/'events.tsv.gz', 'rt', errors='replace') as f:
        for line in f:
            c = line.rstrip('\n').split('\t')
            if len(c) < 8:
                continue
            t = int(c[0])
            if c[1] == 'state' and c[2] in party and c[7].startswith('pos:'):
                pos[c[2]] = tuple(map(float, c[7][4:].split(',')[:3]))
            elif c[1] == 'state' and c[5] == '27983' and c[7].startswith('unit:pos') and c[2] not in seen and c[3] in party:
                seen.add(c[2])
                if not waves or t - waves[-1][0] > 3000:
                    others = [math.dist(pos[g], pos[tank]) for g in pos if g != tank]
                    waves.append((t, math.dist(pos[tank][:2], (915, 355)), max(others)))
            elif c[1] == 'damage' and c[5] == '27983' and c[3] in party and c[3] != tank:
                dmg.append((t, int(c[6])))
    return [(post, far, sum(a for x, a in dmg if t <= x < t + 12000)) for t, post, far in waves]

if __name__ == '__main__':
    rows = []
    for name in sys.argv[2:]:
        keys = [(r[0], r[1]) for r in csv.reader(open(name), delimiter='\t') if len(r) > 2 and r[2] == 'hos']
        with ProcessPoolExecutor(8) as pool:
            rows += [w for r in pool.map(lane, keys) for w in r]
    print('tank off the hold', 'waves', 'someone >30 yd', 'hurt/wave', '>=10k', sep='\t')
    for lo, hi in ((0, 12), (12, 16), (16, 20), (20, 25), (25, 99)):
        g = [w for w in rows if lo <= w[0] < hi]
        if g:
            print(f'{lo}-{hi}', len(g), f'{mean(w[1] > 30 for w in g):.0%}', round(mean(w[2] for w in g)), f'{mean(w[2] >= 10000 for w in g):.0%}', sep='\t')
