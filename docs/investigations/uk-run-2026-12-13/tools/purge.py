import gzip, sys, collections
# Per batch: purge/spellsteal casts by target entry, and Rune of Flame (59617) aura applications on Runecasters.
for d in sys.argv[1:]:
    entry = {}
    casts = collections.Counter()
    for line in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 8:
            continue
        if f[1] == "state" and f[7].startswith("unit:"):
            entry[f[2]] = f[5]
        elif f[1] == "spell" and f[4] in ("8012", "370", "30449"):
            casts[(f[2], f[4], entry.get(f[3], "?"))] += 1
    for k, v in sorted(casts.items()):
        print(d, "caster", k[0], "spell", k[1], "target_entry", k[2], v)
