# Same check with Detour's own in-tile adjacency (dtPoly.neis); prints tile, poly, component for each point.
import glob, struct, sys, collections
sys.path.insert(0, '/Users/nowcoder/IdeaProjects/github/wow335/tools/runlab')
from replay import MMTILE_HEADER, DT_HEADER, DT_POLY
mmaps, mid = sys.argv[1], int(sys.argv[2])
pts_in = [tuple(map(float, a.split(','))) for a in sys.argv[3:]]
def inside(pts, x, y):
    c = False
    for (x1, y1, _), (x2, y2, _) in zip(pts, pts[1:] + pts[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
for path in sorted(glob.glob(f"{mmaps}/{mid:03d}????.mmtile")):
    b = open(path, 'rb').read()
    h = struct.unpack_from("<5iI9i3f3f3ff", b, MMTILE_HEADER)
    npoly, nvert = h[6], h[7]; bmin, bmax = h[18:21], h[21:24]
    if not any(bmin[2] <= x <= bmax[2] and bmin[0] <= y <= bmax[0] for x, y, _ in pts_in): continue
    vo = MMTILE_HEADER + DT_HEADER
    verts = struct.unpack_from(f"<{nvert * 3}f", b, vo); po = vo + nvert * 12
    polys, neis, ext = [], [], []
    for i in range(npoly):
        rec = struct.unpack_from("<I6H6HHBB", b, po + i * DT_POLY)
        vc = rec[14]
        polys.append([(verts[v*3+2], verts[v*3], verts[v*3+1]) for v in rec[1:1+vc]])
        neis.append([n - 1 for n in rec[7:7+vc] if n and not n & 0x8000])
        ext.append(any(n & 0x8000 for n in rec[7:7+vc]))
    comp = {}
    for s in range(npoly):
        if s in comp: continue
        q = [s]; comp[s] = s
        while q:
            u = q.pop()
            for v in neis[u]:
                if v not in comp: comp[v] = s; q.append(v)
    size = collections.Counter(comp.values()); border = collections.Counter(comp[i] for i in range(npoly) if ext[i])
    print(path.split('/')[-1], 'polys', npoly)
    for x, y, z in pts_in:
        hits = sorted((abs(sum(p[2] for p in ps) / len(ps) - z), i) for i, ps in enumerate(polys) if inside(ps, x, y))[:2]
        print(' ', (x, y, z), [(i, round(sum(p[2] for p in polys[i]) / len(polys[i]), 1), 'comp', comp[i], size[comp[i]], 'tile-border polys', border[comp[i]]) for _, i in hits])
    # Island extent and the spots where it touches the main component without a link (a step the navmesh refuses).
    isl = comp[[i for _, i in sorted((abs(sum(p[2] for p in ps) / len(ps) - pts_in[0][2]), i) for i, ps in enumerate(polys) if inside(ps, pts_in[0][0], pts_in[0][1]))][0]]
    main = max(size, key=size.get) if len(sys.argv) < 0 else comp[[i for _, i in sorted((abs(sum(p[2] for p in ps) / len(ps) - pts_in[-1][2]), i) for i, ps in enumerate(polys) if inside(ps, pts_in[-1][0], pts_in[-1][1]))][0]]
    iv = [p for i in range(npoly) if comp[i] == isl for p in polys[i]]
    print('island', isl, 'x', round(min(p[0] for p in iv)), round(max(p[0] for p in iv)), 'y', round(min(p[1] for p in iv)), round(max(p[1] for p in iv)))
    mv = [p for i in range(npoly) if comp[i] == main for p in polys[i]]
    near = collections.Counter()
    for p in iv:
        for m in mv:
            if abs(p[0]-m[0]) < 1.0 and abs(p[1]-m[1]) < 1.0:
                near[(round(p[0]), round(p[1]), round(p[2], 1), round(m[2], 1))] += 1
    for k in sorted(near)[:40]: print('  touch', k)
