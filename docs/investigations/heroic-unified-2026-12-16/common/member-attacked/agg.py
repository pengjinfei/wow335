"""Tables from classify.py --tsv output: agg.py base.tsv acc.tsv fix.tsv"""
import collections, csv, sys
SCRIPTED = {"30625": "Twisted Visage (Volazj insanity, one per player)", "36595": "Unleashed Soul (Devourer of Souls)"}
rows = []
for f in sys.argv[1:]:
    for r in csv.DictReader(open(f), delimiter="\t"):
        r["grp"] = f.split(".")[0]
        if r["entry"] in SCRIPTED and r["cat"] not in ("fixate", "near", "tank-dead"):
            r["cat"] = "scripted"
        rows.append(r)
grps = ["base", "acc", "fix"]
cats = ["fixate", "scripted", "tank-dead", "near", "pull-lock", "tank-idle", "range", "los", "cooldown", "answered", "late", "none"]
def tab(title, key, sel=lambda r: True, order=None):
    c = collections.Counter(); d = collections.Counter(); dmg = collections.Counter()
    for r in rows:
        if sel(r):
            c[(key(r), r["grp"])] += 1; d[(key(r), r["grp"])] += r["died"] == "DIED"; dmg[(key(r), r["grp"])] += int(r["damage"])
    keys = order or sorted({k for k, _ in c})
    print(f"\n## {title}\n" + "\t".join(["", *grps, "all", "deaths", "damage"]))
    for k in keys:
        print(k, *(f"{c[(k, g)]}" + (f"({d[(k, g)]}d)" if d[(k, g)] else "") for g in grps), sum(c[(k, g)] for g in grps), sum(d[(k, g)] for g in grps), sum(dmg[(k, g)] for g in grps), sep="\t")
    print("total", *(sum(c[(k, g)] for k in keys) for g in grps), sum(c.values()), sum(d.values()), sum(dmg.values()), sep="\t")
away = lambda r: r["cat"] in ("pull-lock", "tank-idle", "range", "los", "cooldown", "answered", "late", "none")
tab("all episodes by category", lambda r: r["cat"], order=cats)
tab("away (median gap > 10 yd): why the creature stayed", lambda r: r["cat"], away, cats[4:])
tab("away: first victim of the main creature", lambda r: r["origin"], away)
tab("away: first victim x gate", lambda r: r["origin"] + " / " + r["cat"], away)
tab("away: who opened the gap in the 10 s before", lambda r: r["opened"], away)
tab("away: victim spec", lambda r: r["spec"], away)
tab("away: victim closed >= 5 yd of the gap", lambda r: str(float(r["vclose"]) >= 5), away)
tab("away: tank closed >= 5 yd of the gap", lambda r: str(float(r["tclose"]) >= 5), away)
tab("away: by scenario", lambda r: r["scenario"], away)
tab("near: by scenario", lambda r: r["scenario"], lambda r: r["cat"] == "near")
tab("away: gap band at first swing", lambda r: "10-20" if float(r["gapmed"]) <= 20 else "20-30" if float(r["gapmed"]) <= 30 else "30-40" if float(r["gapmed"]) <= 40 else ">40", away)
tab("away and unanswered within 3 s (all but 'answered')", lambda r: r["cat"], lambda r: away(r) and r["cat"] != "answered")
tab("away: pull multiplier seen during the episode (any second)", lambda r: str(int(r["pull"]) > 0), away)
tab("away: static sight tank->victim open for less than half the episode", lambda r: str(float(r["los_frac"]) < 0.5), away)
tab("away: ranged/healer victim that moved < 3 yd", lambda r: str(float(r["vmove"]) < 3), lambda r: away(r) and not r["spec"].startswith("rogue"))
