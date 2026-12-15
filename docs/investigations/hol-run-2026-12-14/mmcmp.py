"""Compare two mmaps dirs for map 602: per-dir header version, total polys, and pit layers.
usage: mmcmp.py <replay dir> <dirA> <dirB>..."""
import sys, glob, struct, collections
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import replay
H, D, P = replay.MMTILE_HEADER, replay.DT_HEADER, replay.DT_POLY
for d in sys.argv[2:]:
    tot = 0; pit = collections.Counter(); ver = set()
    for path in sorted(glob.glob(f"{d}/602????.mmtile")):
        b = Path(path).read_bytes()
        ver.add(struct.unpack_from("<4I", b, 0)[1:3])
        h = struct.unpack_from("<5iI9i3f3f3ff", b, H)
        npoly, nvert = h[6], h[7]
        verts = struct.unpack_from(f"<{nvert * 3}f", b, H + D)
        po = H + D + nvert * 12
        for i in range(npoly):
            rec = struct.unpack_from("<I6H6HHBB", b, po + i * P)
            vc, at = rec[14], rec[15]
            if at >> 6:
                continue
            tot += 1
            pts = [(verts[v * 3 + 2], verts[v * 3], verts[v * 3 + 1]) for v in rec[1:1 + vc]]
            cx = sum(p[0] for p in pts) / vc; cy = sum(p[1] for p in pts) / vc; cz = sum(p[2] for p in pts) / vc
            if 1320 <= cx <= 1375 and -230 <= cy <= -130 and 15 <= cz <= 26:
                pit[("low" if cz < 22 else "up", at & 0x3f)] += 1
    print(d, "hdr", ver, "polys", tot, "pit", dict(pit))
