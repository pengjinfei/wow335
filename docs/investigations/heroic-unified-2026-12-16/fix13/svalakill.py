#!/usr/bin/env python3
"""Svala's ritual: how many of the three channelers (27281) die before the ritual ends (25 s), when the last one
dies, who was sacrificed (target of Paralyze 48278) and what that member took during the ritual.
usage: svalakill.py <batch dir>... [-v]"""
import collections, glob, gzip, json, re, statistics, sys

ROLES = ["tank", "priest", "rogue", "mage", "shaman"]
verbose = "-v" in sys.argv
rows = []
for lane in sorted(p for b in sys.argv[1:] if b != "-v" for p in glob.glob(b + "/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "up":
            continue
    except (OSError, KeyError, ValueError):
        continue
    members, t0, victim, dead, last_hp, taken, hits = set(), None, None, {}, {}, 0, collections.Counter()
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8:
            continue
        t = int(c[0])
        if c[1] == "state" and c[7].startswith("pos:"):
            members.add(int(c[2]))
        elif c[1] == "spell" and c[4] == "48278" and c[5] == "27281" and t0 is None:
            t0, victim = t, int(c[3])
        elif t0 is not None and t - t0 <= 26000:
            if c[1] == "state" and c[5] == "27281" and c[7].startswith("unit:"):
                last_hp[c[2]] = (int(re.search(r"hp=(\d+)/", c[7]).group(1)), t - t0)  # sampled once a second
            elif c[1] == "damage" and int(c[3]) == victim:
                taken += int(c[6])
            elif c[1] == "spell" and c[4] == "59408":
                hits[int(c[3])] += 1
    if t0 is None:
        continue
    # a channeler that is no longer sampled before the ritual's end died (the survivors despawn at 25 s)
    dead = {g: seen for g, (hp, seen) in last_hp.items() if seen < 23000}
    tank = min(members)
    role = lambda g: ROLES[g - tank] if 0 <= g - tank < 5 else "?"
    rows.append((lane.split("/")[-2] + "/" + lane.split("/")[-1], role(victim), len(dead), max(dead.values(), default=0),
                 taken, {role(g): n for g, n in hits.items()}))
print(f"rituals: {len(rows)}")
for k in range(4):
    sub = [r for r in rows if r[2] == k]
    if sub:
        print(f"  {k} of 3 channelers dead by 25 s: {len(sub):3} runs; sacrificed took med {statistics.median(r[4] for r in sub):.0f} "
              f"max {max(r[4] for r in sub)}; last death med {statistics.median(r[3] for r in sub) / 1000:.1f} s")
print("sacrificed role:", dict(collections.Counter(r[1] for r in rows)))
print("hits on channelers (59408 applications) per ritual, median by role:",
      {ro: statistics.median(r[5].get(ro, 0) for r in rows) for ro in ROLES})
if verbose:
    for r in rows:
        print("  ", *r)
