#!/usr/bin/env python3
"""Xevozz (Violet Hold): Ethereal Sphere Arcane Explosion (59477, 8 yd) on the casters, and how far they stand from him.

usage: xevozz.py <batch dir>...   (every realm dir of a Violet Hold run in which Xevozz was fought)
"""
import collections
import glob
import gzip
import json
import math
import sys

ROLES = ["tank", "priest", "rogue", "mage", "shaman"]
CASTERS = (1, 3, 4)
total = collections.Counter()
for batch in sys.argv[1:]:
    for lane in sorted(glob.glob(batch.rstrip("/") + "/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
                continue
        except (OSError, ValueError, KeyError, IndexError):
            continue
        tank = None
        pos, boss, hits, dmg, deaths = collections.defaultdict(dict), {}, collections.Counter(), collections.Counter(), []
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            sec = int(c[0]) // 1000
            if c[7].startswith("pos:"):
                g = int(c[2])
                if tank is None:
                    tank = g
                if tank <= g <= tank + 4:
                    x, y = c[7][4:].split(",")[:2]
                    pos[g - tank][sec] = (float(x), float(y))
            elif c[5] in ("29266", "32582") and c[7].startswith("unit:pos=") and "combat=true" in c[7]:
                x, y = c[7].split(" ")[0][9:].split(",")[:2]
                boss[sec] = (float(x), float(y))
            elif c[1] == "damage" and c[4] in ("59477", "54211") and tank is not None and tank < int(c[3]) <= tank + 4:
                hits[int(c[3]) - tank] += 1
                dmg[int(c[3]) - tank] += int(c[6])
            elif c[1] == "death" and tank is not None and tank <= int(c[2]) <= tank + 4:
                deaths.append((sec, ROLES[int(c[2]) - tank]))
        if not boss:
            continue
        first, last = min(boss), max(boss)
        near = sum(1 for t, b in boss.items() for i in CASTERS
                   if t in pos[i] and math.hypot(pos[i][t][0] - b[0], pos[i][t][1] - b[1]) <= 11.0)
        seen = sum(1 for t in boss for i in CASTERS if t in pos[i])
        casterHits = sum(hits[i] for i in CASTERS)
        casterDmg = sum(dmg[i] for i in CASTERS)
        died = [d for d in deaths if first <= d[0] <= last + 5]
        print(f"{lane.split('/')[-2]}/{lane.split('/')[-1]} fight {last - first:3d} s | casters within 11 yd of him "
              f"{near}/{seen} samples | sphere explosions on casters {casterHits} hits {casterDmg} | on the rogue "
              f"{hits[2]} hits {dmg[2]} | deaths {died}")
        total["runs"] += 1
        total["near"] += near
        total["seen"] += seen
        total["hits"] += casterHits
        total["dmg"] += casterDmg
        total["deaths"] += len(died)
print(f"TOTAL {total['runs']} fights | casters within 11 yd {total['near']}/{total['seen']} | sphere explosions on "
      f"casters {total['hits']} hits {total['dmg']} | deaths {total['deaths']}")
