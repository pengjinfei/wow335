#!/usr/bin/env python3
"""Utgarde Pinnacle: Skadi's Whirlwind (59323) hits per member. usage: whirl.py <data dir> <batch>... [--list]"""
import collections, glob, gzip, json, sys

args = [a for a in sys.argv[2:] if a != "--list"]
runs = anyhit = many = 0
for g in args:
    for lane in sorted(glob.glob(f"{sys.argv[1]}/{g}/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "up":
                continue
        except Exception:
            continue
        runs += 1; tank = None; hits = collections.Counter()
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            if tank is None:
                c = line.split("\t")
                if len(c) >= 8 and c[7].startswith("pos:"):
                    tank = int(c[2])
                continue
            if "\t59323\t" in line:
                c = line.split("\t")
                if c[1] == "damage" and c[4] == "59323" and 0 < int(c[3]) - tank <= 4:
                    hits["TPRMS"[int(c[3]) - tank]] += 1
        anyhit += bool(hits); many += any(n >= 2 for n in hits.values())
        if hits and "--list" in sys.argv:
            print(" ", "/".join(lane.split("/")[-2:]), dict(hits))
print(f"runs={runs} with a non-tank hit={anyhit} with a non-tank hit twice or more={many}")
