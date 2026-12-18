#!/usr/bin/env python3
"""Gundrak: runs in which a member stood under the keystone bridges during the rhino fight.
Window: 90 s from the rhino's (spawn 127207) first engage. Under = z < 114 inside x 1750-1810, y 730-765
(the bridges and the keystone are at z 118-120, the pool floor at 104-111).
Also where the rhino stood when the fight began (its script walks it to 1777,744 on the keystone; it stops at
1796.8 while the navmesh has no bridge).
usage: underbridge.py <batch dir>..."""
import glob, gzip, json, re, sys

runs = under = 0
for lane in sorted(p for b in sys.argv[1:] for p in glob.glob(b + "/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "gd":
            continue
    except (OSError, KeyError, ValueError):
        continue
    start, low, rhino = None, {}, ""
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8 or c[1] != "state":
            continue
        t = int(c[0])
        if start is None and c[7].startswith("creature_engage:") and "spawn_id=127207 " in c[7]:
            start, rhino = t, re.search(r"pos=([-\d.,]+)", c[7]).group(1)
        elif start is not None and t - start <= 90000 and c[7].startswith("pos:"):
            x, y, z = map(float, c[7][4:].split()[0].split(",")[:3])
            if 1750 <= x <= 1810 and 730 <= y <= 765 and z < 114:
                low[c[2]] = low.get(c[2], 0) + 1
    if start is None:
        continue
    runs += 1
    under += bool(low)
    if low:
        print(f"{lane.split('/')[-2]}/{lane.split('/')[-1]} t={start // 1000}s rhino at {rhino} under: {low}")
print(f"gundrak runs with the rhino fight: {runs}, with a member under the bridges: {under}")
