"""Tank pulls that end at once: AI ticks of the tank (Mgbgxhanfive) between its last "pull action - OK" and
"pull end - OK". 0-1 ticks = the pull ended on the tick after the throw, before the mob could walk over.

usage: pullend.py <realm dir>...     needs realmN/Playerbots.txt.gz; prints per run: early/total, then the sum.
"""
import gzip, sys

TANK = "Mgbgxhanfive"
early_sum = total_sum = 0
for d in sys.argv[1:]:
    ticks, thrown, early, total = 0, None, 0, 0
    for line in gzip.open(d + "/Playerbots.txt.gz", "rt", errors="replace"):
        if not line.startswith(TANK):
            continue
        if "--- AI Tick ---" in line:
            ticks += 1
        elif "A:pull action - OK" in line:
            thrown = ticks
        elif "A:pull end - OK" in line and thrown is not None:
            total += 1
            early += ticks - thrown <= 1
            thrown = None
    early_sum += early
    total_sum += total
    print(d.split("investigations/")[-1], f"{early}/{total}")
print(f"pulls ended within 1 tick of the throw: {early_sum}/{total_sum}")
