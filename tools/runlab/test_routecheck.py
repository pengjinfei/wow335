#!/usr/bin/env python3
"""Self-check for routecheck.check and routecheck.estimate: python3 tools/runlab/test_routecheck.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import routecheck  # noqa: E402


def pack(key, along, spawns, spot=None, pull=None, side="0"):
    return dict(key=key, along=along, spawns=spawns, side=side, pull=pull, spot=spot, hold=None, name="")


# guid -> (entry, aggro, points, spread, z)
fp = {
    "1": ("e", 20.0, [(0.0, 0.0), (10.0, 0.0)], 0.0, 0.0),  # patrols x 0..10
    "2": ("e", 20.0, [(10.0, 15.0)], 0.0, 0.0),             # still, 15 yd from the patrol's east end
    "3": ("e", 20.0, [(100.0, 0.0)], 0.0, 0.0),             # still, far away
}
packs = [
    pack("pack 1", 1, ["1"], spot=(40.0, 0.0, 0.0), pull=33.0),  # reach 30 > 29.5, trigger 36 -> chase + out of range
    pack("pack 2", 2, ["2"]),
    pack("pack 3", 3, ["3"], spot=(70.0, 0.0, 0.0), pull=33.0),  # still pack: walked up to, no chase
]
report = {p["key"]: flags for p, _, _, flags in routecheck.check(packs, fp)}
assert "PULL_OUT_OF_RANGE" in report["pack 1"] and "PULL_CHASE" in report["pack 1"], report
assert not any(f.startswith("ASSIST") for f in report["pack 1"]), report  # 15 yd > 10 yd assistance radius
assert "NO_HOLD" in report["pack 1"] and "NO_HOLD" not in report["pack 3"], report  # only a moving pack is waited for
fp["2"] = ("e", 20.0, [(10.0, 8.0)], 0.0, 0.0)
report = {p["key"]: flags for p, _, _, flags in routecheck.check(packs, fp)}
assert any(f.startswith("ASSIST pack 2") for f in report["pack 1"]), report
assert report["pack 3"] == ["PULL_OUT_OF_RANGE"], report

# CAMP: pack 1 is fought at its spot (40, 0); pack 2 stands 31.0 yd away, pack 3 60 yd
report = {p["key"]: flags for p, _, _, flags in routecheck.check(packs, fp, camp_margin=35.0)}
assert "CAMP pack 2 (31.0)" in report["pack 1"] and not any("CAMP pack 3" in f for f in report["pack 1"]), report
report = {p["key"]: flags for p, _, _, flags in routecheck.check(packs, fp)}  # default 30
assert not any(f.startswith("CAMP") for f in report["pack 1"]), report
packs[0]["hold"] = (12.0, 0.0, 0.0)  # a hold 8.0 yd from pack 2 does not hide the spot: both count
report = {p["key"]: flags for p, _, _, flags in routecheck.check(packs, fp)}
assert "CAMP pack 2 (8.2)" in report["pack 1"], report
assert "NO_HOLD" not in report["pack 1"], report
packs[0]["hold"] = None
fp["2"] = ("e", 20.0, [(10.0, 8.0)], 0.0, 10.0)  # floor above: no CAMP
report = {p["key"]: flags for p, _, _, flags in routecheck.check(packs, fp, camp_margin=35.0)}
assert not any(f.startswith("CAMP") for f in report["pack 1"]), report
# no hold or spot: fought where its members stand; pack 2 (0, 30) is 30 yd from pack 4's member
fp.update({"4": ("e", 20.0, [(0.0, 0.0)], 0.0, 0.0), "5": ("e", 20.0, [(0.0, 30.0)], 0.0, 0.0)})
report = {p["key"]: flags for p, _, _, flags in routecheck.check([pack("pack 4", 1, ["4"]), pack("pack 5", 2, ["5"])], fp, 35.0)}
assert report["pack 4"] == ["CAMP pack 5 (30.0)"], report


def mob(x, y, z=0.0, aggro=20.0, rank=1, leader=None, path=()):
    return dict(points=[(x, y), *path], spread=0.0, z=z, aggro=aggro, weight=3 if rank else 1, leader=leader, dist=0.0)


mobs = {
    "a": mob(0, 0, leader="a"), "b": mob(2, 0, leader="a"),  # pack A, a formation
    "c": mob(15, 0, leader="c"),                  # in aggro (20) of A's spawn: comes
    "d": mob(24, 0, rank=0, leader="d"),          # 9 yd from c: one hop of assistance
    "e": mob(33, 0, leader="e"),                  # 9 yd from d: a second hop, does not come
    "f": mob(0, 15, z=10.0, leader="f"),          # floor above: does not come
    "g": mob(-5, 0, leader="g"), "h": mob(-60, 0, leader="g"),  # g is in range; h is its formation: both come
    "p": mob(100, 0, leader="p", path=[(5, 5)]),  # a patrol passing A: listed apart, not counted
    "z": mob(15, 1, leader="z"),                  # pack Z, before A on the route: dead
}
packs = [pack("pack Z", 0, ["z"]), pack("pack A", 1, ["a", "b"])]
(_, counted, weight, patrols), = [r for r in routecheck.estimate(packs, mobs) if r[0]["key"] == "pack A"]
assert counted == {"a", "b", "c", "d", "g", "h"}, counted
assert weight == 3 * 5 + 1, weight
assert patrols == {"p"}, patrols
print("ok")
