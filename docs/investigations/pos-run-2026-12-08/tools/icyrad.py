"""Icy Blast patch radius from data: for each 69628 tick on a player, distance to the nearest Icy Blast (69232) dst cast in the last 60 s."""
import gzip, sys, math, re, collections
hist = collections.Counter(); far = 0
for f in sys.argv[1:]:
    pos = {}; casts = []
    with gzip.open(f, "rt") as fh:
        for l in fh:
            p = l.rstrip("\n").split("\t")
            if len(p) < 8: continue
            ms = int(p[0]); d = p[7]
            if d.startswith("pos:") and p[2] in ("1116","1117","1118","1119","1120"):
                pos[p[2]] = tuple(map(float, d[4:].split(",")[:2]))
            elif p[1] == "spell" and p[4] == "69232":
                m = re.search(r"dst=([-\d.]+),([-\d.]+)", d)
                if m: casts.append((ms, float(m.group(1)), float(m.group(2))))
            elif p[1] == "damage" and p[4] == "69628" and p[3] in pos:
                live = [(x, y) for t, x, y in casts if ms - 60000 < t < ms]
                if not live: continue
                dmin = min(math.dist(pos[p[3]], c) for c in live)
                hist[int(dmin)] += 1
print(sorted(hist.items()))
