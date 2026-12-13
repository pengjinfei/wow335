"""How long the tank's pull state is held after the throw, in its own AI ticks (pull action OK -> pull end OK), as
a histogram. Long holds (the 15 s cap) freeze the tank: PullMultiplier zeroes every action but follow / facing.

usage: pullhold.py <realm dir>...
"""
import gzip, sys
from collections import Counter

TANK = "Mgbgxhanfive"
bins = Counter()
for d in sys.argv[1:]:
    ticks, thrown, tick_ms = 0, None, []
    for line in gzip.open(d + "/Playerbots.txt.gz", "rt", errors="replace"):
        if not line.startswith(TANK):
            continue
        if "--- AI Tick ---" in line:
            ticks += 1
        elif "A:pull action - OK" in line and thrown is None:
            thrown = ticks
        elif "A:pull end - OK" in line and thrown is not None:
            n = ticks - thrown
            bins["0-1" if n <= 1 else "2-10" if n <= 10 else "11-30" if n <= 30 else "31-60" if n <= 60 else "61-120" if n <= 120 else ">120"] += 1
            thrown = None
total = sum(bins.values())
print("pulls", total, {k: bins[k] for k in ("0-1", "2-10", "11-30", "31-60", "61-120", ">120")})
