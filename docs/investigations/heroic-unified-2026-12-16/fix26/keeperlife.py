#!/usr/bin/env python3
"""Portal keepers and guardians (30660, 30695): how long each lived, by portal.

A keeper sends a squad every 20 s until it dies, so one left alive for minutes is the run's risk.
usage: keeperlife.py <data dir> <batch>... [--list]
"""
import collections, glob, gzip, json, re, sys

PORTALS = {"NW": (1877.5, 850.1), "NE": (1918.4, 853.4), "E": (1936.1, 803.2), "SE": (1927.6, 758.4),
           "SW": (1890.6, 753.5), "floor": (1908.3, 809.7)}
n = collections.Counter(); late = collections.Counter(); runs = 0; secs = collections.Counter()
for g in [a for a in sys.argv[2:] if a != "--list"]:
    for lane in sorted(glob.glob(f"{sys.argv[1]}/{g}/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
                continue
        except Exception:
            continue
        runs += 1; first = {}; last = {}; where = {}
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            if "\tunit:pos=" not in line:
                continue
            c = line.rstrip("\n").split("\t")
            if c[5] not in ("30660", "30695"):
                continue
            t = int(c[0]) / 1000
            if c[2] not in first:
                first[c[2]] = t
                x, y = (float(v) for v in re.match(r"unit:pos=([-\d.]+),([-\d.]+)", c[7]).groups())
                where[c[2]] = min(PORTALS, key=lambda k: (PORTALS[k][0] - x) ** 2 + (PORTALS[k][1] - y) ** 2)
            if "alive=true" in c[7]:
                last[c[2]] = t
        for k in first:
            life = last.get(k, first[k]) - first[k]
            n[where[k]] += 1; secs[where[k]] += life
            if life > 90:
                late[where[k]] += 1
                if "--list" in sys.argv:
                    print(f"  {'/'.join(lane.split('/')[-2:])} {where[k]} keeper alive {first[k]:.0f}-{last[k]:.0f} s ({life:.0f} s)")
print(f"runs={runs} keepers={sum(n.values())} alive over 90 s={sum(late.values())}  by portal: " +
      " ".join(f"{k} {late[k]}/{n[k]}" for k in PORTALS))
