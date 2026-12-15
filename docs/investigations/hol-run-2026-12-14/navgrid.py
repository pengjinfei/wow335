"""ASCII coverage of the slag pit navmesh at 2-yd steps: U upper only (z>=22), L lower only, B both, . none.
usage: navgrid.py <mmaps dir> <replay dir>"""
import sys
sys.path.insert(0, sys.argv[2])
from replay import load_nav
nav = load_nav(sys.argv[1], 602, (1310, -240, 1385, -120), 10, 40)
P, polys, i = nav["polys"], [], 0
while i < len(P):
    n = P[i]; polys.append([(P[i + 1 + 3 * k] / 10, P[i + 2 + 3 * k] / 10, P[i + 3 + 3 * k] / 10) for k in range(n)]); i += 1 + 3 * n
def inside(x, y, pts):
    c = False
    for k in range(len(pts)):
        (x1, y1, _), (x2, y2, _) = pts[k], pts[k - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c
print("rows y from -128 down to -236; cols x 1316..1384")
for y in range(-128, -238, -3):
    row = ""
    for x in range(1316, 1386, 2):
        zs = [sum(p[2] for p in pts) / len(pts) for pts in polys if inside(x, y, pts)]
        lo = any(15 < z < 22 for z in zs); up = any(22 <= z < 26 for z in zs)
        row += "B" if lo and up else "L" if lo else "U" if up else ("^" if zs else ".")
    print(f"{y:5d} {row}")
