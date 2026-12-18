#!/usr/bin/env python3
"""Svala's ritual: Shadows in the Dark (59408) stacks and damage per member, per run.
usage: svalastacks.py <batch dir>...   (pinnacle runs only; one line per role, then the runs over CAP stacks)"""
import collections, glob, gzip, json, statistics, sys

ROLES = ["tank", "priest", "rogue", "mage", "shaman"]
CAP = 14
peak, dmg, over, runs = collections.defaultdict(list), collections.defaultdict(list), [], 0
for lane in sorted(p for b in sys.argv[1:] for p in glob.glob(b + "/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "up":
            continue
    except (OSError, KeyError, ValueError):
        continue
    members, stacks, taken, died = set(), collections.Counter(), collections.Counter(), set()
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8:
            continue
        if c[1] == "state" and c[7].startswith("pos:"):
            members.add(int(c[2]))
        elif c[4] == "59408" and c[1] == "state" and c[7].startswith("aura:on"):
            stacks[int(c[2])] = max(stacks[int(c[2])], int(c[6]))
        elif c[4] == "59408" and c[1] == "damage":
            taken[int(c[3])] += int(c[6])
        elif c[1] == "death" and stacks.get(int(c[3] if c[3] != "0" else c[2])):
            died.add(int(c[3] if c[3] != "0" else c[2]))
    if not stacks:
        continue
    runs += 1
    tank = min(members)
    for g in stacks:
        role = ROLES[g - tank] if 0 <= g - tank < 5 else "?"
        peak[role].append(stacks[g]); dmg[role].append(taken[g])
        if stacks[g] > CAP:
            over.append((lane.split("/")[-2] + "/" + lane.split("/")[-1], role, stacks[g], taken[g]))
print(f"runs with the ritual: {runs}")
for role in ROLES:
    if peak[role]:
        p = sorted(peak[role])
        print(f"{role:7} runs={len(p):3} peak stacks med={statistics.median(p):4.0f} p90={p[int(len(p)*.9)]:3} max={p[-1]:3} "
              f"over {CAP}: {sum(x > CAP for x in p):3}   damage med={statistics.median(dmg[role]):6.0f} max={max(dmg[role])}")
print(f"runs with a member over {CAP} stacks: {len({o[0] for o in over})}")
for o in sorted(over, key=lambda o: -o[2])[:8]:
    print("  ", *o)
