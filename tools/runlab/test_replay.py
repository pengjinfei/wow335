#!/usr/bin/env python3
"""Self-check for replay.build: python3 tools/runlab/test_replay.py"""
import gzip
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import replay  # noqa: E402

MEMBERS = ["1141", "1142", "1143", "1144", "1145"]


def state(t, src, text, dst="0", entry="0", amount="0"):
    return f"{t}\tstate\t{src}\t{dst}\t0\t{entry}\t{amount}\t{text}"


def res(t, m, alive=True):
    return state(t, m, f"resource:hp={100 if alive else 0}/100 power_type=0 power=5/10 in_combat=true "
                       f"alive={'true' if alive else 'false'} casting=0 left_ms=0 mt=1")


rows = [res(0, m) for m in MEMBERS] + [state(0, m, f"pos:{i}.0,0.0,10.0") for i, m in enumerate(MEMBERS)]
rows += [
    state(100, "1141", "tank_actions:0:|A:melee - OK|A:taunt", dst="90"),
    state(100, "1141", "tank_actions:1: - USELESS", dst="90"),  # second chunk of the same list
    state(200, "90", "creature_engage:victim=x victim_member=true pos=5.0,6.0,10.0 origin:spawn_id=11", dst="1141", entry="27960"),
    f"300\tdamage\t90\t1141\t48782\t27960\t500\t",
    # 1144 dies early and is never revived: it still counts towards the later wipe
    f"1000\tdeath\t1144\t90\t0\t0\t0\tdeath_snapshot:killer_pos=5.0,6.0,10.0",
    res(2000, "1144", alive=False),
    f"500000\tdeath\t1141\t90\t0\t0\t0\tx",
    f"530000\tdeath\t1142\t90\t0\t0\t0\tx",
    f"540000\tdeath\t1143\t90\t0\t0\t0\tx",
    f"545000\tdeath\t1145\t90\t0\t0\t0\tx",
    f"550000\tdeath\t1145\t90\t0\t0\t0\tx",  # revived and died again inside the same wipe: not a second wipe
]
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "events.tsv.gz"
    with gzip.open(path, "wt") as f:
        f.write("\n".join(rows) + "\n")
    d = replay.build(path)

assert [m["guid"] for m in d["members"]] == MEMBERS, d["members"]
assert d["wipes"] == [(500000, 545000)], d["wipes"]  # collapse = first death within 60 s of the last
actions = [e for e in d["events"] if e[1] == "action"]
assert len(actions) == 1 and actions[0][6] == "|A:melee - OK|A:taunt - USELESS", actions
assert d["enemies"][0][1:5] == ["creature_engage", "90", "1141", 27960], d["enemies"]
assert d["enemies"][1][1] == "killer", d["enemies"]
assert 48782 in d["spellIds"] and "27960" in d["entries"], (d["spellIds"], d["entries"])
print("ok")
