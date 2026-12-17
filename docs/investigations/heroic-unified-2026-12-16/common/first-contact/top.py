"""Top positions (dungeon, route item) of on-route chains that opened on a non-tank. usage: top.py [N] [--all]"""
import collections, csv, gzip, sys
from pathlib import Path
rows = [r for r in csv.DictReader(gzip.open(Path(__file__).with_name("clusters.tsv.gz"), "rt"), delimiter="\t") if r["on_tank"] == "0"]
lanes = list(csv.DictReader(open(Path(__file__).with_name("lanes.tsv")), delimiter="\t"))
runs = collections.Counter(l["dungeon"] for l in lanes)
PRE = ("patrol:held", "patrol:march", "edge:cc", "edge:nocc", "stop", "march", "cc:cast", "cc:sneak", "other", "hit-first")
sel = [r for r in rows if r["cat"] in PRE] if "--all" not in sys.argv else [r for r in rows if r["cat"] not in ("script", "offroute")]
by = collections.defaultdict(list)
for r in sel:
    by[(r["dungeon"], r["item"].split()[0] + " " + "/".join(sorted(set(r["name"].replace("1x", "").replace("2x", "").replace("3x", "").split(", "))))[:60])].append(r)
n = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 20
print("dungeon", "runs", "item(s) along", "what", "chains", "base/fix/fix3/merged", "categories", "taken10", "below40", "died", "flags", sep="\t")
for (d, name), rs in sorted(by.items(), key=lambda kv: (-len(kv[1]), -sum(int(r["taken10"]) for r in kv[1])))[:n]:
    g = collections.Counter(r["group"] for r in rs)
    cats = collections.Counter(r["cat"] for r in rs)
    items = sorted({r["item"].split()[1] for r in rs}, key=float)
    print(d, runs[d], ",".join(items), name, len(rs), "/".join(str(g[x]) for x in ("base", "fix", "fix3", "merged")),
          " ".join(f"{k}={v}" for k, v in cats.most_common()), sum(int(r["taken10"]) for r in rs),
          sum(int(r["below40"]) for r in rs), sum(int(r["died"]) for r in rs), rs[-1]["flags"], sep="\t")
