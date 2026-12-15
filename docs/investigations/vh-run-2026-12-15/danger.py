"""Count entry-specific danger before and after a wave. All durations use logged simulation time."""
from collections import Counter, defaultdict
import gzip
from math import dist
from pathlib import Path
import re
import sys

from first import kind

total = Counter()
for arg in sys.argv[1:]:
    for path in sorted(Path(arg).glob("realm*/events.tsv.gz")):
        tank = None
        pos, adds, first = {}, {}, {}
        stabs, hits = defaultdict(list), defaultdict(list)
        for line in gzip.open(path, "rt"):
            t, event, src, dst, spell, entry, amount, info = line.rstrip("\n").split("\t", 7)
            t, entry = int(t), int(entry)
            if info.startswith("tank_state:"):
                tank = src
            elif info.startswith("pos:"):
                pos[src] = tuple(map(float, info[4:].split(",")))
            elif info.startswith("creature_engage:") and src not in first:
                first[src] = t
                if kind.get(entry) == "adds" and tank in pos:
                    xyz = tuple(map(float, re.search(r" pos=([^ ]+)", info)[1].split(",")))
                    gap = dist(pos[tank], xyz)
                    total["adds"] += 1
                    total["tank_over_12"] += gap > 12
                    if dst in pos and dst != tank and gap > 12:
                        total["away_non_tank"] += 1
                    adds[src] = t
                elif entry == 32191:
                    total["stalkers"] += 1
            elif event == "damage" and int(amount) > 0 and dst != tank and dst in pos:
                if spell == "58471":
                    total["stabs"] += 1
                    stabs[dst].append(t)
                if src in adds and spell == "0" and 1000 < t-adds[src] <= 10000:
                    total["late_hits"] += 1
                    if dist(pos[tank], pos[dst]) > 8:
                        total["late_over_8"] += 1
                        hits[dst].append(t)
        for data, label, window in ((stabs, "double_stab", 500), (hits, "triple_away", 3000)):
            for dst, times in data.items():
                group = []
                for t in times:
                    group = [s for s in group if s >= t-window] + [t]
                    if len(group) >= (2 if data is stabs else 3):
                        total[label] += 1
                        print(path.parent.parent.name, path.parent.name, t, dst, label)
                        group.clear()
print(total)
