"""Second ambush (36841/36842 first damage to +90 s): peak distinct FW hitting the tank in 5 s, tank damage, tank pos at start, deaths."""
import gzip, sys, collections
from pathlib import Path
for b in sys.argv[1:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        t0 = None; win = collections.defaultdict(set); tdmg = 0; pos0 = None; lastpos = None; deaths = 0; nonT = 0
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                t = int(p[0])
                if p[1] == "state" and p[2] == "1116" and p[7].startswith("pos:"): lastpos = p[7][4:]
                if t0 is None and p[1] == "damage" and p[5] in ("36841", "36842") and t > 1500000:
                    t0 = t; pos0 = lastpos
                if t0 is None or t > t0 + 90000: continue
                if p[1] == "damage" and p[5] in ("36841", "36842"):
                    if p[3] == "1116":
                        tdmg += int(p[6] or 0)
                        if p[5] == "36841": win[(t - t0)//5000].add(p[2])
                    elif p[3] in ("1117","1118","1119","1120"): nonT += int(p[6] or 0)
                if p[1] == "death" and p[2] in ("1116","1117","1118","1119","1120"): deaths += 1
        if t0:
            peak = max((len(v) for v in win.values()), default=0)
            print(f"{b} {f.parent.name} t0={t0//1000}s tank_pos0={pos0} peakFW={peak} tank_dmg={tdmg//1000}k nontank={nonT//1000}k deaths90s={deaths}")
