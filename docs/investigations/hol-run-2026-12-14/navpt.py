"""Heights of every navmesh poly over given 2-D points, for several mmaps dirs.
usage: navpt.py <replay dir> <x,y>[;x,y...] <mmaps dir>..."""
import sys
sys.path.insert(0, sys.argv[1])
from replay import load_nav
pts = [tuple(map(float, s.split(","))) for s in sys.argv[2].split(";")]
def inside(px, py, poly):
    c = False
    for i in range(len(poly)):
        x1, y1 = poly[i][:2]; x2, y2 = poly[i - 1][:2]
        if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1: c = not c
    return c
for d in sys.argv[3:]:
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    nav = load_nav(d, 602, (min(xs) - 5, min(ys) - 5, max(xs) + 5, max(ys) + 5), 5, 70)
    P, polys, i = nav["polys"], [], 0
    while i < len(P):
        n = P[i]; polys.append([(P[i + 1 + 3 * k] / 10, P[i + 2 + 3 * k] / 10, P[i + 3 + 3 * k] / 10) for k in range(n)]); i += 1 + 3 * n
    for x, y in pts:
        zs = sorted({round(sum(q[2] for q in p) / len(p), 1) for p in polys if inside(x, y, p)})
        print(d.rstrip("/").split("/")[-2], f"({x},{y})", zs)
