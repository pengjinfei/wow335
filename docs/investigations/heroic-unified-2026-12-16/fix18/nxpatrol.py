#!/usr/bin/env python3
"""Nexus: who the patrol before Ormorok (pack 1967, spawns 126444/126445/126605/126606) sees first, and from how far.

usage: nxpatrol.py <data dir holding batch dirs> [batch glob, default *]
"pulled": the tank is its first victim from 24 yd or more (a ranged pull); nearer than that the pack walked into
someone's aggro radius by itself. "others back": the nearest non-tank is 30 yd or more from the pack as it engages
(the group stayed at its hold point while the tank took the pack).
"""
import collections
import glob
import gzip
import json
import math
import sys

SPAWNS = {"126444", "126445", "126605", "126606"}
ROLES = dict(a="tank", b="priest", c="rogue", d="mage", e="shaman")
total = collections.Counter()
for lane in sorted(glob.glob(f"{sys.argv[1]}/{sys.argv[2] if len(sys.argv) > 2 else '*'}/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "nexus":
            continue
    except (OSError, ValueError, KeyError, IndexError):
        continue
    first, tank, tankPos, deaths, others = None, None, None, 0, {}
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8:
            continue
        if c[7].startswith("pos:"):
            if tank is None:
                tank = c[2]
            if first is None:
                at = tuple(float(v) for v in c[7][4:].split(",")[:2])
                if c[2] == tank:
                    tankPos = at
                elif int(c[2]) - int(tank) <= 4:
                    others[c[2]] = at
        elif first is None and c[7].startswith("creature_engage:") and "spawn_id=" in c[7]:
            if c[7].split("spawn_id=")[1].split(" ")[0] in SPAWNS:
                f = dict(k.split("=", 1) for k in c[7][16:].split(" ") if "=" in k)
                x, y = (float(v) for v in f["pos"].split(",")[:2])
                first = (int(c[0]) / 1000, ROLES.get(f["victim"][6], "?"), float(f["victim_dist"]), x, y)
        elif c[1] == "death" and first and 0 <= int(c[0]) / 1000 - first[0] < 20:
            deaths += 1
    if not first:
        continue
    kind = "pulled" if first[1] == "tank" and first[2] >= 24 else "walked into the " + ("tank" if first[1] == "tank" else "others")
    total["runs"] += 1
    total[kind] += 1
    near = min(math.hypot(x - first[3], y - first[4]) for x, y in others.values())
    total["others back"] += near >= 30
    total["deaths"] += deaths
    print(f"{lane.split('/')[-2]}/{lane.split('/')[-1]} {first[0]:5.0f} s first on the {first[1]:6s} at {first[2]:4.1f} yd, pack at "
          f"({first[3]:.0f},{first[4]:.0f}), tank {math.hypot(tankPos[0] - first[3], tankPos[1] - first[4]):4.1f} yd from it"
          f" | nearest other {near:4.1f} yd | {kind}{' | DEATHS ' + str(deaths) if deaths else ''}")
print("TOTAL " + " ".join(f"{k}={v}" for k, v in sorted(total.items())))
