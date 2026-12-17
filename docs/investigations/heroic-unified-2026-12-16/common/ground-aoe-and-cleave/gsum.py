import collections, csv, sys
rows = list(csv.DictReader(open("out/ground.tsv"), delimiter="\t"))
runs = collections.Counter()
for l in open("out/runs.tsv"):
    g, b, r, s = l.split()
    runs[(g, s)] += 1
agg = collections.defaultdict(lambda: collections.Counter())
mx = collections.defaultdict(int)
for r in rows:
    k = (r["scen"], r["entry"], r["spell"], r["name"], r["r"])
    n = int(r["ticks"])
    g = r["group"]
    agg[k][g + "_stays"] += 1
    agg[k][g + "_ticks"] += n
    agg[k][g + "_dmg"] += int(r["dmg"])
    if n >= 3:
        agg[k][g + "_ge3"] += 1
        agg[k][g + "_ge3dmg"] += int(r["dmg"])
        if r["role"] == "nontank": agg[k][g + "_ge3nt"] += 1
    if n >= 5: agg[k][g + "_ge5"] += 1
    if r["died"]: agg[k][g + "_died"] += 1
    mx[k] = max(mx[k], n)
print("scen\tentry\tspell\tname\tr\truns(base/fix)\tstays b/f\tge3 b/f\tge3_nontank b/f\tge5 b/f\tmax\tge3dmg b/f\tdied b/f")
tot = collections.Counter()
for k, c in sorted(agg.items(), key=lambda kv: -(kv[1]["base_ge3"] + kv[1]["fix_ge3"])):
    for x in c: tot[x] += c[x]
    if c["base_ge3"] + c["fix_ge3"] + c["f1_ge3"] == 0: continue
    print("\t".join(k), f"{runs[('base',k[0])]}/{runs[('fix',k[0])]}", f"{c['base_stays']}/{c['fix_stays']}", f"{c['base_ge3']}/{c['fix_ge3']}",
          f"{c['base_ge3nt']}/{c['fix_ge3nt']}", f"{c['base_ge5']}/{c['fix_ge5']}", mx[k], f"{c['base_ge3dmg']}/{c['fix_ge3dmg']}", f"{c['base_died']}/{c['fix_died']}", sep="\t")
print("TOTAL", dict(tot))
per = collections.defaultdict(collections.Counter)
for k, c in agg.items():
    for x in c: per[k[0]][x] += c[x]
print("\nper scenario: stays, ge3, ge5, died (base | fix)")
for s, c in sorted(per.items(), key=lambda kv: -(kv[1]["base_ge3"] + kv[1]["fix_ge3"])):
    print(s, runs[("base", s)], runs[("fix", s)], "|", c["base_stays"], c["base_ge3"], c["base_ge5"], c["base_died"], "|", c["fix_stays"], c["fix_ge3"], c["fix_ge5"], c["fix_died"], sep="\t")
