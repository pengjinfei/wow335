import gzip, sys, collections
# Rune of Flame: per Runecaster (src of 59618), ticks, first tick, first purge/spellsteal on it, death time.
tot = collections.Counter()
for d in sys.argv[1:]:
    ticks = collections.defaultdict(list)
    purge = {}
    dead = {}
    for line in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 8:
            continue
        t = int(f[0]) / 1000
        if f[1] == "damage" and f[4] == "59618":
            ticks[f[2]].append((t, f[3], int(f[6])))
        elif f[1] == "spell" and f[4] in ("8012", "370", "30449") and f[3] not in purge:
            purge[f[3]] = t
        elif f[1] == "state" and f[7].startswith("unit:") and "alive=false" in f[7] and f[2] not in dead:
            dead[f[2]] = t
    for src, ts in ticks.items():
        first = ts[0][0]
        dmg = sum(x[2] for x in ts if x[1] != "1051")
        p = purge.get(src)
        tot["casters"] += 1
        tot["nontank_dmg"] += dmg
        if p is not None and p >= first:
            tot["purged_after_first_tick"] += 1
            tot["dmg_before_purge"] += sum(x[2] for x in ts if x[1] != "1051" and x[0] <= p)
        elif p is not None:
            tot["purged_before_first_tick"] += 1
        else:
            tot["never_purged"] += 1
            tot["dmg_never_purged"] += dmg
print(dict(tot))
