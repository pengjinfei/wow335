"""Damage a non-tank takes from mobs while the tank is held in its pull (a tank_actions row that second carries
"Multiplier pull made action": every action but follow / facing / return-to-pull is zeroed, taunts included).

usage: lockhit.py <realm dir>...   -> per run: locked seconds, locked seconds with a non-tank hit, damage taken then
"""
import gzip, sys
from collections import defaultdict

TANK, OTHERS = "1051", {"1052", "1053", "1054", "1055"}
tot_runs = tot_sec = tot_dmg = 0
for d in sys.argv[1:]:
    locked, hits = set(), defaultdict(int)
    for line in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 7:
            continue
        sec = int(f[0]) // 1000
        if f[1] == "state" and f[2] == TANK and "Multiplier pull made action" in f[-1]:
            locked.add(sec)
        elif f[1] == "damage" and f[3] in OTHERS and f[2] not in OTHERS and f[2] != TANK:
            hits[sec] += int(f[6] or 0)
    s = sorted(x for x in hits if x in locked or x - 1 in locked)
    dmg = sum(hits[x] for x in s)
    tot_runs += 1
    tot_sec += len(s)
    tot_dmg += dmg
    print(d, "locked_s", len(locked), "hit_s", len(s), "dmg", dmg)
print("TOTAL runs", tot_runs, "locked seconds with a non-tank hit", tot_sec, "damage", tot_dmg,
      "per run %.0f" % (tot_dmg / max(tot_runs, 1)))
