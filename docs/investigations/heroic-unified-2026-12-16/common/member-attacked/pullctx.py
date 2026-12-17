"""Away episodes in the wake of a pull: was the tank's pull (PullMultiplier lines in its action list) running in the
20 s before the first swing, how far had the tank walked back from where the pull began, and how far from that
spot did the victim stand."""
import csv, gzip, math, sys, collections
from pathlib import Path
D = Path("/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16")
away = ("pull-lock", "tank-idle", "range", "los", "cooldown", "answered", "late", "none")
x1 = collections.Counter(); x2 = collections.Counter(); tab = collections.Counter(); dmg = collections.Counter(); died = collections.Counter()
for f in sys.argv[1:]:
    for r in csv.DictReader(open(f), delimiter="\t"):
        if r["cat"] not in away or r["entry"] in ("30625", "36595"):
            continue
        lane = D / r["lane"]; s = float(r["t"].split("-")[0])
        tank = None; tpos = []; vpos = None; pulls = []
        for line in gzip.open(lane / "events.tsv.gz", "rt"):
            t, kind, src, dst, spell, entry, amount, text = line.rstrip("\n").split("\t", 7)
            t = int(t) / 1000
            if t > s + 0.5: break
            if text.startswith("tank_state:") and tank is None: tank = src
            elif text.startswith("pos:"):
                p = tuple(map(float, text[4:].split(",")))
                if src == tank: tpos.append((t, p))
                if src == r["who"]: vpos = p
            elif text.startswith("tank_actions:") and t >= s - 25 and ("Multiplier pull made action" in text or "A:pull start - OK" in text or "A:pull action - OK" in text):
                pulls.append(t)
        pulls = [t for t in pulls if t >= s - 20]
        if not pulls:
            key = "no pull in the 20 s before"
        else:
            p0 = max((p for t, p in tpos if t <= pulls[0]), key=lambda p: 0, default=tpos[-1][1])
            p0 = [p for t, p in tpos if t <= pulls[0] + 0.5][-1]
            back = math.dist(p0[:2], tpos[-1][1][:2]); stay = math.dist(p0[:2], vpos[:2])
            key = ("pull, tank walked back >= 10 yd, " + ("victim within 10 yd of the cast spot" if stay <= 10 else "victim elsewhere")) if back >= 10 else "pull, tank within 10 yd of the cast spot"
            print(r["scenario"], r["lane"], r["t"], r["cat"], r["origin"], r["spec"][:6], f"gap={r['gapmed']} tank_back={back:.0f} victim_from_cast_spot={stay:.0f} since_pull={s - pulls[0]:.0f}s", key, r["died"], sep="\t")
        short = "no pull" if key.startswith("no pull") else "pull, tank stayed" if "within 10 yd of the cast spot" in key and "walked" not in key else "pull-back, victim at cast spot" if "victim within" in key else "pull-back, victim elsewhere"
        x1[(short, r["origin"])] += 1; x2[(short, r["cat"])] += 1
        g = f.split(".")[0]
        tab[(key, g)] += 1; dmg[key] += int(r["damage"]); died[key] += r["died"] == "DIED"
print()
for key in sorted({k for k, _ in tab}):
    print(key, *(tab[(key, g)] for g in ("base", "acc", "fix")), "deaths", died[key], "damage", dmg[key], sep="\t")

print()
for (a, b), n in sorted(x1.items()): print(a, b, n, sep="\t")
print()
for (a, b), n in sorted(x2.items()): print(a, b, n, sep="\t")
