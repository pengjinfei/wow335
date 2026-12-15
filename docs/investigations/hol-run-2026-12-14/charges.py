"""Titanium Vanguard Charge (58619) on non-tanks near along 1200-1260: who charged (spawn), victim position before/after.
Usage: charges.py <batch>..."""
import gzip, sys, glob, math
for a in sys.argv[1:]:
    for d in sorted(glob.glob(a + "/realm*")):
        tank = None; pos = {}; pend = []; out = []
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8: continue
            t = int(c[0]) / 1000
            if c[1] == "state" and tank is None and c[7].startswith("tank_state:"): tank = c[2]
            if c[1] == "state" and c[7].startswith("pos:"):
                p = tuple(map(float, c[7][4:].split(",")[:3])); 
                for q in [q for q in pend if q[1] == c[2] and t >= q[0] + 1.5]:
                    out.append("%.0f %s by %s from (%.0f,%.0f) to (%.0f,%.0f) east=%.0f" % (q[0], q[1], q[3], q[2][0], q[2][1], p[0], p[1], p[0]-q[2][0])); pend.remove(q)
                pos[c[2]] = p
            if c[1] == "damage" and c[4] == "58619" and c[3] != tank and c[3] in pos and 1020 < pos[c[3]][0] < 1120 and -160 < pos[c[3]][1] < -90:
                sp = c[7].split("spawn_id=")[-1].split()[0] if "spawn_id=" in c[7] else "?"
                pend.append((t, c[3], pos[c[3]], sp))
        print(d, "; ".join(out))
