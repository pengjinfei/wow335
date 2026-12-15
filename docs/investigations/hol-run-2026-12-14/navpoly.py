"""Vertices of navmesh polys with a vertex within R yd (2-D) of a point. usage: navpoly.py <replay dir> x y R <mmaps dir>"""
import sys
sys.path.insert(0, sys.argv[1])
from replay import load_nav
x, y, R = map(float, sys.argv[2:5])
nav = load_nav(sys.argv[5], 602, (x - 30, y - 30, x + 30, y + 30), -50, 200)
P, i = nav["polys"], 0
while i < len(P):
    n = P[i]; q = [(P[i + 1 + 3 * k] / 10, P[i + 2 + 3 * k] / 10, P[i + 3 + 3 * k] / 10) for k in range(n)]; i += 1 + 3 * n
    if any((v[0] - x) ** 2 + (v[1] - y) ** 2 <= R * R for v in q) and max(v[2] for v in q) > 24:
        print(" ".join(f"({a:.1f},{b:.1f},{c:.1f})" for a, b, c in q))
