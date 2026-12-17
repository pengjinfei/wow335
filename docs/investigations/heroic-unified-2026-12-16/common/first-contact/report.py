"""Markdown tables from clusters.tsv / lanes.tsv. usage: report.py > tables.md"""
import collections, csv, gzip
from pathlib import Path
here = Path(__file__).parent
ALL = list(csv.DictReader(gzip.open(here / "clusters.tsv.gz", "rt"), delimiter="\t"))
lanes = list(csv.DictReader(open(here / "lanes.tsv"), delimiter="\t"))
G = ("base", "fix", "fix3", "merged")
runs = collections.Counter((l["dungeon"], l["group"]) for l in lanes)
gruns = collections.Counter(l["group"] for l in lanes)
druns = collections.Counter(l["dungeon"] for l in lanes)
NT = [r for r in ALL if r["on_tank"] == "0"]
T = [r for r in ALL if r["on_tank"] == "1"]
ORDER = ["edge:cc", "edge:nocc", "patrol:held", "patrol:march", "stop", "march", "cc:cast", "cc:sneak", "hit-first", "other",
         "pull:seen", "pull:hit", "fight:walker", "fight:new", "fight:same", "fight:hit", "offroute", "script"]
PRE = ORDER[:10]
def med(xs, q=0.5):
    xs = sorted(xs)
    return xs[int(len(xs) * q)] if xs else "-"
print("## A. by category (chains whose first engage is on a non-tank member)\n")
print("| category | base 64 | fix 88 | fix3 16 | merged 32 | all 200 | creatures | victim damage 10 s | below 40% | died | same situation, first victim the tank | non-tank share | tank reacts: median / p90 s | none in 60 s |\n|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|")
for c in ORDER:
    s = [r for r in NT if r["cat"] == c]
    t = sum(1 for r in T if r["cat"] == c)
    re = [float(r["react_any"]) for r in s if float(r["react_any"]) >= 0]
    print(f"| {c} | " + " | ".join(str(sum(r["group"] == g for r in s)) for g in G) + f" | {len(s)} | {sum(int(r['n_nontank']) for r in s)} | "
          f"{sum(int(r['taken10']) for r in s)} | {sum(int(r['below40']) for r in s)} | {sum(int(r['died']) for r in s)} | {t} | "
          f"{100 * len(s) // max(1, len(s) + t)}% | {med(re)} / {med(re, 0.9)} | {len(s) - len(re)} |")
s = [r for r in NT if r["cat"] in PRE]
print(f"\npre-fight, on-route (first ten rows): {len(s)} chains, " + ", ".join(f"{g} {sum(r['group'] == g for r in s)} ({sum(r['group'] == g for r in s) / gruns[g]:.2f}/run)" for g in G)
      + f"; damage {sum(int(r['taken10']) for r in s)}, below 40% {sum(int(r['below40']) for r in s)}, died {sum(int(r['died']) for r in s)}")
print("\n## B. pre-fight on-route chains per run, by dungeon and build (count / runs)\n")
print("| dungeon | base | fix | fix3 | merged | all | per run | main categories |\n|---|---|---|---|---|---:|---:|---|")
for d in sorted(druns, key=lambda d: -sum(1 for r in s if r["dungeon"] == d) / druns[d]):
    sub = [r for r in s if r["dungeon"] == d]
    cats = collections.Counter(r["cat"] for r in sub)
    print(f"| {d} | " + " | ".join(f"{sum(r['group'] == g for r in sub)} / {runs[(d, g)]}" if runs[(d, g)] else "-" for g in G)
          + f" | {len(sub)} | {len(sub) / druns[d]:.1f} | " + " ".join(f"{k}={v}" for k, v in cats.most_common(4)) + " |")
print("\n## C. top positions (dungeon, route item), pre-fight on-route\n")
by = collections.defaultdict(list)
for r in s:
    by[(r["dungeon"], r["item"])].append(r)
tk = collections.Counter((r["dungeon"], r["item"]) for r in T if r["cat"] in PRE)
print("| # | dungeon | item | what | runs | chains on non-tank (base/fix/fix3/merged) | runs hit | first on tank | categories | damage 10 s | below 40% | died | route flags |\n|---:|---|---|---|---:|---|---:|---:|---|---:|---:|---:|---|")
for i, ((d, item), rs) in enumerate(sorted(by.items(), key=lambda kv: (-len(kv[1]), -sum(int(r["taken10"]) for r in kv[1])))[:25], 1):
    g = collections.Counter(r["group"] for r in rs)
    cats = collections.Counter(r["cat"] for r in rs)
    print(f"| {i} | {d} | {item} | {rs[0]['name'].split(';')[0][:48]} | {druns[d]} | {len(rs)} ({'/'.join(str(g[x]) for x in G)}) | "
          f"{len({r['lane'] for r in rs})} | {tk[(d, item)]} | {' '.join(f'{k}={v}' for k, v in cats.most_common())} | "
          f"{sum(int(r['taken10']) for r in rs)} | {sum(int(r['below40']) for r in rs)} | {sum(int(r['died']) for r in rs)} | {rs[-1]['flags']} |")
print("\n## D. tank reaction (engage -> first tank spell or hit on a creature of the chain, or Righteous Defense on the victim)\n")
print("| category | n | <= 1.5 s | 1.5-3 | 3-5 | 5-10 | > 10 | none in 60 s |\n|---|---:|---:|---:|---:|---:|---:|---:|")
for c in PRE + ["pull:seen", "fight:walker", "fight:new"]:
    sub = [float(r["react_any"]) for r in NT if r["cat"] == c]
    b = [sum(1 for x in sub if lo <= x < hi) for lo, hi in ((0, 1.5), (1.5, 3), (3, 5), (5, 10), (10, 61))]
    print(f"| {c} | {len(sub)} | " + " | ".join(map(str, b)) + f" | {sum(1 for x in sub if x < 0)} |")
print("\n## E. who\n")
print("| category | priest | mage | shaman | rogue |\n|---|---:|---:|---:|---:|")
for c in PRE:
    sub = collections.Counter(r["victim"].split("_")[0] for r in NT if r["cat"] == c)
    print(f"| {c} | {sub['priest']} | {sub['mage']} | {sub['shaman']} | {sub['rogue']} |")
print("\n## F. off-route and script, top entries\n")
for c in ("offroute", "script"):
    sub = collections.Counter((r["dungeon"], r["entry"]) for r in NT if r["cat"] == c)
    print(c + ": " + ", ".join(f"{d} {e} x{n}" for (d, e), n in sub.most_common(12)))
