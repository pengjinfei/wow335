#!/usr/bin/env python3
"""Self-check for routecheck.check: python3 tools/runlab/test_routecheck.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import routecheck  # noqa: E402


def pack(key, along, spawns, spot=None, pull=None, side="0"):
    return dict(key=key, along=along, spawns=spawns, side=side, pull=pull, spot=spot, hold=None, name="")


# guid -> (entry, aggro, points, spread)
fp = {
    "1": ("e", 20.0, [(0.0, 0.0), (10.0, 0.0)], 0.0),  # patrols x 0..10
    "2": ("e", 20.0, [(10.0, 15.0)], 0.0),             # still, 15 yd from the patrol's east end
    "3": ("e", 20.0, [(100.0, 0.0)], 0.0),             # still, far away
}
packs = [
    pack("pack 1", 1, ["1"], spot=(40.0, 0.0, 0.0), pull=33.0),  # reach 30 > 29.5, trigger 36 -> chase + out of range
    pack("pack 2", 2, ["2"]),
    pack("pack 3", 3, ["3"], spot=(70.0, 0.0, 0.0), pull=33.0),  # still pack: walked up to, no chase
]
report = {p["key"]: flags for p, _, _, flags in routecheck.check(packs, fp)}
assert "PULL_OUT_OF_RANGE" in report["pack 1"] and "PULL_CHASE" in report["pack 1"], report
assert not any(f.startswith("ASSIST") for f in report["pack 1"]), report  # 15 yd > 10 yd assistance radius
fp["2"] = ("e", 20.0, [(10.0, 8.0)], 0.0)
report = {p["key"]: flags for p, _, _, flags in routecheck.check(packs, fp)}
assert any(f.startswith("ASSIST pack 2") for f in report["pack 1"]), report
assert report["pack 3"] == ["PULL_OUT_OF_RANGE"], report
print("ok")
