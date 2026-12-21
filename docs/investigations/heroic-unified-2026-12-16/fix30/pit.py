"""Check marks on neutral vipers, and Slad'ran's first fight. Usage: pit.py DATA [batch ...]"""
import gzip
import json
import sys
from collections import defaultdict
from pathlib import Path


def inspect(lane):
    marks = skulls = held = 0
    with gzip.open(lane / "Playerbots.txt.gz", "rb") as log:
        for line in log:
            if line.startswith(b"trash cc mark:") and b"on Fanged Pit Viper (" in line:
                marks += 1
            if line.startswith(b"cc skull:") and b"Entry: 29630 " in line.split(b"new=")[-1]:
                skulls += 1
            if b"holds consecration because Fanged Pit Viper " in line:
                held += 1
    with next((lane / "rosters").glob("*slot-1.tsv")).open() as roster:
        healer = next(row.split()[-1] for row in roster if row.startswith("guid\t"))
    start = None
    actions = defaultdict(str)
    wraps = healer_wraps = dead = 0
    casts, hit = [], set()
    with gzip.open(lane / "events.tsv.gz", "rt", errors="replace") as events:
        for line in events:
            t, kind, src, dst, spell, entry, amount, info = line.rstrip("\n").split("\t", 7)
            if start is None:
                if entry == "29304" and info.startswith("creature_engage:"):
                    start = int(t)
                continue
            if int(t)-start > 120000 or (entry == "29304" and ("alive=false" in info or "creature_evade:" in info)):
                break
            if info.startswith("tank_actions:"):
                actions[t] += info.split(":", 2)[-1]
            if kind == "spell" and spell == "55126":
                wraps += 1
                healer_wraps += int(src == healer)
            if kind == "spell" and spell == "48819":
                casts.append(round((int(t)-start)/1000, 1))
            if kind == "damage" and spell == "48819" and int(amount) > 0:
                hit.add(dst)
            if kind == "death" and src == healer:
                dead = 1
    if start is not None:
        blocked = sum("crowd control protection made action consecration" in x for x in actions.values())
        print(lane.parent.name, lane.name, marks, skulls, held, blocked, len(hit), wraps, healer_wraps, dead, casts)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    print("batch lane viperMarks viperSkulls viperBlocks bossBlockedSamples consecrationTargets wraps healerWraps healerDead casts")
    for batch in sys.argv[2:] or sorted(p.parent.name for p in root.glob("*/closure.json")):
        for terminal in sorted((root / batch).glob("realm*/terminal.json")):
            if json.loads(terminal.read_text())["scenario"].startswith("heroic-gd-"):
                inspect(terminal.parent)
