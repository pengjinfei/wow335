"""Offline static LOS against server vmap collision triangles (same blind spot as .raidtest los: no gameobjects)."""
import sys, base64, array, math
sys.path.insert(0, "tools/runlab")
import replay
ROOT = "/Users/nowcoder/IdeaProjects/github/wow335"
s = replay.load_scene(ROOT + "/data/world/vmaps", None, 608, (1880, 780, 1950, 870), 30, 70)
pos = array.array("f", base64.b64decode(s["pos"])); idx = array.array("I", base64.b64decode(s["idx"]))
T = [tuple(tuple(pos[k*3:k*3+3]) for k in idx[i:i+3]) for i in range(0, len(idx), 3)]
print("tris", len(T))
def hit(a, b):
    d = [b[i]-a[i] for i in range(3)]; best = None
    for v0, v1, v2 in T:
        e1 = [v1[i]-v0[i] for i in range(3)]; e2 = [v2[i]-v0[i] for i in range(3)]
        p = (d[1]*e2[2]-d[2]*e2[1], d[2]*e2[0]-d[0]*e2[2], d[0]*e2[1]-d[1]*e2[0])
        det = e1[0]*p[0]+e1[1]*p[1]+e1[2]*p[2]
        if abs(det) < 1e-9: continue
        t = [a[i]-v0[i] for i in range(3)]
        u = (t[0]*p[0]+t[1]*p[1]+t[2]*p[2])/det
        if u < 0 or u > 1: continue
        q = (t[1]*e1[2]-t[2]*e1[1], t[2]*e1[0]-t[0]*e1[2], t[0]*e1[1]-t[1]*e1[0])
        v = (d[0]*q[0]+d[1]*q[1]+d[2]*q[2])/det
        if v < 0 or u+v > 1: continue
        w = (e2[0]*q[0]+e2[1]*q[1]+e2[2]*q[2])/det
        if 0.001 < w < 0.999 and (best is None or w < best): best = w
    return best
def ground(x, y, top=60):
    w = hit((x, y, top), (x, y, 30)); return None if w is None else top-(top-30)*w
F = (1917.5, 829.0)
for name, (x, y) in {"fight": F, "A": (1929, 828), "B": (1927, 824), "C": (1930, 831), "D": (1926, 828), "E": (1932, 826),
                     "N1": (1920, 843), "N2": (1914, 846), "boss-cell": (1907, 842)}.items():
    g = ground(x, y); gf = ground(*F)
    out = []
    for h in (2.0, 1.0):
        w = hit((x, y, g+h), (F[0], F[1], gf+h)) if g is not None else "?"
        out.append(f"eye+{h}: {'clear' if w is None else 'BLOCKED at %.2f' % w}")
    d = math.dist((x, y, g or 0), (F[0], F[1], gf))
    print(f"{name:9s} ({x},{y}) ground {g and round(g,1)} dist3d {d:.1f} | "+" | ".join(out))
