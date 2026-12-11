"""Each Forceful Smash (69627) on the tank: tank pos before/after, Tyrannus pos, landing distance to FW lane segment, FW damage on tank in next 15 s."""
import gzip, sys, math
from pathlib import Path
A, B = (1061.0, 103.0), (1052.0, 123.0)
def segd(p):
    ax, ay = A; bx, by = B; dx, dy = bx-ax, by-ay
    t = max(0, min(1, ((p[0]-ax)*dx + (p[1]-ay)*dy) / (dx*dx+dy*dy)))
    return math.dist(p, (ax+t*dx, ay+t*dy))
for b in sys.argv[1:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        tk = None; ty = None; smashes = []; ev = []
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                t = int(p[0])
                if p[1] == "state" and p[2] == "1116" and p[7].startswith("pos:"):
                    tk = tuple(map(float, p[7][4:].split(",")[:2]))
                    for s in smashes:
                        if s["after"] is None and t > s["t"] + 1500: s["after"] = tk
                if p[1] == "state" and p[5] == "36658" and p[7].startswith("unit:pos="): ty = tuple(map(float, p[7][9:].split()[0].split(",")[:2]))
                if p[1] == "damage" and p[4] == "69627" and p[3] == "1116":
                    smashes.append({"t": t, "before": tk, "ty": ty, "after": None, "fw": 0})
                if p[1] == "damage" and p[5] == "36841" and p[3] == "1116":
                    for s in smashes:
                        if s["t"] <= t < s["t"] + 15000: s["fw"] += int(p[6] or 0)
        for s in smashes:
            if s["after"] and s["before"] and s["ty"]:
                print(f"{b.split('/')[0]} {f.parent.name} {s['t']//1000}s before={s['before']} boss={s['ty']} after={s['after']} lane_d before={segd(s['before']):.0f} after={segd(s['after']):.0f} fw15={s['fw']//1000}k")
