#!/usr/bin/env python3
"""Where a dungeon's run time goes (fix11): seconds the tank is in combat and out of it, gate waits, fights started.

usage: timesplit.py <dungeon key> <batch dir> [<batch dir> ...]
"""
import glob, gzip, json, re, statistics, sys

key = sys.argv[1]; rows = []
for batch in sys.argv[2:]:
    for lane in sorted(glob.glob(batch + "/realm*")):
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != key:
            continue
        fight = idle = fights = 0; last = None; was = False
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            f = line.split("\t", 8)
            if len(f) < 8 or not f[7].startswith("tank_state:"):
                continue
            t = int(f[0]); now = "combat=true" in f[7]
            if last is not None and t - last < 5000:
                if was: fight += t - last
                else: idle += t - last
            fights += now and not was; last = t; was = now
        gate = sum(int(m) for m in re.findall(r"cc gate open: \w+ icons=\d held=\d waited=(\d+)ms",
                                                gzip.open(lane + "/Playerbots.txt.gz", "rt", errors="replace").read()))
        rows.append((fight // 1000, idle // 1000, gate // 1000, fights)); print(lane[-9:], *rows[-1])
print("runs", len(rows), "median: fight s", statistics.median(r[0] for r in rows), "idle s", statistics.median(r[1] for r in rows),
      "gate wait s", statistics.median(r[2] for r in rows), "fights", statistics.median(r[3] for r in rows))
