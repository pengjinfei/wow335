#!/usr/bin/env python3
"""Self-check for oracles.scan: python3 tools/runlab/test_oracles.py"""
import gzip
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import oracles  # noqa: E402


def state(t, src, text, dst="0"):
    return f"{t}\tstate\t{src}\t{dst}\t0\t0\t0\t{text}"


def damage(t, src, dst, spell=1, amount=100):
    return f"{t}\tdamage\t{src}\t{dst}\t{spell}\t0\t{amount}\t"


TANK, HEALER, DPS, MOB, ADD = "1", "2", "3", "10", "11"
rows = [state(0, TANK, "tank_state:engine=1"), state(0, HEALER, "heal_strategies:0:Strategies: default"),
        state(0, TANK, "route_progress:along=5 pos=1,2,3"), state(500, TANK, "team_stage:fighting alive=3/3")]
for t in range(1000, 11000, 1000):
    rows += [state(t, m, "resource:hp=100/100 power_type=0 power=1/1 in_combat=true alive=true") for m in (TANK, HEALER, DPS)]
rows += [damage(1000, DPS, MOB, amount=300),          # DPS opens 1.5 s before the tank
         damage(2000, ADD, DPS, spell=0),             # the add swings at the DPS: one non-tank creature-second
         damage(3000, ADD, TANK, spell=0)]
rows += [damage(t, TANK, MOB) for t in range(2500, 11000, 1000)]
rows += [state(11000, TANK, "team_stage:out_of_combat alive=3/3"),
         state(12000, TANK, "route_progress:along=5.5 pos=1,2,3"),  # under 1 yd: not progress
         state(500000, TANK, "route_progress:along=40 pos=9,9,9")]
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "events.tsv.gz"
    with gzip.open(path, "wt") as f:
        f.write("\n".join(sorted(rows, key=lambda r: int(r.split("\t", 1)[0]))) + "\n")
    out = oracles.scan(path, stall_s=300)

pulls = out["pulls"]
assert len(pulls) == 1 and pulls[0]["enemies"] == [MOB, ADD], pulls
p = pulls[0]
assert p["lead"] == -1500, p
assert abs(p["pre_share"] - 300 / (300 + 9 * 100)) < 1e-9, p
assert (p["threat_s"], p["nontank_s"]) == (2, 1), p
active, quiet = out["idle"][DPS]
assert (active, quiet) == (8, 4), out["idle"]  # tank hitting from 3 s to 10 s; DPS quiet from 7 s on
assert [(a, b) for a, b, _, _ in out["stalls"]] == [(11000, 500000)], out["stalls"]  # last mark: leaving combat
print("ok")
