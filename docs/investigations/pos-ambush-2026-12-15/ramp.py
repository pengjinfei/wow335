"""Pack 1473. Check ice hits before the pull and who took the Warriors."""
from collections import deque
import gzip
from pathlib import Path
import sys


def ramp(run):
    tank = start = None
    initial = {}
    hits = deque()
    damage = 0
    pos = {}
    for line in gzip.open(run / "events.tsv.gz", "rt"):
        ms, kind, src, dst, spell, entry, value, detail = line.split("\t", 7)
        if detail.startswith("tank_state:"):
            tank = src
        if not start:
            if detail.startswith("pos:"):
                pos[src] = float(detail[4:].split(",")[1])
            if kind == "damage" and spell == "70827" and dst in pos and dst != tank and -75 < pos[dst] < -50:
                hits.append(int(ms))
        if "spawn_id=201876 " in detail or "spawn_id=201939 " in detail:
            if detail.startswith("creature_engage:"):
                start = start or int(ms)
                initial.setdefault(src, dst)
            if kind == "damage" and dst != tank:
                damage += int(value)
    assert tank and start and len(initial) == 2, run
    return sum(start - t <= 15000 for t in hits), sum(g != tank for g in initial.values()), damage


if __name__ == '__main__':
    print("run  ice_15s  warriors_on_others  non_tank_damage")
    for batch in sys.argv[1:]:
        for path in sorted(Path(batch).glob("realm*/terminal.tsv")):
            if path.read_text().split("\t")[3] == 'kill':
                print(path.parent, *ramp(path.parent))
