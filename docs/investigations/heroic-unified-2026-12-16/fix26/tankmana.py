#!/usr/bin/env python3
"""Cost counter for 'the tank does not drink with a portal open': the tank's mana through the run.

usage: tankmana.py <data dir> <batch>...
"""
import glob, gzip, re, statistics, sys

lows = []; dry = 0
for g in sys.argv[2:]:
    for lane in sorted(glob.glob(f"{sys.argv[1]}/{g}/realm*")):
        tank = None; low = 100.0; under = 0
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            if tank is None and c[7].startswith("pos:"):
                tank = c[2]
            if c[2] == tank and c[7].startswith("resource:"):
                m = re.search(r"power_type=0 power=(\d+)/(\d+)", c[7])
                if m and int(m.group(2)):
                    pct = 100.0 * int(m.group(1)) / int(m.group(2))
                    low = min(low, pct); under += pct < 10
        lows.append(low); dry += under > 0
print(f"runs={len(lows)} tank lowest mana: median {statistics.median(lows):.0f}% min {min(lows):.0f}%; runs with the tank under 10% mana={dry}")
