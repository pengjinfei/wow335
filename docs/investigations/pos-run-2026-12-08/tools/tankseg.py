"""Tyrannus fight: tank time near the Fallen Warrior lane (spawn 1061,103 -> lane 1052,123) and FW damage taken. usage: tankseg.py batch..."""
import gzip, sys, math
from pathlib import Path
A, B = (1061.0, 103.0), (1052.0, 123.0)
def segd(p):
    ax, ay = A; bx, by = B; dx, dy = bx - ax, by - ay
    t = max(0, min(1, ((p[0]-ax)*dx + (p[1]-ay)*dy) / (dx*dx + dy*dy)))
    return math.dist(p, (ax + t*dx, ay + t*dy))
for b in sys.argv[1:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        fight = False; near = total = 0; fwdmg = 0; t0 = None; dists = []
        term = (f.parent / "terminal.tsv").read_text().split("\t") if (f.parent / "terminal.tsv").exists() else []
        res = term[2] if len(term) > 2 else "?"
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                if p[1] == "damage" and p[5] == "36658": fight = True
                if not fight: continue
                if p[1] == "state" and p[2] == "1116" and p[7].startswith("pos:"):
                    q = tuple(map(float, p[7][4:].split(",")[:2])); d = segd(q); total += 1; dists.append(d)
                    if d < 18: near += 1
                elif p[1] == "damage" and p[3] == "1116" and p[5] == "36841":
                    fwdmg += int(p[6] or 0)
        if total:
            dists.sort()
            print(f"{b} {f.parent.name} {res} samples={total} near18={near/total:.0%} median_d={dists[len(dists)//2]:.0f} fw_dmg_on_tank={fwdmg//1000}k")
