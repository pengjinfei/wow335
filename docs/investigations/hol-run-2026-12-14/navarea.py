"""Slag pit navmesh polys: area type and flags per layer (z<22 vs z>=22). usage: navarea.py <mmaps dir> <replay dir>"""
import sys, glob, struct, collections
from pathlib import Path
sys.path.insert(0, sys.argv[2])
import replay
H, D, P = replay.MMTILE_HEADER, replay.DT_HEADER, replay.DT_POLY
cnt = collections.Counter()
for path in sorted(glob.glob(f"{sys.argv[1]}/602????.mmtile")):
    b = Path(path).read_bytes()
    h = struct.unpack_from("<5iI9i3f3f3ff", b, H)
    npoly, nvert = h[6], h[7]
    verts = struct.unpack_from(f"<{nvert * 3}f", b, H + D)
    po = H + D + nvert * 12
    for i in range(npoly):
        rec = struct.unpack_from("<I6H6HHBB", b, po + i * P)
        vc, at, flags = rec[14], rec[15], rec[13]
        pts = [(verts[v * 3 + 2], verts[v * 3], verts[v * 3 + 1]) for v in rec[1:1 + vc]]
        cx = sum(p[0] for p in pts) / vc; cy = sum(p[1] for p in pts) / vc; cz = sum(p[2] for p in pts) / vc
        if 1320 <= cx <= 1375 and -230 <= cy <= -130 and 15 <= cz <= 26:
            cnt[("low" if cz < 22 else "up", at & 0x3f, flags)] += 1
            if cz < 22 and (at & 0x3f) == 1:
                print("lowground", round(cx, 1), round(cy, 1), round(cz, 1), [(round(p[0]), round(p[1])) for p in pts])
for k, v in sorted(cnt.items()):
    print(k, v)
