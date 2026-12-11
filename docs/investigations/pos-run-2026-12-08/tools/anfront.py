import gzip, math, sys, collections
base = sys.argv[1]
tot = collections.Counter(); front = collections.Counter()
for b in ("xd_an", "xd_anb"):
    for r in range(1, 9):
        boss = None; pos = {}
        for line in gzip.open(f"{base}/{b}/batch/realm{r}/events.tsv.gz", "rt"):
            f = line.rstrip("\n").split("\t")
            if len(f) < 8: continue
            x = f[7]
            if x.startswith("unit:") and f[2] and "hp=" in x and "/512278" in x:
                kv = dict(p.split("=", 1) for p in x[5:].split(" ") if "=" in p)
                if kv.get("combat") != "true": boss = None; continue
                bx, by, bz = map(float, kv["pos"].split(",")); boss = (bx, by, float(kv["o"]))
                for g, (px, py) in pos.items():
                    d = math.hypot(px - bx, py - by)
                    ang = abs((math.atan2(py - by, px - bx) - boss[2] + math.pi) % (2 * math.pi) - math.pi)
                    tot[(b, g)] += 1
                    if d < 20 and ang < math.radians(60): front[(b, g)] += 1
            elif x.startswith("pos:") and f[2] in ("1072", "1073", "1074", "1075"):
                px, py, _ = map(float, x[4:].split(",")); pos[f[2]] = (px, py)
for k in sorted(tot): print(k, tot[k], f"{100*front[k]/tot[k]:.1f}%")
