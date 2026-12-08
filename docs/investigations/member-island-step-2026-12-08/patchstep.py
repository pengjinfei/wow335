# Offline check of StepOntoDestinationPatch: nearest point of the destination's (in-tile) patch to the bot within
# 4 yd of its height and 2..40 yd across. Usage: patchstep.py botx,y,z destx,y,z
import struct, sys, math, collections
sys.path.insert(0, '/Users/nowcoder/IdeaProjects/github/wow335/tools/runlab')
from replay import MMTILE_HEADER, DT_HEADER, DT_POLY
b = open('/Users/nowcoder/IdeaProjects/github/wow335/data/world/mmaps/6193033.mmtile', 'rb').read()
h = struct.unpack_from("<5iI9i3f3f3ff", b, MMTILE_HEADER); npoly, nvert = h[6], h[7]
vo = MMTILE_HEADER + DT_HEADER; verts = struct.unpack_from(f"<{nvert*3}f", b, vo); po = vo + nvert * 12
polys, neis = [], []
for i in range(npoly):
    rec = struct.unpack_from("<I6H6HHBB", b, po + i * DT_POLY); vc = rec[14]
    polys.append([(verts[v*3+2], verts[v*3], verts[v*3+1]) for v in rec[1:1+vc]])
    neis.append([n - 1 for n in rec[7:7+vc] if n and not n & 0x8000])
bot = tuple(map(float, sys.argv[1].split(','))); dst = tuple(map(float, sys.argv[2].split(',')))
def inside(pts, x, y):
    c = False
    for (x1, y1, _), (x2, y2, _) in zip(pts, pts[1:] + pts[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
start = min((i for i, p in enumerate(polys) if inside(p, dst[0], dst[1])), key=lambda i: abs(sum(v[2] for v in polys[i]) / len(polys[i]) - dst[2]))
seen, q = {start}, [start]
while q:
    u = q.pop()
    for v in neis[u]:
        if v not in seen: seen.add(v); q.append(v)
def closest(pts, x, y):
    if inside(pts, x, y):  # z from plane through first three vertices
        (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) = pts[:3]
        d = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
        a = ((y2 - y3) * (x - x3) + (x3 - x2) * (y - y3)) / d; bb = ((y3 - y1) * (x - x3) + (x1 - x3) * (y - y3)) / d
        return (x, y, a * z1 + bb * z2 + (1 - a - bb) * z3)
    best = None
    for p1, p2 in zip(pts, pts[1:] + pts[:1]):
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]; L = dx * dx + dy * dy or 1e-9
        t = max(0, min(1, ((x - p1[0]) * dx + (y - p1[1]) * dy) / L))
        c = (p1[0] + t * dx, p1[1] + t * dy, p1[2] + t * (p2[2] - p1[2]))
        if best is None or math.dist(c[:2], (x, y)) < math.dist(best[:2], (x, y)): best = c
    return best
cands = []
for i in seen:
    c = closest(polys[i], bot[0], bot[1]); across = math.dist(c[:2], bot[:2])
    if 2 <= across <= 40 and abs(c[2] - bot[2]) < 4: cands.append((across, c))
cands.sort()
onpatch = [i for i in seen if abs(closest(polys[i], bot[0], bot[1])[2] - bot[2]) < 4 and math.dist(closest(polys[i], bot[0], bot[1])[:2], bot[:2]) < 2]
print('already on the patch (1208h refuses):', bool(onpatch))
print('patch polys', len(seen), 'candidates', len(cands)); [print(round(a, 1), tuple(round(v, 1) for v in c)) for a, c in cands[:5]]
