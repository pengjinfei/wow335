"""The patrolling Stormforged Giant at route along 1443 (spawn 126984): seconds it spent on a non-tank, and the most
threat-table first place a non-tank took. Usage: giant.py <batch dir | realm dir>..."""
import gzip
import sys
from pathlib import Path

SPAWN = "spawn_id=126984"
dirs = [d for a in sys.argv[1:]
        for d in ([Path(a)] if (Path(a) / "events.tsv.gz").exists() else sorted(Path(a).glob("realm*")))]
runs = hit_runs = secs = 0
for d in dirs:
    tank, guid, members, on = None, None, set(), set()
    with gzip.open(d / "events.tsv.gz", "rt") as f:
        for line in f:
            c = line.rstrip("\n").split("\t")
            if len(c) < 8 or c[1] != "state":
                continue
            x = c[7]
            if x.startswith("tank_state:"):
                tank = c[2]
            elif x.startswith("pos:"):
                members.add(c[2])
            elif x.startswith("creature_engage:") and SPAWN in x:
                guid = c[2]
            elif guid and c[2] == guid and x.startswith("unit:") and "alive=true" in x and c[3] in members \
                    and c[3] != tank:
                on.add(int(c[0]) // 1000)
    runs += 1
    hit_runs += bool(on)
    secs += len(on)
    print(f"{d}\tgiant_on_nontank_s={len(on)}" + (f" from {min(on)}" if on else "") + ("" if guid else " (not engaged)"))
print(f"TOTAL runs={runs} runs_with={hit_runs} seconds={secs}")
