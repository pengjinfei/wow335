"""Out-of-combat healer while the tank is in a fight and the group is wounded. One sample per healer update."""
from collections import Counter
from pathlib import Path
import gzip
import re
import sys

total = Counter()
for arg in sys.argv[1:]:
    for f in Path(arg).glob('realm*/events.tsv.gz'):
        tank = healer = None
        hurt = False
        waiting = False
        streak = 0
        for row in gzip.open(f, "rt"):
            t, event, src, dst, spell, entry, amount, info = row.rstrip("\n").split("\t", 7)
            if info.startswith("heal_actions:"):
                healer = src
                if 'A:await off portal - OK' in info:
                    waiting = True
            if info.startswith("tank_state:"):
                tank = src
            if info.startswith("resource:hp="):
                if src == tank:
                    hp, limit = map(int,info.split()[0].split("=")[1].split("/"))
                    hurt = "in_combat=true" in info and 0 < hp < 0.65*limit
                if src == healer and tank:
                    if hurt and "in_combat=false alive=true" in info:
                        total["samples"] += 1
                        total["await"] += waiting
                        streak += 1
                        if streak == 5:
                            print(f.parent.parent.name, f.parent.name, t, "5 consecutive updates")
                        total["longest"] = max(streak, total["longest"])
                    else:
                        streak = 0
                    waiting = False
print(total)
