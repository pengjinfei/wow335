"""Upper second-ambush wave: starts with the first FW/Coldwraith damage after the tank reached the upper hold (930.5,-18).
Prints priest mana, tank damage/heals in the first 20 s, Pain Suppression cooldown left, deaths."""
import gzip, sys, math, collections
from pathlib import Path
for b in sys.argv[1:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        at_up = None; t0 = None; mana = None; tdmg = 0; theal = 0; ps_cd = 0; deaths = []; pmana0 = None; lastcd = {}
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                t = int(p[0])
                if p[1] == "state" and p[2] == "1117" and p[7].startswith("resource:"):
                    mana = next((x for x in p[7].split() if x.startswith("power=")), None)
                if p[1] == "state" and p[2] == "1117" and p[4] == "33206" and p[7].startswith("cd:"):
                    lastcd["ps"] = (t, int(p[6] or 0))
                if at_up is None and p[1] == "state" and p[2] == "1116" and p[7].startswith("pos:"):
                    x, y = map(float, p[7][4:].split(",")[:2])
                    if math.dist((x, y), (930.5, -18.0)) < 3: at_up = t
                if at_up and t0 is None and p[1] == "damage" and p[5] in ("36841", "36842") and t > at_up:
                    t0 = t; pmana0 = mana
                    if "ps" in lastcd:
                        ps_cd = max(0, lastcd["ps"][1] - (t - lastcd["ps"][0]))
                if t0 is None or t > t0 + 20000:
                    if t0 and p[1] == "death" and p[2] in ("1116","1117","1118","1119","1120") and t < t0 + 60000: deaths.append(p[2])
                    continue
                if p[1] == "damage" and p[3] == "1116" and p[5] in ("36841", "36842"): tdmg += int(p[6] or 0)
                if p[1] == "state" and p[3] == "1116" and p[7].startswith("heal:"): theal += int(p[6] or 0)
                if p[1] == "death" and p[2] in ("1116","1117","1118","1119","1120"): deaths.append(p[2])
        if t0:
            print(f"{b} {f.parent.name} up_t0={t0//1000}s priest {pmana0} tank_dmg20={tdmg//1000}k heal20={theal//1000}k ps_cd={ps_cd//1000}s deaths60={deaths}")
