"""Toxic Waste ticks split by Ick alive/dead (36476 unit state) and by victim distance to the pool that cast nearest (live pools only)."""
import gzip, sys, math, collections
from pathlib import Path
for b in sys.argv[1:]:
    c = collections.Counter(); dists = []
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        pos = {}; pools = []; ick_alive = True
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                t = int(p[0])
                if p[1] == "state" and p[7].startswith("pos:"): pos[p[2]] = tuple(map(float, p[7][4:].split(",")[:2]))
                if p[1] == "state" and p[5] == "36476" and "alive=" in p[7]: ick_alive = "alive=true" in p[7]
                if p[1] == "spell" and p[4] in ("70436", "69024") and "dst=" in p[7]:
                    pools.append((t, tuple(map(float, p[7].split("dst=")[1].split(",")[:2]))))
                if p[1] == "damage" and p[4] in ("70436", "69024"):
                    live = [q for q in pools if t - q[0] < 10500]
                    d = min((math.dist(q[1], pos.get(p[3], (0, 0))) for q in live), default=99)
                    c["alive" if ick_alive else "dead"] += 1; dists.append(round(d))
    print(b, dict(c), "dist histogram", sorted(collections.Counter(dists).items()))
