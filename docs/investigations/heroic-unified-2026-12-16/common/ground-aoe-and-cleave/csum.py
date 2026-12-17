import collections, csv, subprocess, sys
rows = list(csv.DictReader(open("out/cleave.tsv"), delimiter="\t"))
runs = collections.Counter()
for l in open("out/runs.tsv"):
    g, b, r, s = l.split(); runs[(g, s)] += 1
ents = sorted({r["entry"] for r in rows})
q = "SELECT entry,name FROM creature_template WHERE entry IN (%s)" % ",".join(ents)
out = subprocess.run(["/opt/homebrew/opt/mysql@8.4/bin/mysql", "--defaults-extra-file=/private/tmp/heroic-ro-gBiLXaL7/mysql-ro.cnf", "--protocol=TCP", "--host=127.0.0.1", "--port=3306", "acore_world", "-N", "-e", q], capture_output=True, text=True).stdout
names = dict(l.split("\t") for l in out.splitlines())
agg = collections.defaultdict(collections.Counter); ang = collections.defaultdict(list)
deaths = []
for r in rows:
    if r["class"] == "DEATH":
        deaths.append(r); continue
    k = (r["scen"], r["entry"], names.get(r["entry"], "?"), r["spell"], r["name"], r["class"])
    g = r["group"]; who = r["role"]
    agg[k][f"{g}_{who}_n"] += 1; agg[k][f"{g}_{who}_d"] += int(r["amount"])
    agg[k][f"{g}_{who}_max"] = max(agg[k][f"{g}_{who}_max"], int(r["amount"]))
    if who == "nontank":
        agg[k][f"{g}_{r['kind']}"] += 1
        agg[k][f"{g}_spec_{r['spec'].split('_')[0]}"] += 1
        if r["angle"] != "nan": ang[k].append((float(r["angle"]), float(r["d_mob"]), float(r["d_victim"]) if r["d_victim"] != "nan" else -1, r["kind"]))
print("scen | entry name | spell name class | runs b/f | BASE tank n/dmg  nontank n/dmg/max (splash) | FIX tank n/dmg  nontank n/dmg/max (splash) | nontank by spec (b+f)")
T = collections.Counter()
def key(kv): return -(kv[1]["base_nontank_d"] + kv[1]["fix_nontank_d"])
for k, c in sorted(agg.items(), key=key):
    for x in ("base_nontank_n", "base_nontank_d", "fix_nontank_n", "fix_nontank_d", "base_tank_n", "base_tank_d", "fix_tank_n", "fix_tank_d", "f1_nontank_n", "f1_nontank_d"):
        T[(k[5], x)] += c[x]
    if c["base_nontank_n"] + c["fix_nontank_n"] == 0: continue
    specs = " ".join(f"{s}{c['base_spec_'+s]+c['fix_spec_'+s]}" for s in ("rogue", "priest", "mage", "shaman") if c['base_spec_'+s]+c['fix_spec_'+s])
    print(f"{k[0]} | {k[1]} {k[2]} | {k[3]} {k[4]} {k[5]} | {runs[('base',k[0])]}/{runs[('fix',k[0])]} | {c['base_tank_n']}/{c['base_tank_d']}  {c['base_nontank_n']}/{c['base_nontank_d']}/{c['base_nontank_max']} ({c['base_splash']}) | {c['fix_tank_n']}/{c['fix_tank_d']}  {c['fix_nontank_n']}/{c['fix_nontank_d']}/{c['fix_nontank_max']} ({c['fix_splash']}) | {specs}")
print("TOTAL", {f"{a}:{b}": v for (a, b), v in sorted(T.items())})
print("\nDEATH rows (cleave hits within 10 s before a member death):")
for r in deaths: print(r["group"], r["batch"], r["realm"], r["scen"], r["t"], r["entry"], names.get(r["entry"]), r["spell"], r["who"], r["spec"], r["role"], "cleave dmg", r["amount"], "hits", r["angle"], r["kind"])
# geometry of splash hits on non-tanks
import statistics
allang = [a for v in ang.values() for a in v if a[3] == "splash"]
print("\nnon-tank splash hits with geometry:", len(allang))
for lo, hi in ((0, 45), (45, 90), (90, 135), (135, 181)):
    print(f"  angle off mob facing {lo}-{hi}: {sum(1 for a in allang if lo <= a[0] < hi)}")
dv = [a[2] for a in allang if a[2] >= 0]
print("  dist victim-to-mob's-target: median %.1f, <=5yd %d, 5-10 %d, >10 %d" % (statistics.median(dv), sum(d <= 5 for d in dv), sum(5 < d <= 10 for d in dv), sum(d > 10 for d in dv)))
