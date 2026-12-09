# Per run: which members ever stood on AK navmesh island comp 251 (tile 6193033), first/last time there.
import glob, struct, sys, gzip, collections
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
isl, q = {2234}, [2234]
while q:
    u = q.pop()
    for v in neis[u]:
        if v not in isl: isl.add(v); q.append(v)
ip = [polys[i] for i in isl]
def inside(pts, x, y):
    c = False
    for (x1, y1, _), (x2, y2, _) in zip(pts, pts[1:] + pts[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def on_island(x, y, z):
    if not (533 <= x <= 656 and -816 <= y <= -740 and z < 0.5): return False
    return any(inside(p, x, y) and abs(sum(v[2] for v in p) / len(p) - z) < 2.5 for p in ip)
for d in sys.argv[1:]:
    seen = {}
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 8 or not f[7].startswith('pos:'): continue
        x, y, z = map(float, f[7][4:].split(',')[:3])
        if on_island(x, y, z):
            t = int(f[0]) // 1000; g = f[2]
            s = seen.setdefault(g, [t, t, 0]); s[1] = t; s[2] += 1
    print(d, {g: tuple(v) for g, v in sorted(seen.items())})
