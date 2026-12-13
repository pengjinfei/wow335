"""Every mob whose first victim is a non-tank member while the tank stands > --far yd from the mob.

usage: openers.py [--far 20] <realm dir>...     prints one line per event and a tally by route position (10 yd cells)
"""
import gzip, math, sys
from collections import Counter

args = sys.argv[1:]
far = 20.0
if args[:1] == ["--far"]:
    far, args = float(args[1]), args[2:]
tally, runs = Counter(), 0
for d in args:
    runs += 1
    seen, tank, entry = set(), {}, {}
    for line in gzip.open(d + "/events.tsv.gz", "rt"):
        r = line.rstrip("\n").split("\t")
        if r[1] != "state":
            continue
        if r[2] == "1051" and r[7].startswith("pos:"):
            tank[int(r[0]) // 1000] = tuple(map(float, r[7][4:].split(",")))[:2]
            continue
        if not r[7].startswith("unit:") or r[2] in seen:
            continue
        f = dict(kv.split("=", 1) for kv in r[7][5:].split() if "=" in kv)
        if "t1" not in f:
            continue
        seen.add(r[2])
        t = int(r[0]) // 1000
        victim = f["t1"].split(":")[0]
        pos = tuple(map(float, f["pos"].split(",")))[:2]
        tp = tank.get(t) or tank.get(t - 1)
        if victim in ("1052", "1053", "1054", "1055") and tp and math.dist(tp, pos) > far:
            cell = (round(pos[0], -1), round(pos[1], -1))
            tally[(cell, r[5])] += 1
            print(f"{d.split('investigations/')[-1]} t={t} entry={r[5]} at ({pos[0]:.0f},{pos[1]:.0f}) -> {victim} "
                  f"tank {math.dist(tp, pos):.0f} yd")
print(f"\nruns {runs}; by place and entry (count):")
for (cell, e), c in tally.most_common():
    print(f"  {cell} entry {e}: {c}")
