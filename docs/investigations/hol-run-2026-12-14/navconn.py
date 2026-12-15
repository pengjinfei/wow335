"""Navmesh connectivity of a map's route: union-find over poly neighbours (in-tile links, and tile-border portals
matched by shared border line, overlapping span and height within 2 yd). Prints each route point's component and
height gap to its poly; points in a component other than the entrance's are cut off.
usage: navconn.py <replay dir> <mmaps dir> <route> [map=602]"""
import sys, glob, struct, re, collections
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import replay
H, D, P = replay.MMTILE_HEADER, replay.DT_HEADER, replay.DT_POLY
mm, route = sys.argv[2], sys.argv[3]
mapid = int(sys.argv[4]) if len(sys.argv) > 4 else 602
polys, parent, portals = [], [], collections.defaultdict(list)
def find(a):
    while parent[a] != a:
        parent[a] = parent[parent[a]]; a = parent[a]
    return a
def union(a, b):
    a, b = find(a), find(b)
    if a != b: parent[a] = b
for path in sorted(glob.glob(f"{mm}/{mapid:03d}????.mmtile")):
    b = Path(path).read_bytes()
    h = struct.unpack_from("<5iI9i3f3f3ff", b, H)
    npoly, nvert = h[6], h[7]
    verts = struct.unpack_from(f"<{nvert * 3}f", b, H + D)
    po, base = H + D + nvert * 12, len(polys)
    recs = [struct.unpack_from("<I6H6HHBB", b, po + i * P) for i in range(npoly)]
    for i, rec in enumerate(recs):
        vc = rec[14]
        pts = [(verts[v * 3 + 2], verts[v * 3], verts[v * 3 + 1]) for v in rec[1:1 + vc]]
        polys.append((pts, rec[15] >> 6))
        parent.append(len(parent))
    for i, rec in enumerate(recs):
        vc, pts = rec[14], polys[base + i][0]
        for k, n in enumerate(rec[7:7 + vc]):
            if n == 0:
                continue
            if not n & 0x8000:
                union(base + i, base + n - 1)
                continue
            (x1, y1, z1), (x2, y2, z2) = pts[k], pts[(k + 1) % vc]
            if abs(x1 - x2) < 0.05:
                key, lo, hi = ("x", round(x1, 1)), min(y1, y2), max(y1, y2)
            elif abs(y1 - y2) < 0.05:
                key, lo, hi = ("y", round(y1, 1)), min(x1, x2), max(x1, x2)
            else:
                continue
            portals[key].append((lo, hi, (z1 + z2) / 2, base + i, path))
for key, es in portals.items():
    es.sort()
    for a in range(len(es)):
        for c in range(a + 1, len(es)):
            if es[c][0] >= es[a][1] - 0.01:
                break
            if es[c][4] != es[a][4] and abs(es[c][2] - es[a][2]) < 2.0:
                union(es[a][3], es[c][3])
def inside(x, y, pts):
    c = False
    for k in range(len(pts)):
        (x1, y1, _), (x2, y2, _) = pts[k], pts[k - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c
points = []
for line in Path(route).read_text().splitlines():
    body = line.partition("#")[0]; f = body.split()
    if len(f) >= 5 and f[0] in ("node", "pack", "boss"):
        if f[0] == "node":
            points.append((f"node {f[1]}", *map(float, f[2:5])))
        for k in ("hold", "from", "fight"):
            m = re.search(rf"\b{k}=(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)", body)
            if m:
                points.append((f"{f[0]} {f[1]} {k}", *map(float, m.groups())))
comp_of, sizes = {}, collections.Counter(find(i) for i in range(len(polys)))
for name, x, y, z in points:
    best = None
    for i, (pts, off) in enumerate(polys):
        if off or not inside(x, y, pts):
            continue
        pz = sum(p[2] for p in pts) / len(pts)
        if best is None or abs(pz - z) < abs(best[1] - z):
            best = (i, pz)
    comp_of[name] = (find(best[0]), round(best[1] - z, 1)) if best else (None, None)
main = comp_of[points[0][0]][0]
bad = [(n, c, dz) for n, (c, dz) in comp_of.items() if c != main or dz is None or abs(dz) > 3]
print(f"{mm}: polys={len(polys)} route points={len(points)} entrance component size={sizes[main]}")
for n, c, dz in bad:
    print("  OFF", n, "component", c, "size", sizes.get(c), "dz", dz)
