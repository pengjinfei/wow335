#!/usr/bin/env python3
"""Violet Hold: what the tank pays for meeting elite squads - its lowest health in the 20 s after a squad's first
engage, and how far the healer stood then. usage: tanklow.py <data dir> <batch>..."""
import glob, gzip, json, math, statistics, sys

ELITE = {"30666", "30667", "30668", "32191"}
runs = 0; lows = []; far = []; deaths = 0
for g in sys.argv[2:]:
    for lane in sorted(glob.glob(f"{sys.argv[1]}/{g}/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
                continue
        except Exception:
            continue
        runs += 1; tank = None; seen = set(); pos = {}; squads = []; hp = []; last = -99
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            t = int(c[0]) / 1000
            if c[7].startswith("pos:"):
                if tank is None:
                    tank = int(c[2])
                pos[int(c[2]) - tank] = tuple(float(v) for v in c[7][4:].split(",")[:3])
            elif tank is not None and c[7].startswith("resource:hp=") and int(c[2]) == tank:
                a, b = c[7][12:].split(" ")[0].split("/")
                hp.append((t, int(a) / max(int(b), 1)))
            elif tank is not None and c[7].startswith("creature_engage:") and c[5] in ELITE and c[2] not in seen:
                seen.add(c[2])
                if t - last > 15 and 0 in pos and 1 in pos:
                    squads.append((t, math.dist(pos[0], pos[1])))
                last = t
        for t, d in squads:
            lo = min([h for tt, h in hp if t <= tt < t + 20] or [1])
            lows.append(lo); far.append(d); deaths += lo <= 0
print(f"runs={runs} elite squads={len(lows)} tank under 30%={sum(l < 0.3 for l in lows)} under 15%={sum(l < 0.15 for l in lows)} "
      f"dead={deaths} healer over 40 yd from the tank at first engage={sum(d > 40 for d in far)} "
      f"(median {statistics.median(far):.0f} yd, p90 {sorted(far)[int(len(far) * 0.9)]:.0f})")
