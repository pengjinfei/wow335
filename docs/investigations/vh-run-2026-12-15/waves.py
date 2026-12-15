"""Separate portal spawns from wave contacts on the way to the seal. One row per distinct enemy."""
from collections import Counter
import gzip
from math import dist
from pathlib import Path
import re
import sys

from first import kind

BOSSES = {29316, 29315, 29266, 29313, 29312, 29314, 31134}
counts = Counter()
bosses = Counter()
for root in sys.argv[1:]:
    for path in sorted(Path(root).glob("realm*/events.tsv.gz")):
        first, keeper, pos = {}, {}, {}
        swings = []
        tank = None
        for line in gzip.open(path, "rt"):
            t, event, src, dst, spell, entry, amount, info = line.rstrip("\n").split("\t", 7)
            t, entry = int(t), int(entry)
            if info.startswith("tank_state:"):
                tank = src
            elif info.startswith("pos:"):
                pos[src] = tuple(map(float, info[4:].split(",")))
            elif info.startswith("creature_engage:") and src not in first:
                group = kind.get(entry)
                if entry in BOSSES:
                    bosses[entry] += 1
                match = re.search(r"Entry: 31011 +Low: (\d+)", info)
                if not match:
                    continue
                portal = match[1]
                if group == "keeper":
                    keeper[portal] = t
                xyz = tuple(map(float, re.search(r" pos=([^ ]+)", info)[1].split(",")))
                gap = dist(pos[tank], xyz) if tank in pos else None
                first[src] = t, portal, group, dst, gap
            elif event == "damage" and spell == "0" and int(amount) > 0:
                swings.append((src, dst, t, int(amount)))
        assert tank in pos and first
        seen = set()
        for src, victim, t, damage in swings:
            if src not in first or victim == tank or victim not in pos or src in seen:
                continue
            start, portal, group, dst, gap = first[src]
            if group not in ("adds", "elite") or not 0 <= t - start <= 1000:
                continue
            seen.add(src)
            band = "unknown" if gap is None else ("near" if gap <= 10 else "away")
            stage = "before_keeper" if group == "adds" and keeper.get(portal, float("inf")) > start + 1000 else group
            counts[stage, band] += 1
            print(path.parent.parent.name, path.parent.name, t, stage, portal, src, victim, damage,
                  round(gap, 1) if gap is not None else "?")
print("First second melee to non-tanks by tank distance at contact", counts)
print("Bosses by first engagement", bosses)
