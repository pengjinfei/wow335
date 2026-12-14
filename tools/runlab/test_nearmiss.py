#!/usr/bin/env python3
"""Self-check for nearmiss.scan: python3 tools/runlab/test_nearmiss.py"""
import collections
import gzip
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import nearmiss  # noqa: E402


def state(t, src, text):
    return f"{t}\tstate\t{src}\t0\t0\t0\t0\t{text}"


def damage(t, src, dst, spell, entry, amount):
    return f"{t}\tdamage\t{src}\t{dst}\t{spell}\t{entry}\t{amount}\tx"


rows = [
    state(0, "1", "tank_state:engine=0"),
    state(0, "1", "resource:hp=100/100"),
    state(0, "2", "resource:hp=100/100"),
    state(0, "1", "route_progress:along=500 pos=0,0,0"),
    damage(1000, "9", "1", "111", "700", 90),   # on the tank: not counted
    damage(1500, "9", "2", "222", "700", 20),
    damage(2000, "8", "2", "333", "800", 50),   # the bigger hit in the window
    state(2100, "2", "resource:hp=30/100"),     # dip -> charged to (500, 800, 333)
    state(3000, "2", "resource:hp=20/100"),     # still low: no second dip
    state(9000, "1", "route_progress:along=600 pos=0,0,0"),
    damage(9500, "8", "2", "333", "800", 20),
    f"9600\tdeath\t2\t8\t0\t0\t0\tx",          # death -> charged to (600, 800, 333)
    f"9700\tstate\t2\t29\t19134\t0\t1\taura:on left=5230 max=6000 harmful=true",
    f"9800\tstate\t1\t29\t19134\t0\t1\taura:on left=5230 max=6000 harmful=true",  # on the tank: not counted
    f"9900\tstate\t2\t1\t6788\t0\t1\taura:on left=15000 max=15000 harmful=true",  # from a member: not counted
]
with tempfile.TemporaryDirectory() as tmp:
    run = Path(tmp) / "realm1"
    run.mkdir()
    with gzip.open(run / "events.tsv.gz", "wt") as f:
        f.write("\n".join(rows) + "\n")
    table = collections.defaultdict(nearmiss.new_row)
    nearmiss.scan(str(run), 0.4, 3.0, table)
    assert (500, "700", "111") not in table, "tank damage must not count"
    assert table[(500, "700", "222")]["hits"] == 1 and table[(500, "700", "222")]["dips"] == 0
    assert table[(500, "800", "333")]["dips"] == 1 and table[(500, "800", "333")]["damage"] == 50
    assert table[(600, "800", "333")]["dips"] == 1
    assert nearmiss.auras == {(600, "19134"): 1}
print("ok")
