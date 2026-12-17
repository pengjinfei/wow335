"""Offline static line of sight on the server's collision models (vmaps), for points taken from an archive.
The same triangles replay.py draws; a ray from a + h to b + h (h = eye height, the core uses the collision height,
about 2 yd for a player). Static models only: doors and other game objects are not in vmaps.

usage: los.py <map id> x1,y1,z1 x2,y2,z2 [more pairs as x,y,z x,y,z ...] [--h 2.0]
"""
import glob, struct, sys
from pathlib import Path
ROOT = next((p for p in Path(__file__).resolve().parents if (p / "tools/runlab/replay.py").exists()),
            Path("/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216"))
sys.path.insert(0, str(ROOT / "tools/runlab"))
import replay  # noqa: E402

VMAPS = ROOT / "data/world/vmaps"


def triangles(map_id, box, zlo, zhi):
    spawns = {}
    tree = VMAPS / f"{map_id:03d}.vmtree"
    b = tree.read_bytes()
    if not b[8]:
        o = 13 + 24
        o += 4 + struct.unpack_from("<I", b, o)[0] * 4
        o += 4 + struct.unpack_from("<I", b, o)[0] * 4
        if b[o:o + 4] == b"GOBJ":
            spawns["global"] = replay._vmap_spawn(b, o + 4)[0]
    for path in sorted(glob.glob(f"{VMAPS}/{map_id:03d}_*.vmtile")):
        b = Path(path).read_bytes()
        o = 12
        for _ in range(struct.unpack_from("<I", b, 8)[0]):
            sid = struct.unpack_from("<I", b, o + 6)[0]
            spawns[sid], o = replay._vmap_spawn(b, o)
            o += 4
    out, models = [], {}
    minx, miny, maxx, maxy = box
    for flags, ipos, rot, scale, name in spawns.values():
        m = replay._euler_zyx(rot)
        path = VMAPS / (name if flags & replay.MOD_M2 else name + ".vmo")
        if not path.exists():
            continue
        if path not in models:
            models[path] = replay._vmo_groups(path)
        for verts, tris in models[path]:
            world = [(replay.VMAP_MID - (ipos[0] + m[0][0] * x + m[0][1] * y + m[0][2] * z),
                      replay.VMAP_MID - (ipos[1] + m[1][0] * x + m[1][1] * y + m[1][2] * z),
                      ipos[2] + m[2][0] * x + m[2][1] * y + m[2][2] * z)
                     for x, y, z in ((verts[i] * scale, verts[i + 1] * scale, verts[i + 2] * scale)
                                     for i in range(0, len(verts), 3))]
            for i in range(0, len(tris), 3):
                p = [world[k] for k in tris[i:i + 3]]
                if (max(v[0] for v in p) < minx or min(v[0] for v in p) > maxx or max(v[1] for v in p) < miny
                        or min(v[1] for v in p) > maxy or max(v[2] for v in p) < zlo or min(v[2] for v in p) > zhi):
                    continue
                out.append((p, name))
    return out


def hit(a, b, tri):
    """Fraction along a->b where the segment crosses tri, or None (Moller-Trumbore, both faces)."""
    d = [b[i] - a[i] for i in range(3)]
    e1 = [tri[1][i] - tri[0][i] for i in range(3)]
    e2 = [tri[2][i] - tri[0][i] for i in range(3)]
    h = (d[1] * e2[2] - d[2] * e2[1], d[2] * e2[0] - d[0] * e2[2], d[0] * e2[1] - d[1] * e2[0])
    det = e1[0] * h[0] + e1[1] * h[1] + e1[2] * h[2]
    if abs(det) < 1e-9:
        return None
    s = [a[i] - tri[0][i] for i in range(3)]
    u = (s[0] * h[0] + s[1] * h[1] + s[2] * h[2]) / det
    if u < 0 or u > 1:
        return None
    q = (s[1] * e1[2] - s[2] * e1[1], s[2] * e1[0] - s[0] * e1[2], s[0] * e1[1] - s[1] * e1[0])
    v = (d[0] * q[0] + d[1] * q[1] + d[2] * q[2]) / det
    if v < 0 or u + v > 1:
        return None
    t = (e2[0] * q[0] + e2[1] * q[1] + e2[2] * q[2]) / det
    return t if 0.0 < t < 1.0 else None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    h = float(sys.argv[sys.argv.index("--h") + 1]) if "--h" in sys.argv else 2.0
    if "--h" in sys.argv:
        args.remove(sys.argv[sys.argv.index("--h") + 1])
    map_id = int(args[0])
    pts = [tuple(map(float, a.split(","))) for a in args[1:]]
    pairs = list(zip(pts[0::2], pts[1::2]))
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; zs = [p[2] for p in pts]
    tris = triangles(map_id, (min(xs) - 2, min(ys) - 2, max(xs) + 2, max(ys) + 2), min(zs) - 2, max(zs) + h + 4)
    print(f"{len(tris)} collision triangles in the box")
    for a, b in pairs:
        a2, b2 = (a[0], a[1], a[2] + h), (b[0], b[1], b[2] + h)
        hits = sorted((t, name) for t, name in ((hit(a2, b2, tri), name) for tri, name in tris) if t is not None)
        dist = sum((a[i] - b[i]) ** 2 for i in range(3)) ** 0.5
        if hits:
            t, name = hits[0]
            print(f"{a} -> {b} dist={dist:.1f} BLOCKED at {t * dist:.1f} yd by {name} ({len(hits)} crossings)")
        else:
            print(f"{a} -> {b} dist={dist:.1f} clear")


if __name__ == "__main__":
    main()
