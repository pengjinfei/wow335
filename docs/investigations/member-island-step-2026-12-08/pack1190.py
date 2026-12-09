# Nexus pack 1190: from the first hit on a pack-1190 spawn, each member's closest 2D approach to the pack centre over 40 s.
# Usage: python3 pack1190.py <batch>/realmN ...
import gzip, sys, math, collections
SP = {126435,126508,126509,126510,126555,126561,126566,126571,126577,126581}; C = (636.4, -208.4)
for d in sys.argv[1:]:
    t0 = None; pos = collections.defaultdict(dict); leader = None
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 8: continue
        t = int(f[0]) // 1000
        if t0 is None and f[1] == 'damage' and 'spawn_id=' in f[7] and int(f[7].split('spawn_id=')[1].split()[0]) in SP: t0 = t
        if f[1] == 'state' and f[7].startswith('pos:'): pos[f[2]][t] = tuple(map(float, f[7][4:].split(',')[:2]))
        if f[1] == 'state' and f[7].startswith('route_progress') and leader is None: leader = f[2]
    if t0 is None: print(d, 'no 1190 fight'); continue
    out = {g: round(min((math.dist(p[t], C) for t in range(t0, t0 + 40) if t in p), default=-1)) for g, p in pos.items() if g != leader}
    print(d, 't0', t0, 'closest to centre', sorted(out.values()))
