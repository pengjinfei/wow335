#!/usr/bin/env python3
"""Ahn'kahet: who the patrol of node 577 (spawns 131868, 131875, 131884) goes for first, and where.

usage: patrol.py <data dir> <batch>... [--list]
"""
import glob, gzip, json, math, re, sys

SPAWNS = {"131868", "131875", "131884"}
SPOT = (643.6, -883.7)
args = [a for a in sys.argv[2:] if a != "--list"]
runs = met = nontank = low = dead = atspot = 0
for g in args:
    for lane in sorted(glob.glob(f"{sys.argv[1]}/{g}/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "ak":
                continue
        except Exception:
            continue
        runs += 1
        tank = None; first = None; tpos = None; hp = []
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            if c[7].startswith("pos:"):
                if tank is None:
                    tank = int(c[2])
                if int(c[2]) == tank and first is None:
                    tpos = tuple(float(v) for v in c[7][4:].split(",")[:2])
            elif first is None and c[7].startswith("creature_engage:") and "victim_member=true" in c[7]:
                m = re.search(r"origin:spawn_id=(\d+)", c[7])
                if m and m.group(1) in SPAWNS:
                    first = (int(c[0]) / 1000, int(c[3]) - tank, math.dist(tpos, SPOT) if tpos else -1)
            elif first and first[1] and c[7].startswith("resource:hp=") and int(c[2]) == tank + first[1] and \
                    0 <= int(c[0]) / 1000 - first[0] < 8:
                a, b = c[7][12:].split(" ")[0].split("/")
                hp.append(int(a) / max(int(b), 1))
        if not first:
            continue
        met += 1
        atspot += first[2] <= 8
        if first[1]:
            nontank += 1; lo = min(hp or [1]); low += lo < 0.5; dead += lo <= 0
        if "--list" in sys.argv:
            print(f"  {lane.split('/')[-2]}/{lane.split('/')[-1]} {first[0]:.0f} s first on {'TPRMS'[first[1]]}, tank {first[2]:.0f} yd from the pull spot")
print(f"runs={runs} met the patrol={met} tank within 8 yd of the pull spot={atspot} first on non-tank={nontank} under 50%={low} dead={dead}")
