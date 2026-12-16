"""Krick. Count tank excursions and orb hits in the square structure during each run."""
import gzip
import math
import sys
from pathlib import Path


def barrage(run):
    tank = priest = last = None
    pos = {}
    inside = far = hits = trapped = heal_hits = samples = 0
    with gzip.open(run / "events.tsv.gz", "rt") as events:
        for line in events:
            ms, kind, src, dst, spell, entry, value, detail = line.rstrip("\n").split("\t", 7)
            if detail.startswith("tank_state:"):
                tank = src
            if detail.startswith("heal_strategies:"):
                priest = src
            if kind == "spell" and spell == "69015":
                last = int(ms)
            if not last or int(ms) - last > 4100:
                continue
            if detail.startswith("pos:"):
                x, y, _ = map(float, detail[4:].split(","))
                pos[src] = math.hypot(x - 809.49, y - 132.04)
                if src == tank:
                    samples += 1
                    far += math.hypot(x - 816.85, y - 102.33) > 23
                    inside += pos[src] < 5
            if kind == "damage" and spell == "70433":
                hits += 1
                heal_hits += dst == priest
                trapped += pos.get(dst, math.inf) < 5
    assert tank and priest and hits >= trapped, run
    return samples, far, inside, hits, trapped, heal_hits


if __name__ == "__main__":
    print("run  tank_frames  beyond23  within5  hits  hits_within5  priest_hits")
    for batch in sys.argv[1:]:
        for path in sorted(Path(batch).glob("realm*/events.tsv.gz")):
            print(path.parent, *barrage(path.parent))
