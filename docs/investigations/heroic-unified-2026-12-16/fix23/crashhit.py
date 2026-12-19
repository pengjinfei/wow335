#!/usr/bin/env python3
"""Ahn'kahet, the Forgotten Ones' Shadow Crash: casts, casts that hit anyone, hits on non-tanks.

usage: crashhit.py <data dir holding batch dirs> [batch glob, default *]
A cast: a spell row 60848/60833. A hit: a damage row 60849/60836/60834 from the same caster within 15 s.
"""
import glob, gzip, json, sys
runs = casts = hitcasts = hits = offtank = 0
for lane in sorted(glob.glob(f"{sys.argv[1]}/{sys.argv[2] if len(sys.argv) > 2 else '*'}/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "ak":
            continue
    except (OSError, ValueError, KeyError, IndexError):
        continue
    runs += 1
    tank, pend, counted = None, {}, set()
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8:
            continue
        if tank is None and c[7].startswith("pos:"):
            tank = c[2]
        if c[1] == "spell" and c[4] in ("60848", "60833"):
            casts += 1
            pend[c[2]] = (int(c[0]), casts)
        elif c[1] == "damage" and c[4] in ("60849", "60836", "60834") and c[2] in pend and int(c[0]) - pend[c[2]][0] < 15000:
            hits += 1
            offtank += c[3] != tank
            if pend[c[2]][1] not in counted:
                counted.add(pend[c[2]][1])
                hitcasts += 1
print(f"runs={runs} casts={casts} casts that hit={hitcasts} hits={hits} hits on non-tanks={offtank}")
