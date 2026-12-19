#!/usr/bin/env python3
"""Forgotten Ones (30414, the corridor before Volazj): what reaches the ranged members.

Shadow Nova (60845/60851) is 10 yd round the caster, Psychic Scream (34322) 8 yd, Shadow Crash (60849) 10 yd round
where it lands. Ranged = priest, mage, shaman (member offsets 1, 3, 4).
usage: forgotten.py <data dir> <batch>... [--list]
"""
import glob, gzip, json, sys

NOVA, SCREAM, CRASH = {"60845", "60851"}, "34322", "60849"
runs = nova = fear = crash = crash_feared = dead = 0
for g in [a for a in sys.argv[2:] if a != "--list"]:
    for lane in sorted(glob.glob(f"{sys.argv[1]}/{g}/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "ak":
                continue
        except Exception:
            continue
        runs += 1; tank = None; feared = {}; row = [0, 0, 0, 0, 0]
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            t = int(c[0]) / 1000
            if tank is None:
                if c[7].startswith("pos:"):
                    tank = int(c[2])
                continue
            if c[1] == "state" and c[4] == SCREAM and c[7].startswith("aura:on") and int(c[2]) - tank in (1, 3, 4):
                row[1] += 1; feared[int(c[2])] = t
            elif c[1] == "damage" and c[3].isdigit() and int(c[3]) - tank in (1, 3, 4):
                if c[4] in NOVA:
                    row[0] += 1
                elif c[4] == CRASH:
                    row[2] += 1; row[3] += t - feared.get(int(c[3]), -99) < 5
            elif c[1] == "death" and int(c[2]) - tank in (1, 3, 4) and t - feared.get(int(c[2]), -99) < 6:
                row[4] += 1
        nova += row[0]; fear += row[1]; crash += row[2]; crash_feared += row[3]; dead += row[4]
        if "--list" in sys.argv:
            print(f"  {'/'.join(lane.split('/')[-2:])} nova {row[0]} feared {row[1]} crash {row[2]} (feared {row[3]}) dead {row[4]}")
print(f"runs={runs} on ranged members: Shadow Nova hits={nova} fears={fear} Shadow Crash hits={crash} of those while feared={crash_feared} dead while feared={dead}")
