"""Consecutive Icy Blast ticks on each party member in the archived group."""
import gzip
import sys
from pathlib import Path


def ice(run):
    members = set()
    hits = damage = 0
    last, streak, longest = {}, {}, {}
    with gzip.open(run / "events.tsv.gz", "rt") as events:
        for line in events:
            ms, kind, src, dst, spell, entry, value, detail = line.split("\t", 7)
            if detail.startswith("pos:") and src not in members:
                members.add(src)
            if kind != "damage" or spell != "69628" or dst not in members:
                continue
            hits += 1
            damage += int(value)
            streak[dst] = streak[dst] + 1 if int(ms) - last.get(dst, -2000) <= 1300 else 1
            last[dst] = int(ms)
            longest[dst] = max(streak[dst], longest.get(dst, 0))
    assert len(members) == 5, run
    return hits, damage, sorted(longest.items())


if __name__ == "__main__":
    for batch in sys.argv[1:]:
        for path in sorted(Path(batch).glob("realm*/events.tsv.gz")):
            print(path.parent, *ice(path.parent))
