#!/usr/bin/env python3
"""Mage Invisibility (66) in a fight: how often the mage then walks onto the tank.

Walked: more than 12 yd from the tank at the cast, within 6 yd of it some time in the next 25 s.
usage: invis.py <data dir> <batch>... [--list]
"""
import collections, glob, gzip, json, math, sys

args = [a for a in sys.argv[2:] if a != "--list"]
runs = casts = walked = 0
for g in args:
    for lane in sorted(glob.glob(f"{sys.argv[1]}/{g}/realm*")):
        try:
            dungeon = json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1]
        except Exception:
            continue
        runs += 1; tank = None; pos = {}; hist = []; inv = []
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            t = int(c[0]) / 1000
            if c[7].startswith("pos:"):
                if tank is None:
                    tank = int(c[2])
                i = int(c[2]) - tank
                if i in (0, 3):
                    pos[i] = tuple(float(v) for v in c[7][4:].split(",")[:2])
                    if len(pos) == 2:
                        hist.append((t, math.dist(pos[0], pos[3])))
            elif c[1] == "spell" and c[4] == "66" and tank is not None and int(c[2]) == tank + 3:
                inv.append(t)
        for t in inv:
            casts += 1
            before = [d for tt, d in hist if t - 2 <= tt <= t]
            after = [d for tt, d in hist if t < tt <= t + 25]
            if before and after and before[-1] > 12 and min(after) < 6:
                walked += 1
                if "--list" in sys.argv:
                    print(f"  {'/'.join(lane.split('/')[-2:])} {dungeon} {t:.0f} s: {before[-1]:.0f} yd -> {min(after):.0f} yd")
print(f"runs={runs} invisibility casts={casts} walked onto the tank={walked}")
