"""Where the victim and the tank stood relative to the route's hold=/from=/fight= points, per away episode.
usage: routepos.py base.tsv acc.tsv fix.tsv  (reads the archives again for positions at the first swing)"""
import csv, glob, gzip, math, re, sys, collections
from pathlib import Path
D = Path("/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16")
R = "/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216/azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes"
def route(map_id):
    pts = []
    for f in glob.glob(f"{R}/{map_id}-*.route"):
        for line in open(f):
            if not line.startswith(("pack", "boss", "summoned")):
                continue
            stay = "stay=1" in line
            along = line.split()[1]
            for kind in ("hold", "from", "fight"):
                m = re.search(kind + r"=([-\d.]+),([-\d.]+),([-\d.]+)", line)
                if m:
                    pts.append((kind + ("+stay" if stay and kind == "hold" else ""), along, tuple(map(float, m.groups()))))
    return pts
def nearest(pts, p, lim):
    best = min(pts, key=lambda q: math.dist(q[2], p), default=None)
    return (best[0], best[1], math.dist(best[2], p)) if best and math.dist(best[2], p) <= lim else ("-", "", 0)
away = ("pull-lock", "tank-idle", "range", "los", "cooldown", "answered", "late", "none")
tab = collections.Counter()
for f in sys.argv[1:]:
    for r in csv.DictReader(open(f), delimiter="\t"):
        if r["cat"] not in away or r["entry"] in ("30625", "36595"):
            continue
        lane = D / r["lane"]; s = float(r["t"].split("-")[0])
        tank = None; pos = {}; map_id = 0
        for line in gzip.open(lane / "events.tsv.gz", "rt"):
            t, kind, src, dst, spell, entry, amount, text = line.rstrip("\n").split("\t", 7)
            if int(t) / 1000 > s + 0.5: break
            if text.startswith("tank_state:") and tank is None: tank = src
            elif text.startswith("pos:"):
                pos[src] = tuple(map(float, text[4:].split(","))); map_id = int(amount) or map_id
        pts = route(map_id)
        v = nearest(pts, pos[r["who"]], 8.0); t_ = nearest(pts, pos[tank], 8.0)
        tab[(v[0], t_[0])] += 1
        print(r["scenario"], r["lane"], r["t"], r["cat"], r["spec"][:6], f"gap={r['gapmed']}", f"victim_at={v[0]}:{v[1]}:{v[2]:.0f}", f"tank_at={t_[0]}:{t_[1]}:{t_[2]:.0f}", r["opened"], sep="\t")
print()
for k, n in sorted(tab.items(), key=lambda kv: -kv[1]): print(n, "victim at", k[0], "/ tank at", k[1])
