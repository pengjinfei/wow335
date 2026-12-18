#!/usr/bin/env python3
"""Ahn'kahet: who a pack sees first, and whether the next pack joins within 20 s.

usage: akpatrol.py <first pack's spawn ids, comma separated> <next pack's spawn ids> <batch dir>...
"""
import collections
import glob
import gzip
import json
import re
import sys

ROLE = {"a": "tank", "b": "priest", "c": "rogue", "d": "mage", "e": "shaman"}
first_ids = {int(v) for v in sys.argv[1].split(",")}
next_ids = {int(v) for v in sys.argv[2].split(",")}
total = collections.Counter()
for batch in sys.argv[3:]:
    for lane in sorted(glob.glob(batch.rstrip("/") + "/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "ak":
                continue
        except (OSError, ValueError, KeyError, IndexError):
            continue
        first = nxt = None
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            if "creature_engage" not in line:
                continue
            spawn = re.search(r"spawn_id=(\d+)", line)
            if not spawn:
                continue
            sec = int(line.split("\t", 1)[0]) / 1000
            victim = re.search(r"victim=(\S+)", line).group(1)
            role = ROLE.get(victim[6] if len(victim) > 6 else "", "?")
            dist = float(re.search(r"victim_dist=([\d.]+)", line).group(1))
            pos = re.search(r"pos=([-\d.]+),([-\d.]+)", line).groups()
            if int(spawn.group(1)) in first_ids and first is None:
                first = (sec, role, dist, pos)
            elif int(spawn.group(1)) in next_ids and nxt is None:
                nxt = (sec, role, dist)
        if not first:
            continue
        total["runs"] += 1
        total["first on " + ("the tank" if first[1] == "tank" else "a non-tank")] += 1
        joined = nxt is not None and nxt[0] - first[0] < 20.0
        total["next pack within 20 s"] += joined
        if first[1] != "tank" or joined:
            print(f"{lane.split('/')[-2]}/{lane.split('/')[-1]} first {first[0]:.0f} s on {first[1]} at {first[2]:.0f} yd "
                  f"({float(first[3][0]):.0f},{float(first[3][1]):.0f})"
                  + (f" | next pack {nxt[0] - first[0]:+.0f} s on {nxt[1]}" if nxt else ""))
print(dict(total))
