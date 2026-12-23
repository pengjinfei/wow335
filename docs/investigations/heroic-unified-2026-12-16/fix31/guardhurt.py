"""Per Halls of Stone run: what the Tribunal's protectors did to teammates (H5-60).

charges at a non-tank, damage to non-tanks within 8 s of the charge, all protector damage to non-tanks,
most of it in any one second on one teammate, Righteous Defense casts, and how many of its taunts landed.
"""
from concurrent.futures import ProcessPoolExecutor
import csv, gzip, sys
from pathlib import Path

def lane(path):
    guid = lambda f: next(s.split()[-1] for s in f.read_text().splitlines() if s.startswith('guid\t'))
    party = {guid(f): int(f.stem.rsplit('slot-', 1)[1].split('-')[0]) for f in path.glob('rosters/*slot-*.tsv')}
    tank = next(g for g, s in party.items() if s == 0)
    waves, last, charges, hurt, rd, landed = 0, -9999, [], [], 0, 0
    with gzip.open(path/'events.tsv.gz', 'rt') as f:
        for line in f:
            ms, kind, src, dst, spell, entry, n, x = line.split('\t', 7)
            t = int(ms)
            if entry == '27983' and x.startswith('tribunal_add_spawn:'):
                waves += t-last > 500
                last = t
            elif waves and src == tank and kind == 'spell':
                rd += spell == '31789'
                landed += spell == '31790'
            elif entry == '27983' and dst in party and dst != tank and waves:
                if kind == 'spell' and spell == '22120':
                    charges.append((t, src))
                elif kind == 'damage' and int(n) > 0:
                    hurt.append((t, src, dst, int(n)))
    after = sum(n for t, s, _, n in hurt if any(s == c and u <= t <= u+8000 for u, c in charges))
    peak = max((sum(m for u, _, e, m in hurt if e == d and t <= u <= t+1000) for t, _, d, _ in hurt), default=0)
    return path.parent.name, path.name, waves, len(charges), after, sum(h[3] for h in hurt), peak, rd, landed

if __name__ == '__main__':
    lanes = [Path(sys.argv[1])/r['batch']/r['lane'] for p in sys.argv[2:] for r in csv.DictReader(open(p), delimiter='\t') if r['key'] == 'hos']
    print('batch lane waves charges afterCharge guardHurt peak1s rd landed'.replace(' ', '\t'))
    with ProcessPoolExecutor(8) as pool:
        rows = list(pool.map(lane, lanes))
    for r in rows:
        print(*r, sep='\t')
    w = sum(r[2] for r in rows)
    print('total', len(rows), w, *(f'{sum(r[i] for r in rows)/w:.2f}/wave' for i in (3, 4, 5)), max(r[6] for r in rows),
          *(f'{sum(r[i] for r in rows)/w:.2f}/wave' for i in (7, 8)), sep='\t')
