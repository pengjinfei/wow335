#!/usr/bin/env python3
"""Self-check for wipe_trace.trace: python3 tools/runlab/test_wipe_trace.py

A tank (1) walks from 16 yd back onto a still healer (2) with an abomination (90) on it; the abomination's Cleave
kills the healer. The trace must call the hits SPLASH (on the tank), credit the closing to the tank, and show the
tank's executed action.
"""
import gzip
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import replay  # noqa: E402
import wipe_trace  # noqa: E402


def state(t, src, text, dst="0", entry="0"):
    return f"{t}\tstate\t{src}\t{dst}\t0\t{entry}\t0\t{text}"


def unit(t, x, victim):
    return state(t, "90", f"unit:pos={x:.2f},0.00,0.00 o=0.00 hp=90/100 alive=true combat=true hostile=true casting=0",
                 dst=victim, entry="37069")


rows = []
for s in range(0, 6):
    t = s * 1000 + 500
    tank_x = max(16 - 4 * s, 2)
    rows += [state(t, "1", f"pos:{tank_x}.0,0.0,0.0"), state(t, "2", "pos:0.0,0.0,0.0"),
             state(t, "1", "resource:hp=100/100 power_type=0 power=1/1 in_combat=true alive=true casting=0 left_ms=0"),
             state(t, "2", f"resource:hp={100 - 20 * s}/100 power_type=0 power=1/1 in_combat=true "
                           f"alive={'true' if s < 5 else 'false'} casting=0 left_ms=0"),
             unit(t, tank_x + 3, "1"),
             state(t, "1", "tank_state:engine=0 moving=true", dst="90")]
rows += [state(2500, "1", "tank_actions:0:|A:hor escape keep up - OK|A:melee - IMPOSSIBLE", dst="90"),
         "4600\tdamage\t90\t2\t40505\t37069\t4000\t", "5400\tdeath\t2\t90\t0\t0\t0\t"]

with tempfile.TemporaryDirectory() as d:
    f = Path(d) / "events.tsv.gz"
    with gzip.open(f, "wt") as out:
        out.write("\n".join(sorted(rows, key=lambda r: int(r.split("\t")[0]))) + "\n")
    data = replay.build(f)
    data["area"] = {40505}  # Cleave chains to a second target in Spell.dbc
    text = "\n".join(wipe_trace.trace(data, "2", 5400, 6000, 10, "1", {"37069": "abom"}, {40505: "Cleave"}, str))

assert "SPLASH(on 1)" in text and "TARGETED" not in text, text
assert "tank did: hor escape keep up" in text, text
assert "closed by the victim +0.0 yd, by the tank +14.0 yd" in text, text
print("ok")
lines = wipe_trace.evade_lines([("entry 38112 guid 6", 496749, 502743, "9 hits, hp 10% -> 77%"),
                                ("entry 38112 guid 6", 100000, 108000, "9 hits, hp 97% -> 100%")], 634600,
                               {"38112": "Falric"})
assert lines == ["   creature evaded every group hit: Falric (entry 38112 guid 6) 496.7-502.7 s, 9 hits, hp 10% -> 77%"], \
    lines  # the early one is outside the 180 s window
print("ok evade")
