"""Mobs that join a fight already going (5 s+) and are first damaged, single target, by a damage dealer (H5-61).

For each: had the tank hit it before (no, by definition), was another mob the tank had hit still alive (an alternative),
and what it does to the non-tanks in the next 6 s. Usage: joinfirst.py DATA 'batch glob'... ; JOBS=8.
"""
import glob, gzip, os, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

D = Path(sys.argv[1])

def lane(path):
    party = {}
    for f in path.glob('rosters/*slot-*.tsv'):
        guid = next((s.split()[-1] for s in f.read_text().splitlines() if s.startswith('guid\t')), None)
        if guid:
            party[guid] = int(f.stem.rsplit('slot-', 1)[1].split('-')[0])
    key, first, tank, last_hit, hurt = '?', {}, {}, {}, defaultdict(list)
    area, last, start, total = defaultdict(set), -99999, -99999, 0
    with gzip.open(path/'events.tsv.gz', 'rt', errors='replace') as f:
        for line in f:
            c = line.rstrip('\n').split('\t')
            if len(c) < 8:
                continue
            if key == '?' and c[1] == 'state' and c[7].startswith('pos:'):
                key = c[6]
            if c[1] != 'damage' or c[6] == '0':
                continue
            t, src, dst, amount = int(c[0]), c[2], c[3], int(c[6])
            if src in party or dst in party:
                start, last = (t if t - last > 6000 else start), t
            if src in party and dst not in party:
                hit = (t//50, src, c[4])
                area[hit].add(dst)
                last_hit[dst] = t
                first.setdefault(dst, (t, party[src], hit, t - start > 5000))
                if not party[src]:
                    tank.setdefault(dst, t)
            elif dst in party and party[dst] and src not in party:
                hurt[src].append((t, amount))
                total += amount
    rows = []
    for mob, (t, slot, hit, joined) in first.items():
        if joined and slot and len(area[hit]) == 1:
            other = any(m != mob and tt <= t and last_hit[m] > t + 500 for m, tt in tank.items())
            after = (tank[mob] - t)/1000 if mob in tank else None
            rows.append((other, after, sum(a for x, a in hurt[mob] if t <= x < t + 6000)))
    return key, rows, total

if __name__ == '__main__':
    lanes = [p for b in sys.argv[2:] for p in D.glob(b + '/realm*') if (p/'events.tsv.gz').is_file()]
    maps = defaultdict(lambda: [0, [], 0])
    with ProcessPoolExecutor(int(os.environ.get('JOBS', 8))) as pool:
        for key, rows, total in pool.map(lane, lanes):
            m = maps[key]; m[0] += 1; m[1] += rows; m[2] += total
    maps['all'] = [sum(m[0] for m in maps.values()), [r for m in maps.values() for r in m[1]], sum(m[2] for m in maps.values())]
    print('map', 'runs', 'mobs/run', 'with alternative', 'their hurt/run', 'tank hits it <=3 s', 'non-tank damage/run', sep='\t')
    for key in sorted(maps):
        n, rows, total = maps[key]
        alt = [r for r in rows if r[0]]
        soon = sum(r[1] is not None and r[1] <= 3 for r in alt)
        print(key, n, round(len(rows)/n, 1), round(len(alt)/n, 1), round(sum(r[2] for r in alt)/n), f'{soon/max(1, len(alt)):.0%}', round(total/n), sep='\t')
