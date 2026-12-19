#!/usr/bin/env python3
"""Elite squads that came on an idle tank not standing on them: was the tank the member nearest at first contact?

usage: nearest.py <data dir> <batch>...
A squad = the first creature_engage of an elite invader on a member after 15 s without one. Tank idle = its last
resource row a second before had in_combat=false. Nearest = by the members' last sampled positions.
"""
import bisect, collections, glob, gzip, json, math, statistics, sys

ELITE = {"30666", "30667", "30668", "32191"}
rows = []
for g in sys.argv[2:]:
    for lane in sorted(glob.glob(f"{sys.argv[1]}/{g}/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
                continue
        except Exception:
            continue
        tank = None; pos = collections.defaultdict(list); eng = []; up = collections.defaultdict(list); comb = []
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            t = int(c[0]) / 1000
            if c[7].startswith("pos:"):
                if tank is None:
                    tank = int(c[2])
                r = int(c[2]) - tank
                if 0 <= r <= 4:
                    pos[r].append((t,) + tuple(float(v) for v in c[7][4:].split(",")[:3]))
            elif c[7].startswith("resource:") and tank is not None and int(c[2]) == tank:
                comb.append((t, "in_combat=true" in c[7]))
            elif c[5] in ELITE and c[7].startswith("unit:pos="):
                up[c[2]].append(t)
            elif c[5] in ELITE and c[7].startswith("creature_engage:") and "victim_member=true" in c[7]:
                f = dict(k.split("=", 1) for k in c[7][16:].split(" ") if "=" in k)
                eng.append((t, c[2], tuple(float(v) for v in f["pos"].split(",")[:3]), int(c[3]) - tank,
                            float(f["victim_dist"])))

        def at(r, w):
            p = pos[r]
            return p[max(bisect.bisect_right(p, (w, 9e9, 9e9, 9e9)) - 1, 0)][1:]

        last = -99
        for t, src, p, v, vd in eng:
            fresh = t - last >= 15
            last = t
            if not fresh or math.dist(at(0, t - 0.3), p) <= 8:
                continue
            c = [x for x in comb if x[0] <= t - 1]
            if c and c[-1][1]:
                continue
            seen = [u for u in up[src] if t - 30 <= u <= t]
            nearest = min((r for r in range(5) if pos[r]), key=lambda r: math.dist(at(r, t - 0.3), p))
            rows.append((v != 0, nearest == 0, t - seen[0] if seen else 0, v == 0 and vd > 22))
n = len(rows)
print(f"elite squads on an idle tank off the portal={n}  non-tank first={sum(r[0] for r in rows)}")
for near in (True, False):
    R = [r for r in rows if r[1] == near]
    print(f"  tank {'nearest' if near else 'not nearest'} at first contact: {len(R)}  non-tank first {sum(r[0] for r in R)}")
print(f"  tank first from >22 yd (opened at range): {sum(r[3] for r in rows)}")
if rows:
    print(f"  seconds in the hall before first contact: median {statistics.median(r[2] for r in rows):.1f}")
