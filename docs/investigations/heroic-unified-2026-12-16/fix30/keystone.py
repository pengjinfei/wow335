"""Gundrak bridge pulls. Usage: python3 keystone.py DATA [batch ...]"""
import gzip
import json
import sys
from pathlib import Path


def inspect(lane):
    with next((lane / "rosters").glob("*slot-0.tsv")).open() as roster:
        tank = next(row.split()[-1] for row in roster if row.startswith("guid\t"))
    pos, bank, below, returned, deaths = {}, set(), set(), set(), set()
    start = first = charge = None
    with gzip.open(lane / "events.tsv.gz", "rt", errors="replace") as events:
        for row in events:
            t, kind, src, dst, spell, _, _, detail = row.split("\t", 7)
            t = int(t)
            if start is not None and t - start > 90000:
                break
            if detail.startswith("pos:"):
                pos[src] = tuple(map(float, detail[4:].split(",")[:3]))
                if start is not None:
                    x, y, z = pos[src]
                    if x >= 1800 and z >= 117:
                        bank.add(src)
                    if 1750 <= x <= 1810 and 730 <= y <= 765 and z < 114:
                        (returned if src in bank else below).add(src)
            if start is None and detail.startswith("creature_engage:") and "spawn_id=127207 " in detail:
                if tank not in pos:
                    return
                start, first = t, dst
                positioned = dst in pos
                low = sum(p[2] < 114 for p in pos.values())
                rhino = float(detail.split(" pos=")[1].split(",")[0])
                tx, _, tz = pos[tank]
            if start is None:
                continue
            if t - start < 3000 and kind == "damage" and spell == "58991":
                charge = dst
            if t - start <= 30000 and kind == "death" and src in pos:
                deaths.add(src)
    if first is not None:
        print(lane.parent.name, lane.name, round(rhino), round(tx, 1), round(tz, 1),
              int(tank == first), int(charge == first), int(first in below), len(below), len(returned),
              len(deaths), len(bank), low, int(positioned))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    print("batch lane rhinoX tankX tankZ tankFirst firstCharged firstBelow belowBefore belowAfter dead30 across90 lowAtPull firstHasPosition")
    for batch in sys.argv[2:] or sorted(p.parent.name for p in root.glob("*/closure.json")):
        for terminal in sorted((root / batch).glob("realm*/terminal.json")):
            if json.loads(terminal.read_text())["scenario"].startswith("heroic-gd-"):
                inspect(terminal.parent)
