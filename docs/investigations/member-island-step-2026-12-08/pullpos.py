# Usage: python3 pullpos.py <first spawn> <other pack x,y> <other spawn> <batch>/realmN ...  (783: 126460 628.9,79.3 126457; 463: 115933 460.8,162.7 115965)
# For a pack: leader position at first engage and mean leader position 5-20 s later; distance of that to another pack.
import gzip, sys, math, collections
first = int(sys.argv[1]); other = tuple(map(float, sys.argv[2].split(','))); otherid = int(sys.argv[3])
for d in sys.argv[4:]:
    t0 = t1 = None; lp = {}; prog = None
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 8: continue
        t = int(f[0]) // 1000
        if 'creature_engage' in f[7] and 'spawn_id=' in f[7]:
            sid = int(f[7].split('spawn_id=')[1].split()[0])
            if sid == first and t0 is None: t0 = t
            if sid == otherid and t1 is None: t1 = t
        if f[1] == 'state' and 'route_progress:along=' in f[7]:
            a = float(f[7].split('along=')[1].split()[0]); p = tuple(map(float, f[7].split('pos=')[1].split()[0].split(',')[:2])); lp[t] = (a, p)
    if t0 is None: print(d[-32:], 'no engage'); continue
    at = lp.get(t0) or lp.get(t0 - 1) or lp.get(t0+1)
    later = [lp[t][1] for t in range(t0 + 5, t0 + 20) if t in lp]
    m = (sum(p[0] for p in later) / len(later), sum(p[1] for p in later) / len(later)) if later else (0, 0)
    print(f"{d[-34:]:34} progress={at[0] if at else '?':>6} leader@pull={tuple(round(v) for v in at[1]) if at else '?'} leader5-20s={tuple(round(v) for v in m)} to_other={math.dist(m, other):.0f} gap={(t1 - t0) if t1 else '-'}")
