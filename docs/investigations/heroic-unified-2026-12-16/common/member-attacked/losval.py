"""Validate the offline line-of-sight check: at every Righteous Defense cast (the server and the bot both require
sight tank -> member) the offline ray must be clear. Counts clear/blocked over the given batches."""
import gzip, sys, math, collections
from pathlib import Path
import classify
ok = bad = 0; badrows = []
for arg in sys.argv[1:]:
    for lane in sorted(Path(arg).glob("realm*")):
        tank = None; pos = {}; map_id = 0
        for line in gzip.open(lane / "events.tsv.gz", "rt"):
            t, kind, src, dst, spell, entry, amount, text = line.rstrip("\n").split("\t", 7)
            if text.startswith("tank_state:") and tank is None: tank = src
            elif text.startswith("pos:"):
                pos[src] = tuple(map(float, text[4:].split(","))); map_id = int(amount) or map_id
            elif kind == "spell" and src == tank and spell == "31789" and dst in pos and tank in pos:
                a, b = pos[tank], pos[dst]
                if math.dist(a[:2], b[:2]) < 10: continue
                if classify.sight(map_id, a, b): ok += 1
                else:
                    bad += 1; badrows.append((str(lane)[-12:], int(t)/1000, round(math.dist(a[:2], b[:2]),1)))
print("RD casts at >= 10 yd: clear", ok, "blocked", bad)
for r in badrows[:30]: print(r)
