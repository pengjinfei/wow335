"""How often a non-tank ran into a spawn despite already being outside the aggro radius."""
from collections import Counter, defaultdict, deque
import gzip
from math import dist
from pathlib import Path
import re
import sys

from first import kind
from elite import PORTALS

counts = Counter()
for arg in sys.argv[1:]:
    for file in sorted(Path(arg).glob("realm*/events.tsv.gz")):
        seen = set()
        tank = None
        samples = defaultdict(lambda: deque(maxlen=5))
        for line in gzip.open(file, "rt"):
            t, event, src, dst, spell, entry, amount, info = line.rstrip("\n").split("\t", 7)
            t = int(t)
            if info.startswith("tank_state:"):
                tank = src
            elif info.startswith("pos:"):
                samples[src].append((t, tuple(map(float, info[4:].split(",")))))
            elif info.startswith("creature_engage:") and src not in seen:
                seen.add(src)
                group = kind.get(int(entry))
                if group not in ("elite", "adds") or not samples[tank]:
                    continue
                enemy = tuple(map(float, re.search(r" pos=([^ ]+)", info)[1].split(",")))
                portal = min(PORTALS, key=lambda p: dist(p, enemy))
                if dist(portal, enemy) > 2.5 or (group == "elite" and dist(samples[tank][-1][1], portal) > 8):
                    continue
                counts[group, "all"] += 1
                if dst == tank or not samples[dst]:
                    continue
                d = [round(dist(p, portal), 1) for ts, p in samples[dst] if t-ts <= 4000]
                if not d:
                    continue
                counts[group, "inbound" if max(d) >= 23 and d[-1] < 23 else "other"] += 1
                print(file.parent.parent.name, file.parent.name, group, t, dst, d)
print(counts)
