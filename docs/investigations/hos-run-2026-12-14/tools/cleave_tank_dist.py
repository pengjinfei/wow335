"""Distance from each non-tank Cleave (42724) victim to the tank at the hit, nearest 1 s position sample.
Core: a melee chain spell jumps up to 10 yd from its main target, in the caster's front half (Spell.cpp
SearchChainTargets). Usage: cleave_tank_dist.py hN/realm* ..."""
import gzip, sys, math
ds = []
for d in sys.argv[1:]:
    pos = {}
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 8: continue
        if r[1] == 'state' and r[7].startswith('pos:'):
            pos[r[2]] = tuple(map(float, r[7][4:].split(',')[:2]))
        elif r[1] == 'damage' and r[4] == '42724' and r[5] == '27983' and r[3] in ('1142', '1143', '1144', '1145'):
            if r[3] in pos and '1141' in pos: ds.append((math.dist(pos[r[3]], pos['1141']), r[3]))
ds.sort()
q = lambda p: ds[min(len(ds) - 1, int(p * len(ds)))][0]
print(f"n={len(ds)} p50={q(.5):.1f} p90={q(.9):.1f} p99={q(.99):.1f} max={ds[-1][0]:.1f} >11yd={sum(x>11 for x,_ in ds)}")
