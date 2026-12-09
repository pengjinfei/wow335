"""Garfrost fights: estimated rock spots (positions of players hit by 70851) vs boss track. usage: rocks.py events.tsv.gz"""
import gzip, sys, math
pos = {}; boss = None; rocks = []; last = 0
with gzip.open(sys.argv[1], "rt") as fh:
    for l in fh:
        p = l.rstrip("\n").split("\t")
        if len(p) < 8: continue
        ms = int(p[0]); d = p[7]
        if d.startswith("pos:") and p[2] in ("1116", "1117", "1118", "1119", "1120"):
            pos[p[2]] = tuple(map(float, d[4:].split(",")[:2]))
        elif p[5] == "36494" and d.startswith("unit:pos="):
            boss = tuple(map(float, d[9:].split(" ")[0].split(",")[:2]))
            if ms - last > 8000:
                last = ms
                print(f"{ms/1000:.0f}s boss={boss[0]:.0f},{boss[1]:.0f} rocks_dist=" +
                      ",".join(f"{math.dist(boss, r):.0f}" for r in rocks))
        elif p[1] == "damage" and p[4] == "70851" and p[3] in pos and int(p[6] or 0) > 0:
            r = pos[p[3]]
            if all(math.dist(r, q) > 6 for q in rocks):
                rocks.append(r); print(f"{ms/1000:.0f}s rock~{r[0]:.0f},{r[1]:.0f}")
