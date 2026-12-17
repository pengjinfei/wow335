"""Ahn'kahar Spell Flinger Shadow Blast (56698 / 59102) per run: casts started, casts that landed, and the tank's
lowest health within 3 s of each landing. Replaces ak245.py's count, which only looked at the first Flinger after 300 s.

usage: blast.py <realm dir>...
"""
import gzip
import sys
from pathlib import Path

BLAST = {"56698", "59102"}
for lane in map(Path, sys.argv[1:]):
    if not (lane / "events.tsv.gz").exists():
        continue
    tank, started, landed, watch, lows = None, 0, [], [], []
    for line in gzip.open(lane / "events.tsv.gz", "rt"):
        t, kind, src, dst, spell, entry, amount, text = line.rstrip("\n").split("\t", 7)
        t = int(t) / 1000
        if text.startswith("tank_state:"):
            tank = tank or src
            hp = int(text.split("hp=")[1].split()[0])
            for w in watch:
                if w[0] <= t <= w[0] + 3:
                    w[1] = min(w[1], hp)
        elif kind == "spell" and spell in BLAST and entry == "30278":
            started += 1
        elif kind == "damage" and spell in BLAST and int(amount):
            landed.append((round(t), int(amount), "tank" if dst == tank else dst))
            watch.append([t, 10 ** 9])
    lows = [w[1] for w in watch if w[1] < 10 ** 9]
    print(f"{lane.parent.name}/{lane.name}", f"casts={started}", f"landed={len(landed)}", f"hits={landed}", f"tank_low_after={lows}")
