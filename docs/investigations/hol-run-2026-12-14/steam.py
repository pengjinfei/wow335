"""Blistering Steamrager (28583) Steam Blast on non-tanks: hits and damage per batch, split by route segment
(along at the time). Usage: steam.py <batch>..."""
import gzip, sys, glob, collections
for a in sys.argv[1:]:
    hits = collections.Counter(); dmg = collections.Counter(); spells = collections.Counter(); runs = collections.defaultdict(set)
    for d in sorted(glob.glob(a + "/realm*")):
        tank = None; along = 0
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8: continue
            if c[1] == "state" and tank is None and c[7].startswith("tank_state:"): tank = c[2]
            if c[1] == "state" and c[7].startswith("route_progress:along="): along = int(c[7].split("=")[1].split()[0])
            if c[1] == "damage" and c[5] == "28583" and c[3] != tank and c[3] != "0":
                spells[c[4]] += 1
                if c[4] in ("59141",):  # Steam Blast heroic / normal
                    hits[along] += 1; dmg[along] += int(c[6] or 0); runs[along].add(d)
    print(a, "spells", dict(spells))
    print(a, "steam blast by along", {k: (hits[k], dmg[k] // 1000, len(runs[k])) for k in sorted(hits)})
