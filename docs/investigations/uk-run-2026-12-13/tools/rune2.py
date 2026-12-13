import gzip, math, sys
# Never-purged Runecasters: shaman distance at the caster's first rune tick, ticks count, lifetime.
for d in sys.argv[1:]:
    pos, unit, ticks, purged, dead = {}, {}, {}, set(), {}
    for line in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 8:
            continue
        t = int(f[0]) / 1000
        if f[1] == "state" and f[7].startswith("pos:"):
            pos[f[2]] = tuple(map(float, f[7][4:].split(",")))
        elif f[1] == "state" and f[7].startswith("unit:"):
            kv = dict(p.split("=", 1) for p in f[7][5:].split(" ") if "=" in p)
            unit[f[2]] = tuple(map(float, kv["pos"].split(",")))
            if kv.get("alive") == "false" and f[2] not in dead:
                dead[f[2]] = t
        elif f[1] == "damage" and f[4] == "59618":
            if f[2] not in ticks:
                sh, u = pos.get("1055"), unit.get(f[2])
                ticks[f[2]] = [t, 0, math.hypot(sh[0] - u[0], sh[1] - u[1]) if sh and u else -1]
            ticks[f[2]][1] += 1
        elif f[1] == "spell" and f[4] in ("8012", "370", "30449"):
            purged.add(f[3])
    for src, (t0, n, dsh) in ticks.items():
        if src not in purged:
            print(d.split("/")[-1], "caster", src, "first", round(t0), "ticks", n, "shaman_dist %.1f" % dsh, "lived %.0f" % (dead.get(src, t0) - t0))
