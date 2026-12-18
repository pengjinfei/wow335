#!/usr/bin/env python3
"""Gortok Palehoof's Arcing Smash (48260, a 10 yd cone at his victim) on members other than the tank, by slot (fix10).
Impale (48261/59268) is cast at a random member and is not counted.

usage: gortok.py <data dir> <batch> [<batch> ...]        slots: tank +1 priest, +2 rogue, +3 mage, +4 shaman
"""
import collections, glob, gzip, json, sys

SLOT = {1: "priest", 2: "rogue", 3: "mage", 4: "shaman"}
root, batches = sys.argv[1], sys.argv[2:]
runs = 0; hits = collections.Counter(); dmg = collections.Counter(); rows = []
for b in batches:
    for lane in sorted(glob.glob(f"{root}/{b}/realm*")):
        try:
            if "up-run" not in json.load(open(lane + "/terminal.json"))["scenario"]:
                continue
        except FileNotFoundError:
            continue
        runs += 1
        tank = None; smash = []
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            f = line.rstrip("\n").split("\t")
            if len(f) < 8:
                continue
            if f[1] == "damage" and f[5] == "26687" and f[4] == "48260":
                smash.append((int(f[0]) // 1000, f[3], int(f[6] or 0)))
            elif f[1] == "state" and f[7].startswith("tank_state:") and "tank=true" in f[7]:
                tank = f[2]
        for t, v, a in smash:
            slot = SLOT.get(int(v) - int(tank)) if tank and v.isdigit() else None
            if slot:
                hits[slot] += 1; dmg[slot] += a; rows.append((b, lane.rsplit("/", 1)[1], t, slot, a))
casters = sum(hits[s] for s in ("priest", "mage", "shaman"))
print(" ".join(batches), "Utgarde Pinnacle runs:", runs, "Arcing Smash on non-tanks:", dict(hits), "damage:", dict(dmg))
print("  on casters and the healer:", casters)
for r in rows:
    print("   ", *r)
