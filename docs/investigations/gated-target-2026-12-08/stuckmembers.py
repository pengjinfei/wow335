# Members alive and out of combat (server side), standing still (<2 yd) for >=60 s while >30 yd from the leader.
# Usage: python3 stuckmembers.py <batch>/realmN ...   (catches cos-1208c realm4: shaman 1175, 608-869 s)
import gzip, sys, math, collections
for d in sys.argv[1:]:
    pos = collections.defaultdict(dict); res = collections.defaultdict(dict); leader = None
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 8 or f[1] != 'state': continue
        t = int(f[0]) // 1000; g = f[2]; x = f[7]
        if x.startswith('pos:'):
            pos[g][t] = tuple(map(float, x[4:].split(',')[:3]))
        elif x.startswith('resource:'):
            res[g][t] = ('in_combat=true' in x, 'alive=true' in x)
        elif x.startswith('route_progress') and leader is None:
            leader = g
    out = []
    for g in pos:
        if g == leader: continue
        start = last = None
        for t in sorted(pos[g]):
            r = res[g].get(t) or res[g].get(t - 1)
            p = pos[g][t]; lp = pos[leader].get(t) or pos[leader].get(t - 1)
            ok = r == (False, True) and lp is not None and math.dist(p, lp) > 30
            if ok and start and math.dist(p, start[1]) < 2:
                last = (t, math.dist(p, lp)); continue
            if start and last[0] - start[0] >= 60: out.append((g, start[0], last[0], round(last[1])))
            start, last = ((t, p), (t, math.dist(p, lp))) if ok else (None, None)
        if start and last[0] - start[0] >= 60: out.append((g, start[0], last[0], round(last[1])))
    print(d, 'leader', leader, out)
