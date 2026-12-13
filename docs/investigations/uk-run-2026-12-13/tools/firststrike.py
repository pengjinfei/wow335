"""Who strikes each mob first (first damage event from a member to it): the tank, or a non-tank before the tank.
Mobs already in combat with someone else when struck (the victim of a mob damage before) are not counted.

usage: firststrike.py <realm dir>...   -> per member: first strikes; rows for non-tank first strikes
"""
import gzip, sys
from collections import Counter

MEMBERS = {"1051", "1052", "1053", "1054", "1055"}
tally, rows = Counter(), []
for d in sys.argv[1:]:
    seen = set()
    for line in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 7 or f[1] != "damage":
            continue
        src, dst = f[2], f[3]
        if src in MEMBERS and dst not in MEMBERS and dst not in seen:
            seen.add(dst)
            tally[src] += 1
            if src != "1051":
                rows.append((d.split("/")[-2] + "/" + d.split("/")[-1], int(f[0]) // 1000, dst, src))
        elif src not in MEMBERS and dst in MEMBERS:
            seen.add(src)
for r in rows:
    print(*r)
print("first strikes by member:", dict(sorted(tally.items())), "runs", len(sys.argv) - 1)
