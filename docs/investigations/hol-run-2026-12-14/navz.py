"""Navmesh polygons over the slag pit: for sample points, the heights of every poly containing the point (2-D),
from the mmtiles. usage: navz.py <mmaps dir>"""
import sys
sys.path.insert(0, sys.argv[2] if len(sys.argv) > 2 else ".")
from replay import load_nav
nav = load_nav(sys.argv[1], 602, (1320, -230, 1375, -130), 10, 40)
P, polys = nav["polys"], []
i = 0
while i < len(P):
    n = P[i]; pts = [(P[i + 1 + 3 * k] / 10, P[i + 2 + 3 * k] / 10, P[i + 3 + 3 * k] / 10) for k in range(n)]
    polys.append(pts); i += 1 + 3 * n

def inside(x, y, pts):
    c = False
    for k in range(len(pts)):
        (x1, y1, _), (x2, y2, _) = pts[k], pts[k - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c

zs_all = sorted(round(sum(p[2] for p in pts) / len(pts), 1) for pts in polys)
print("polys", len(polys), "centroid z histogram:", {z: zs_all.count(z) for z in sorted(set(round(z) for z in zs_all))} if False else
      {int(z): sum(1 for v in zs_all if int(v) == int(z)) for z in sorted(set(int(v) for v in zs_all))})
for x, y in [(1347, -207), (1343, -203), (1345, -209), (1343, -200), (1340, -180), (1350, -190), (1336, -158), (1348, -186)]:
    hits = [sorted(round(p[2], 1) for p in pts) for pts in polys if inside(x, y, pts)]
    print((x, y), "poly vertex z:", hits)
