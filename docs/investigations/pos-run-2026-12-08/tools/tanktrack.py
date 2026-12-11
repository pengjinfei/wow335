import gzip, sys, math
A, B = (1061.0, 103.0), (1052.0, 123.0)
def segd(p):
    ax, ay = A; bx, by = B; dx, dy = bx-ax, by-ay
    t = max(0, min(1, ((p[0]-ax)*dx + (p[1]-ay)*dy)/(dx*dx+dy*dy))); return math.dist(p, (ax+t*dx, ay+t*dy))
fight = False; last = None
with gzip.open(sys.argv[1], "rt") as fh:
    for l in fh:
        p = l.rstrip("\n").split("\t")
        if len(p) < 8: continue
        t = int(p[0])//1000
        if p[1] == "damage" and p[5] == "36658": fight = True
        if not fight: continue
        if p[1] == "spell" and p[5] == "36658" and p[4] in ("69155", "69627", "69172"):
            print(f"  {t}s tyrannus spell {p[4]} -> {p[3]}")
        if p[1] == "state" and p[2] == "1116" and p[7].startswith("pos:") and t != last and t % 3 == 0:
            last = t; q = tuple(map(float, p[7][4:].split(",")[:2])); print(f"{t}s tank {q[0]:.0f},{q[1]:.0f} seg={segd(q):.0f}")
