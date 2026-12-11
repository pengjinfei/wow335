"""Tank Divine Shield (642) casts in combat: non-tank damage taken in the 12 s after vs the 12 s before, deaths within 15 s."""
import gzip, sys
from pathlib import Path
for b in sys.argv[1:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        ds = []; dmg = []; deaths = []
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                t = int(p[0])
                if p[1] == "spell" and p[2] == "1116" and p[4] == "642": ds.append(t)
                if p[1] == "damage" and p[3] in ("1117","1118","1119","1120"): dmg.append((t, int(p[6] or 0)))
                if p[1] == "death" and p[2] in ("1117","1118","1119","1120"): deaths.append((t, p[2]))
        for t in ds:
            before = sum(a for x, a in dmg if t - 12000 <= x < t); after = sum(a for x, a in dmg if t <= x < t + 12000)
            dd = [v for x, v in deaths if t <= x < t + 15000]
            print(f"{b.split('/')[0]} {f.parent.name} DS@{t//1000}s nontank_dmg before={before//1000}k after={after//1000}k deaths15={dd}")
