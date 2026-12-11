"""For each Toxic Waste cast: pool pos, then per victim tick: victim pos at cast and at tick, distance to pool."""
import gzip, sys, math
f = sys.argv[1]
pos = {}; pools = []
with gzip.open(f, "rt") as fh:
    for l in fh:
        p = l.rstrip("\n").split("\t")
        if len(p) < 8: continue
        t = int(p[0])
        if p[1] == "state" and p[7].startswith("pos:"):
            pos[p[2]] = tuple(map(float, p[7][4:].split(",")[:2]))
        if p[1] == "spell" and p[4] in ("70436", "69024") and "dst=" in p[7]:
            d = tuple(map(float, p[7].split("dst=")[1].split(",")[:2]))
            snap = {k: round(math.dist(v, d), 1) for k, v in pos.items() if k in ("1116","1117","1118","1119","1120")}
            pools.append((t, d)); print(f"{t/1000:.1f} CAST on {p[3]} pool={d} dist_at_cast={snap}")
        if p[1] == "damage" and p[4] in ("70436", "69024"):
            near = min(pools, key=lambda q: math.dist(q[1], pos.get(p[3], (0, 0))))
            print(f"{t/1000:.1f}   TICK {p[3]} {p[6]} pos={pos.get(p[3])} dist_nearest_pool={math.dist(near[1], pos.get(p[3], (0,0))):.1f} pool_age={(t-near[0])/1000:.1f}s")
