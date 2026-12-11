#!/usr/bin/env python3
"""Self-check for anomalies.scan: python3 tools/runlab/test_anomalies.py"""
import gzip
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import anomalies  # noqa: E402


def state(t, src, text, dst="0"):
    return f"{t}\tstate\t{src}\t{dst}\t0\t0\t0\t{text}"


def resource(t, src, hp, combat=True):
    return state(t, src, f"resource:hp={hp}/100 power_type=0 power=80/100 in_combat={str(combat).lower()} alive=true "
                         f"casting=0")


rows = [state(0, "1", "tank_state:engine=1"),
        state(0, "2", "heal_strategies:0:Strategies: avoid aoe, boost, default, disc"),
        state(2000, "2", "heal:receiver_hp=50", dst="1"),
        state(5000, "2", "heal_strategies:0:Strategies: buff, default, follow, nc, save mana")]
for t in range(1000, 31000, 1000):
    rows += [resource(t, "1", 40), resource(t, "2", 100)]
rows.append(state(15000, "2", "heal_strategies:0:Strategies: avoid aoe, boost, default, disc"))
rows += [f"{t}\tdamage\t9\t1\t0\t100\t1000\tx" for t in range(5500, 15000, 1000)]  # others under fire
rows.append(state(20000, "9", "combat_holder:reason=stalled entry=1 name=Searing Gaze spawn=0 hp=100% pos=0,0,0"))
rows.append(state(50000, "9", "combat_holder:reason=stalled entry=1 name=Searing Gaze spawn=0 hp=100% pos=0,0,0"))
# creature 50: member 1 hits it for 0 ten times over 5 s while it heals 10% -> 77%; creature 51 has only 3 such hits
rows += [state(t, "50", f"unit:pos=0,0,0 o=0 hp={hp}/100 alive=true combat=true hostile=true casting=0")
         for t, hp in ((20000, 10), (22000, 10), (26000, 43), (28000, 77))]
rows += [f"{t}\tdamage\t1\t50\t0\t0\t0\t" for t in range(20500, 25500, 500)]
rows += [f"25500\tdamage\t1\t50\t0\t0\t900\t", "26000\tdamage\t1\t51\t0\t0\t0\t",
         "27000\tdamage\t1\t51\t0\t0\t0\t", "28000\tdamage\t1\t51\t0\t0\t0\t", "29000\tdamage\t1\t51\t0\t0\t5\t"]
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "events.tsv.gz"
    with gzip.open(path, "wt") as f:
        f.write("\n".join(sorted(rows, key=lambda r: int(r.split("\t", 1)[0]))) + "\n")  # logs are time-ordered
    out = anomalies.scan(path)

nc = out["healer_nc_engine"]
assert len(nc) == 1 and nc[0][1] == 5000 and 15000 <= nc[0][2] <= 16000, nc  # ends at the next 1 s sample
unhealed = out["tank_unhealed"]
assert len(unhealed) == 1 and unhealed[0][1] == 12000, unhealed  # last heal at 2 s, 10 s quiet -> 12 s
holders = out["combat_holder"]
assert [(h[0], h[1], h[2]) for h in holders] == [("Searing Gaze", 20000, 50000)], holders  # rows 30 s apart: one
evade = out["creature_evade"]
assert [(e[1], e[2], e[3]) for e in evade] == [(20500, 25000, "10 hits, hp 10% -> 77%")], evade  # 51: too few hits
print("ok")
