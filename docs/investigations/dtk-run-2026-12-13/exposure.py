import gzip, math, sys
# Per member, in fights with >=3 mobs on the tank in one route segment: distance to the tank, and exposure to a cleave
# chained from the tank (within 10 yd of the tank and in the front half of some mob on the tank).
ALONG = sys.argv[1]
S = {m: dict(n=0, exposed=0, d=[]) for m in ("1072", "1073", "1074", "1075")}
for d in sys.argv[2:]:
    al = None; U = {}; P = {}
    for line in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 8: continue
        t = int(f[0]); typ, src, dst, ex = f[1], f[2], f[3], f[7]
        if typ != "state": continue
        if src == "1071" and ex.startswith("route_progress"): al = ex.split("along=")[1].split()[0]
        elif ex.startswith("unit:pos="):
            q = ex[9:].split()[0].split(","); U[src] = (float(q[0]), float(q[1]), t, dst)
        elif src in S and ex.startswith("pos:"):
            q = ex[4:].split(","); P[src] = (float(q[0]), float(q[1]))
        elif src == "1071" and ex.startswith("pos:") and al == ALONG:
            q = ex[4:].split(","); tx, ty = float(q[0]), float(q[1])
            mobs = [(x, y) for (x, y, ut, v) in U.values() if t - ut < 1500 and v == "1071" and math.hypot(x-tx, y-ty) < 6]
            if len(mobs) < 3: continue
            for m, (px, py) in P.items():
                dd = math.hypot(px-tx, py-ty); s = S[m]; s["n"] += 1; s["d"].append(dd)
                if dd < 10 and any((px-x)*(tx-x) + (py-y)*(ty-y) > 0 for x, y in mobs): s["exposed"] += 1
names = {"1072": "priest", "1073": "rogue", "1074": "mage", "1075": "shaman"}
for m, s in S.items():
    d = sorted(s["d"]); q = lambda p: d[int(p*(len(d)-1))] if d else 0
    print(f"{names[m]:7} samples={s['n']} exposed={100*s['exposed']/max(s['n'],1):.0f}% dist_to_tank p25={q(.25):.1f} p50={q(.5):.1f} p75={q(.75):.1f}")
