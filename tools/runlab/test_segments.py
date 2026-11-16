#!/usr/bin/env python3
"""Self-check for segments.fights: python3 tools/runlab/test_segments.py"""
import gzip
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import segments  # noqa: E402

MEMBERS = ["1141", "1142", "1143", "1144", "1145"]


def state(t, src, text, entry="0"):
    return f"{t}\tstate\t{src}\t0\t0\t{entry}\t0\t{text}"


rows = [state(0, m, "resource:hp=1/1") for m in MEMBERS]
rows += [
    state(1000, "1141", "team_stage:fighting alive=5/5"),
    state(1200, "90", "creature_engage:victim=x origin:spawn_id=11", "27960"),
    state(1300, "91", "creature_engage:victim=x origin:spawn_id=22", "27960"),  # second pack: chain pull
    state(5000, "1141", "team_stage:out_of_combat alive=5/5"),
    state(9000, "92", "creature_engage:victim=x origin:spawn_id=0", "27983"),  # summoned, opens the next fight
    state(9500, "1141", "team_stage:fighting alive=5/5"),
] + [f"{9600 + i}\tdeath\t{m}\t0\t0\t0\t0\tx" for i, m in enumerate(MEMBERS)] + [
    state(12000, "1141", "team_stage:out_of_combat alive=0/5"),
]
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "events.tsv.gz"
    with gzip.open(path, "wt") as f:
        f.write("\n".join(rows) + "\n")
    out = segments.fights(path, {"11": "pack 1", "22": "pack 2"}, {"27983": "summoned 9"})

assert len(out) == 2, out
assert out[0][2] == {"pack 1", "pack 2"} and out[0][3] == [], out[0]
assert out[1][2] == {"summoned 9"} and sorted(out[1][3]) == MEMBERS, out[1]
print("ok")
