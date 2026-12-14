import gzip, math, sys
# First hall fights with >=3 mobs on the tank: does a spot exist that is behind every mob on the tank
# (cleave: caster's front half, chained from the tank) and within 5 yd of at least one of them?
ALONG = sys.argv[1]
def behind_all(px, py, mobs, tx, ty):
    return all((px-x)*(tx-x) + (py-y)*(ty-y) < 0 for x, y in mobs)
res = dict(samples=0, safe_exists=0, rogue_safe=0, spread_lt180=0)
for d in sys.argv[2:]:
    al = None; U = {}; R = None
    for line in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 8: continue
        t = int(f[0]); typ, src, dst, ex = f[1], f[2], f[3], f[7]
        if typ != "state": continue
        if src == "1071" and ex.startswith("route_progress"): al = ex.split("along=")[1].split()[0]
        elif ex.startswith("unit:pos="):
            q = ex[9:].split()[0].split(","); U[src] = (float(q[0]), float(q[1]), t, dst)
        elif src == "1073" and ex.startswith("pos:"):
            q = ex[4:].split(","); R = (float(q[0]), float(q[1]))
        elif src == "1071" and ex.startswith("pos:") and al == ALONG and R:
            q = ex[4:].split(","); tx, ty = float(q[0]), float(q[1])
            mobs = [(x, y) for (x, y, ut, v) in U.values() if t - ut < 1500 and v == "1071" and math.hypot(x-tx, y-ty) < 6]
            if len(mobs) < 3: continue
            res["samples"] += 1
            angs = sorted(math.atan2(y-ty, x-tx) for x, y in mobs)
            gaps = [angs[i+1]-angs[i] for i in range(len(angs)-1)] + [angs[0] + 2*math.pi - angs[-1]]
            if max(gaps) > math.pi: res["spread_lt180"] += 1
            if behind_all(R[0], R[1], mobs, tx, ty): res["rogue_safe"] += 1
            found = False
            for i in range(-16, 17):
                for j in range(-16, 17):
                    px, py = tx + i*0.5, ty + j*0.5
                    if any(math.hypot(px-x, py-y) < 5 for x, y in mobs) and behind_all(px, py, mobs, tx, ty):
                        found = True; break
                if found: break
            if found: res["safe_exists"] += 1
print(" ".join(f"{k}={v}" for k, v in res.items()))
