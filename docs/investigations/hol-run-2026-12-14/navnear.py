"""Navmesh polys whose centroid lies within R yd (2-D) of a point: centroid and z. usage: navnear.py <replay dir> x y R <mmaps dir>"""
import sys
sys.path.insert(0, sys.argv[1])
from replay import load_nav
x, y, R = map(float, sys.argv[2:5])
nav = load_nav(sys.argv[5], 602, (x - R - 20, y - R - 20, x + R + 20, y + R + 20), -50, 200)
P, i, out = nav["polys"], 0, []
while i < len(P):
    n = P[i]; q = [(P[i + 1 + 3 * k] / 10, P[i + 2 + 3 * k] / 10, P[i + 3 + 3 * k] / 10) for k in range(n)]; i += 1 + 3 * n
    cx, cy, cz = (sum(v[j] for v in q) / n for j in range(3))
    if (cx - x) ** 2 + (cy - y) ** 2 <= R * R: out.append((round(cz, 1), round(cx, 1), round(cy, 1)))
print(len(out), sorted(out)[:40])
