#!/usr/bin/env python3
"""Violet Hold, south ledge portal (1890.7,753.6,47.67): who stood how near it 2 s before its invaders stepped out.

usage: southledge.py <data dir holding batch dirs> [batch glob, default *]
Only waves with the tank out of combat 2 s before. Per wave: the tank's distance to the portal, the four others'
(sorted), and whether someone died within 8 s. TOTAL: waves, those with a non-tank within 23 yd, split by where the
tank stood (on the portal: within 8 yd; near: 8-30 yd; far: beyond).
"""
import bisect, collections, glob, gzip, json, math, sys
ADDS = {"30661", "30961", "30662", "30962", "30663", "30918", "30664", "30963", "30666", "30667", "30668", "32191"}
P = (1890.7, 753.6, 47.67)
tot = collections.Counter()
for lane in sorted(glob.glob(f"{sys.argv[1]}/{sys.argv[2] if len(sys.argv) > 2 else '*'}/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
            continue
    except (OSError, ValueError, KeyError, IndexError):
        continue
    tank, pos, comb, eng, deaths = None, collections.defaultdict(list), [], [], []
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8:
            continue
        t = int(c[0]) / 1000
        if c[7].startswith("pos:"):
            g = int(c[2])
            if tank is None:
                tank = g
            if tank <= g <= tank + 4:
                pos[g - tank].append((t,) + tuple(float(v) for v in c[7][4:].split(",")[:3]))
        elif c[7].startswith("resource:") and tank is not None and int(c[2]) == tank:
            comb.append((t, "in_combat=true" in c[7]))
        elif c[5] in ADDS and c[7].startswith("creature_engage:") and "victim_member=true" in c[7]:
            f = dict(k.split("=", 1) for k in c[7][16:].split(" ") if "=" in k)
            if math.dist(tuple(float(v) for v in f["pos"].split(",")[:3]), P) < 14:
                eng.append(t)
        elif c[1] == "death" and tank is not None and c[2].isdigit() and tank <= int(c[2]) <= tank + 4:
            deaths.append(t)
    last = -99
    for t in eng:
        fresh, last = t - last >= 15, t
        if not fresh:
            continue
        i = bisect.bisect_right(comb, (t - 2, True)) - 1
        if i < 0 or comb[i][1]:
            continue
        def at(r):
            p = pos[r]
            return p[max(bisect.bisect_right(p, (t - 2, 9e9, 9e9, 9e9)) - 1, 0)][1:]
        td = math.dist(at(0), P)
        od = sorted(round(math.dist(at(r), P)) for r in (1, 2, 3, 4))
        where = "on" if td < 8 else "near" if td <= 30 else "far"
        died = any(0 <= d - t < 8 for d in deaths)
        tot[f"tank {where}"] += 1
        tot[f"tank {where}, other within 23"] += od[0] < 23
        tot["deaths"] += died
        print(f"{lane.split('/')[-2]}/{lane.split('/')[-1]} {t:5.0f} s tank {td:4.1f} yd ({where}) others {od}{' DIED' if died else ''}")
print("TOTAL " + " ".join(f"{k}={v}" for k, v in sorted(tot.items())))
