"""Compare the tunnel entrance, skeleton, second pair of Warriors and Glacial Revenant."""
import gzip
import sys
from pathlib import Path


def tunnel(run):
    tank = skeleton = first = last = None
    resets = misses = damage = 0
    warriors = {}
    revenant = retreat = None
    exposed = 0
    pos = {}
    opening = None
    opening_damage = 0
    with gzip.open(run / "events.tsv.gz", "rt") as events:
        for line in events:
            ms, kind, src, dst, spell, entry, value, detail = line.split("\t", 7)
            if detail.startswith("tank_state:"):
                tank = src
            if detail.startswith("pos:"):
                pos[src] = float(detail[4:].split(",")[0])
                if src == tank and revenant and int(ms) - revenant < 5000:
                    retreat = min(retreat, pos[src])
            if "spawn_id=201982 " in detail or "spawn_id=202174 " in detail:
                if opening is None and detail.startswith("creature_engage:"):
                    # Last pre-combat X of the furthest follower, compared to hold X=962.2.
                    opening = max(x for guid, x in pos.items() if guid != tank)
                if kind == "damage" and dst != tank:
                    opening_damage += int(value)
            if "spawn_id=201998 " in detail:
                if not revenant and detail.startswith("creature_engage:"):
                    revenant = int(ms)
                    retreat = pos[tank]
                if kind == "damage" and dst != tank and spell == "0":
                    exposed += int(value)
            if "spawn_id=201889 " in detail:
                if detail.startswith("creature_engage:"):
                    skeleton = src
                    first = first or int(ms)
                resets += detail.startswith("creature_evade:reason=3 ")
            if dst == skeleton:
                misses += kind == "spell" and "miss=6 " in detail
                if kind == "damage":
                    last = int(ms)
            if "spawn_id=202015 " in detail or "spawn_id=202257 " in detail:
                if detail.startswith("creature_engage:"):
                    warriors.setdefault(src, dst)
                if kind == "damage" and dst != tank:
                    damage += int(value)
    assert tank and first and last and len(warriors) == 2 and revenant and opening is not None, run
    return ((last - first) // 1000, resets, misses, sum(d != tank for d in warriors.values()),
            damage, round(retreat, 1), exposed, opening, opening_damage)


if __name__ == "__main__":
    print("run  1352_seconds  resets  evaded_spells  1376_non_tank_targets  non_tank_damage  "
          "1397_min_x  non_tank_melee  1330_max_follower_x  1330_non_tank_damage")
    for batch in sys.argv[1:]:
        for path in sorted(Path(batch).glob("realm*/events.tsv.gz")):
            terminal = path.with_name("terminal.tsv")
            if terminal.exists() and terminal.read_text().split("\t")[3] != "kill":
                print(f"Excluded non-kill {path.parent}", file=sys.stderr)
                continue
            print(path.parent, *tunnel(path.parent))
