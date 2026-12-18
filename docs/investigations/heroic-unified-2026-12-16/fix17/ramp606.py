#!/usr/bin/env python3
"""Utgarde Pinnacle, the two Savages at the foot of the ramp (spawns 126075/126077, pack 606 -> 565) against pack 602
upstairs: which is engaged first, and whether by the same member. usage: ramp606.py <batch dir>..."""
import sys, glob, gzip, json, re, collections
order = collections.Counter(); n = 0
for d in sys.argv[1:]:
    for lane in sorted(glob.glob(d + "/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "up": continue
        except Exception: continue
        low = up = None
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            if "creature_engage" not in line: continue
            sp = int(re.search(r"spawn_id=(\d+)", line).group(1)); t = int(line.split("\t")[0]) / 1000
            who = re.search(r"victim=(\S+)", line).group(1)
            if sp in (126075, 126077) and low is None: low = (t, who)
            if sp in (126083, 126087, 126088) and up is None: up = (t, who)
        if not low or not up: continue
        n += 1; gap = low[0] - up[0]
        order[("foot first" if gap < -8 else "upstairs first" if gap > 8 else "within 8 s") + (", same member" if low[1] == up[1] else ", different members")] += 1
print("runs", n)
for k, v in order.most_common(): print(f"  {k:36s} {v}")
