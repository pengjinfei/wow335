"""Hostile units in combat around a time window: entry, pos, victim (t1), hp; plus party positions."""
import gzip, sys
f, t0, t1 = sys.argv[1], int(sys.argv[2]) * 1000, int(sys.argv[3]) * 1000
last = {}; party = {}
with gzip.open(f, "rt") as fh:
    for l in fh:
        p = l.rstrip("\n").split("\t")
        if len(p) < 8: continue
        t = int(p[0])
        if t > t1: break
        if t < t0 - 3000: continue
        if p[1] == "state" and p[7].startswith("unit:") and "combat=true" in p[7]:
            last[p[2]] = (t, p[5], p[7][:150])
        if p[1] == "state" and p[2] in ("1116","1117","1118","1119","1120") and p[7].startswith("pos:"):
            party[p[2]] = p[7]
for k, (t, e, s) in sorted(last.items(), key=lambda x: x[1][1]):
    print(t // 1000, k, e, s)
for k, v in party.items(): print(k, v)
