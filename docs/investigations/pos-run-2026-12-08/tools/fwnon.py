"""FW (36841) damage on a non-tank by location cluster (10 yd grid) and the victim's threat-relevant casts in the 10 s before first FW hit of the cluster."""
import gzip, sys, collections
from pathlib import Path
vic = sys.argv[1]
tot = collections.Counter(); runs = collections.defaultdict(set)
for b in sys.argv[2:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        pos = None
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                if p[1] == "state" and p[2] == vic and p[7].startswith("pos:"): pos = tuple(map(float, p[7][4:].split(",")[:2]))
                if p[1] == "damage" and p[5] == "36841" and p[3] == vic and pos:
                    k = (round(pos[0], -1), round(pos[1], -1)); tot[k] += int(p[6] or 0); runs[k].add(b + f.parent.name)
for k, v in tot.most_common(12):
    print(k, f"{v//1000}k", len(runs[k]), "runs")
