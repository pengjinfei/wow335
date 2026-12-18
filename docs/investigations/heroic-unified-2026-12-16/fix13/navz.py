#!/usr/bin/env python3
"""Navmesh heights along a line: for each sample point, the z of every polygon that contains it (x, y).
usage: navz.py <mmaps dir> <map> <x0> <x1> <step> <y,...> [zlo zhi]   -> one row per y, 'x:z/z' per sample ('-' = none)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "tools/runlab"))
from replay import load_nav  # noqa: E402


def polygons(mmaps, map_id, box, zlo, zhi):
    flat, out, i = load_nav(mmaps, map_id, box, zlo, zhi)["polys"], [], 0
    while i < len(flat):
        n = flat[i]
        out.append([(flat[i + 1 + 3 * k] / 10, flat[i + 2 + 3 * k] / 10, flat[i + 3 + 3 * k] / 10) for k in range(n)])
        i += 1 + 3 * n
    return out


def inside(pts, x, y):
    hit = False
    for a, b in zip(pts, pts[1:] + pts[:1]):
        if (a[1] > y) != (b[1] > y) and x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]:
            hit = not hit
    return hit


def heights(polys, x, y):
    return sorted({round(sum(p[2] for p in pts) / len(pts), 1) for pts in polys if inside(pts, x, y)})


if __name__ == "__main__":
    mmaps, map_id, x0, x1, step = sys.argv[1], int(sys.argv[2]), *map(float, sys.argv[3:6])
    ys = [float(v) for v in sys.argv[6].split(",")]
    zlo, zhi = (float(sys.argv[7]), float(sys.argv[8])) if len(sys.argv) > 8 else (-1e9, 1e9)
    polys = polygons(mmaps, map_id, (min(x0, x1) - 20, min(ys) - 20, max(x0, x1) + 20, max(ys) + 20), zlo, zhi)
    print(f"{len(polys)} polygons in the box")
    for y in ys:
        row, x = [], x0
        while x <= x1:
            row.append(f"{x:g}:{'/'.join(map(str, heights(polys, x, y))) or '-'}")
            x += step
        print(f"y={y:g}  " + " ".join(row))
