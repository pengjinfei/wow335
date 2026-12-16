"""Measure the opening of Ick and the nearby Plagueborn Horror, even if engaged separately."""
import gzip
import sys
from pathlib import Path


def opening(run):
    tank = horror = start = boss = None
    hits = melee = 0
    with gzip.open(run / "events.tsv.gz", "rt") as log:
        for line in log:
            ms, kind, src, dst, spell, entry, value, detail = line.split("\t", 7)
            if detail.startswith("tank_state:"):
                tank = src
            if detail.startswith("creature_engage:"):
                if "spawn_id=202156 " in detail and not horror:
                    start, horror = int(ms), src
                if "spawn_id=202042 " in detail and not boss:
                    boss = int(ms)
            if kind != "damage" or start is None:
                continue
            if src == tank and dst == horror and int(ms) < start + 5000:
                hits += int(value) > 0
            if src == horror and dst != tank and spell == "0" and int(ms) < start + 50000:
                melee += int(value)
    assert tank and start and boss, run
    return boss - start, hits, melee


if __name__ == "__main__":
    print("run  boss_minus_horror_ms  tank_hits_5s  non_tank_melee_50s")
    for batch in sys.argv[1:]:
        for path in sorted(Path(batch).glob("realm*/events.tsv.gz")):
            print(path.parent, *opening(path.parent))
