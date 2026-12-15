"""First-second add hits to the healer, grouped by portal, with previous heal movement and lowest team HP."""
from collections import Counter
import gzip
from pathlib import Path
import re
import sys

from first import kind

counts = Counter()
for arg in sys.argv[1:]:
    for file in sorted(Path(arg).glob("realm*/events.tsv.gz")):
        actions, first, hp, events = {}, {}, {}, {}
        healer = None
        for line in gzip.open(file, "rt"):
            t, event, src, dst, spell, entry, amount, info = line.rstrip("\n").split("\t", 7)
            t = int(t)
            if info.startswith("resource:hp="):
                num, den = map(int, info.split()[0].split("=")[1].split("/"))
                hp[src] = num * 100 / den if den else 0
            elif info.startswith("heal_actions:"):
                healer = src
                if "A:reach party member to heal - OK" in info and len(hp) == 5:
                    actions[t] = min(hp.values())
            elif info.startswith("creature_engage:") and kind.get(int(entry)) == "adds":
                match = re.search(r"Entry: 31011 +Low: (\d+)", info)
                if match:
                    first.setdefault(src, (t, match[1]))
            elif event == "damage" and dst == healer and spell == "0" and int(amount) > 0 and src in first:
                start, portal = first[src]
                if 0 <= t-start <= 1000:
                    key = next((k for k in events if k[0] == portal and 0 <= t-k[1] <= 1000), (portal, t))
                    events[key] = events.get(key, 0) + int(amount)
        for (portal, t), damage in events.items():
            move = max((s for s in actions if 0 < t-s <= 5000), default=None)
            label = "no-reach" if not move else ("above65" if actions[move] > 65 else "at-or-below65")
            counts[label] += 1
            print(file.parent.parent.name, file.parent.name, t, damage, move, round(actions.get(move, 0), 1), label)
print(counts)
