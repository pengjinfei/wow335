#!/usr/bin/env python3
"""Violet Hold: elite squads met in two places - the two paths down from the north-east portal.

A squad: elite invaders' first engages within 15 s of each other. Split: two of its first engages 25 yd or more apart.
usage: split.py <data dir> <batch>... [--list]
"""
import glob, gzip, json, math, re, sys

ELITE = {"30666", "30667", "30668", "32191"}
args = [a for a in sys.argv[2:] if a != "--list"]
runs = squads = split = splitnt = low = dead = 0
for g in args:
    for lane in sorted(glob.glob(f"{sys.argv[1]}/{g}/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
                continue
        except Exception:
            continue
        runs += 1; tank = None; seen = set(); cur = []; all_ = []; hp = {}
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            if tank is None and c[7].startswith("pos:"):
                tank = int(c[2])
            elif c[7].startswith("resource:hp=") and tank is not None:
                a, b = c[7][12:].split(" ")[0].split("/")
                hp.setdefault(int(c[2]) - tank, []).append((int(c[0]) / 1000, int(a) / max(int(b), 1)))
            elif c[7].startswith("creature_engage:") and c[5] in ELITE and c[2] not in seen and tank is not None:
                seen.add(c[2])
                m = re.search(r"pos=([-0-9.]+),([-0-9.]+)", c[7])
                e = (int(c[0]) / 1000, int(c[3]) - tank, float(m.group(1)), float(m.group(2)))
                if cur and e[0] - cur[-1][0] > 15:
                    all_.append(cur); cur = []
                cur.append(e)
        if cur:
            all_.append(cur)
        for s in all_:
            squads += 1
            far = max(math.dist(a[2:], b[2:]) for a in s for b in s)
            if far < 25:
                continue
            split += 1
            nt = [e for e in s if 0 < e[1] <= 4]
            lo = min([h for e in nt for t, h in hp.get(e[1], []) if e[0] <= t < e[0] + 12] or [1])
            splitnt += bool(nt); low += bool(nt) and lo < 0.5; dead += bool(nt) and lo <= 0
            if "--list" in sys.argv:
                print(f"  {'/'.join(lane.split('/')[-2:])} {s[0][0]:.0f} s " +
                      " ".join(f"{'TPRMS'[e[1]] if 0 <= e[1] <= 4 else '?'}@{e[2]:.0f},{e[3]:.0f}" for e in s) + f" low {lo:.0%}")
print(f"runs={runs} elite squads={squads} met in two places={split} of those a non-tank picked={splitnt} under 50%={low} dead={dead}")
