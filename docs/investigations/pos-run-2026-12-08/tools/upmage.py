"""Upper wave: at first FW hit on each non-tank, positions of victim, tank, and the hitting FW (unit state), time since wave start."""
import gzip, sys, math
from pathlib import Path
for b in sys.argv[1:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        pos = {}; upos = {}; at_up = t0 = None; seen = set()
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                t = int(p[0])
                if p[1] == "state" and p[7].startswith("pos:"): pos[p[2]] = tuple(map(float, p[7][4:].split(",")[:2]))
                if p[1] == "state" and p[7].startswith("unit:pos="): upos[p[2]] = tuple(map(float, p[7][9:].split()[0].split(",")[:2]))
                if at_up is None and "1116" in pos and math.dist(pos["1116"], (930.5, -18.0)) < 3: at_up = t
                if at_up and t0 is None and p[1] == "damage" and p[5] in ("36841", "36842") and t > at_up: t0 = t
                if t0 and t < t0 + 30000 and p[1] == "damage" and p[5] == "36841" and p[3] in ("1117","1118","1119","1120") and p[3] not in seen:
                    seen.add(p[3]); v = pos.get(p[3]); tk = pos.get("1116"); fw = upos.get(p[2])
                    print(f"{b.split('/')[0]} {f.parent.name} +{(t-t0)/1000:.0f}s vic={p[3]} vic={v} tank={tk} fw={fw} d_vic_tank={math.dist(v,tk):.0f}")
