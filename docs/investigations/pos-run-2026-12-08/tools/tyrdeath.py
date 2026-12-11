"""Tyrannus-phase deaths: victim, distances, last-10 s damage split, healer state. usage: tyrdeath.py <batch>..."""
import gzip, sys, math, collections
from pathlib import Path
NAME = {"1116": "T", "1117": "P", "1118": "R", "1119": "M", "1120": "S"}
for b in sys.argv[1:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        pos = {}; res = {}; tyr = None; hist = collections.deque()
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                ms = int(p[0]); d = p[7]
                if p[2] in NAME and d.startswith("pos:"):
                    pos[p[2]] = tuple(map(float, d[4:].split(",")[:2]))
                elif p[2] in NAME and d.startswith("resource:"):
                    kv = dict(x.split("=", 1) for x in d[9:].split(" ") if "=" in x)
                    res[p[2]] = kv
                elif p[5] == "36658" and d.startswith("unit:pos="):
                    tyr = tuple(map(float, d[9:].split(" ")[0].split(",")[:2]))
                elif p[1] == "damage" and p[3] in NAME:
                    hist.append((ms, p[3], p[4], int(p[6] or 0)))
                    while hist and hist[0][0] < ms - 10000: hist.popleft()
                elif p[1] == "death" and p[2] in NAME and tyr and ms > 1500000:
                    v = p[2]
                    if v not in pos: continue
                    split = collections.Counter()
                    for t, tg, sp, val in hist:
                        if tg == v: split[sp] += val
                    pr = res.get("1117", {})
                    pd = math.dist(pos[v], pos["1117"]) if "1117" in pos else -1
                    print(f"{b} {f.parent.name} {ms/1000:.0f}s {NAME[v]} to_tank={math.dist(pos[v], pos.get('1116', pos[v])):.0f} "
                          f"to_tyr={math.dist(pos[v], tyr):.0f} to_priest={pd:.0f} priest_alive={pr.get('alive')} priest_mana={pr.get('power')} "
                          f"last10s={dict(split.most_common(4))}")
