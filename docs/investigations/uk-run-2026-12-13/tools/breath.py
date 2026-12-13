import gzip, math, sys, collections
# Flame Breath (59692) hits on non-tanks: where was the victim relative to the drake's facing, and the tank?
tot = collections.Counter()
for d in sys.argv[1:]:
    pos, unit = {}, {}
    for line in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 8:
            continue
        if f[1] == "state" and f[7].startswith("pos:"):
            pos[f[2]] = tuple(map(float, f[7][4:].split(",")))
        elif f[1] == "state" and f[7].startswith("unit:"):
            kv = dict(p.split("=", 1) for p in f[7][5:].split(" ") if "=" in p)
            unit[f[2]] = tuple(map(float, kv["pos"].split(","))) + (float(kv.get("o", 0)),)
        elif f[1] == "damage" and f[4] == "59692" and f[3] in ("1052", "1053", "1054", "1055"):
            u, v, t = unit.get(f[2]), pos.get(f[3]), pos.get("1051")
            if not (u and v and t):
                continue
            dv = math.hypot(v[0] - u[0], v[1] - u[1])
            dt = math.hypot(t[0] - u[0], t[1] - u[1])
            ang_v = math.degrees((math.atan2(v[1] - u[1], v[0] - u[0]) - math.atan2(t[1] - u[1], t[0] - u[0]) + math.pi) % (2 * math.pi) - math.pi)
            tot["hits"] += 1
            tot["victim<=5yd_from_tank"] += math.hypot(v[0] - t[0], v[1] - t[1]) <= 5
            tot["victim_within_45deg_of_tank_dir"] += abs(ang_v) <= 45
            tot["tank_farther_than_8"] += dt > 8
            print(d.split("/")[-1], f[0], "victim", f[3], "d_drake %.1f" % dv, "d_tank_drake %.1f" % dt, "angle_vs_tank %.0f" % ang_v, "victim_tank %.1f" % math.hypot(v[0] - t[0], v[1] - t[1]), "at", tuple(round(c) for c in u[:2]))
print(dict(tot))
