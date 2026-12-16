#!/usr/bin/env python3
"""Self-check for replay.build and replay.load_nav: python3 tools/runlab/test_replay.py"""
import array
import base64
import gzip
import struct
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
    state(50, "1141", "tank_state:engine=0 entry=27960 orientation=0.0000", dst="90"),
    state(100, "1141", "tank_actions:0:|A:melee - OK|A:taunt", dst="90"),
    state(100, "1141", "tank_actions:1: - USELESS", dst="90"),  # second chunk of the same list
    state(200, "90", "creature_engage:victim=x victim_member=true pos=5.0,6.0,10.0 origin:spawn_id=11", dst="1141", entry="27960"),
    f"300\tdamage\t90\t1141\t48782\t27960\t500\t",
    state(1000, "90", "unit:pos=5.00,6.00,10.00 o=1.00 hp=80/100 alive=true combat=true hostile=true casting=0 t1=1141:500 t2=1142:200",
          dst="1141", entry="27960", amount="599"),
    state(2000, "90", "unit:pos=5.00,6.00,10.00 o=1.00 hp=0/100 alive=false combat=false hostile=true casting=0",
          entry="27960", amount="599"),
    f"1200\tstate\t1141\t0\t31789\t0\t8000\tcd:left=8000 item=0",
    f"1300\tstate\t1141\t0\t48819\t0\t599\taoe:id=77 pos=1.00,2.00,3.00 r=8.0 left=7000",
    f"1500\tstate\t1142\t90\t59263\t0\t3\taura:on left=4000 max=6000 harmful=true",
    f"2500\tstate\t1142\t0\t59263\t0\t0\taura:off",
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
assert [e[6] for e in d["events"] if e[1] == "tstate"] == ["engine=0 entry=27960 orientation=0.0000"]
assert d["wipes"] == [(500000, 545000)], d["wipes"]  # collapse = first death within 60 s of the last
actions = [e for e in d["events"] if e[1] == "action"]
assert len(actions) == 1 and actions[0][6] == "|A:melee - OK|A:taunt - USELESS", actions
assert d["enemies"][0][1:5] == ["creature_engage", "90", "1141", 27960], d["enemies"]
assert d["enemies"][1][1] == "killer", d["enemies"]
assert 48782 in d["spellIds"] and "27960" in d["entries"], (d["spellIds"], d["entries"])
u = d["units"]["90"]
assert u["entry"] == "27960" and [s[7] for s in u["s"]] == [True, False] and u["s"][0][11] == "1141", u
assert u["s"][0][12] == [1141, 500, 1142, 200] and u["s"][1][12] == [], u
assert d["auras"] == [[1500, "1142", 59263, 3, 4000, 6000, True, "90"], [2500, "1142", 59263, 0, 0, 0, False, "0"]], d["auras"]
assert [e for e in d["events"] if e[1] == "aura"][0][4:6] == [59263, 3]
assert d["cds"] == [[1200, "1141", 31789, 8000]] and d["aoe"]["77"] == {"spell": 48819, "caster": "1141", "s": [[1300, 1.0, 2.0, 3.0, 8.0, 7000]]}, d

# pulls: two units engaged 1 s apart are one pull; a third 10 s later while one of them still fights counts it as busy
def unit(entry, t0, t1, target):  # in combat from t0, dead at t1
    return {"entry": entry, "s": [[t, 0, 0, 0, 0, 1, 1, t < t1, True, True, 0, target, []] for t in range(t0, t1 + 1, 1000)]}
ps = replay.pulls({"a": unit("1", 1000, 30000, "1141"), "b": unit("1", 2000, 5000, "1142"), "c": unit("2", 12000, 20000, "1141"),
                   "x": unit("9", 0, 9000, "1141"), "idle": unit("3", 0, 40000, "0")}, set(MEMBERS), triggers={"9"})
assert [(p[0], p[1], p[2], p[6]) for p in ps] == [(1000, ["a", "b"], "1141", 0), (12000, ["c"], "1141", 1)], ps

# one navmesh tile, one triangle on the edge of the tile: Detour vertices are (y, z, x) in world terms
verts = [(10.0, 50.0, 100.0), (20.0, 50.0, 100.0), (10.0, 50.0, 110.0)]
dt_header = struct.pack("<5iI9i3f3f3ff", 0x444E4156, 7, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 0, 0, 1,
                        0.6, 0.5, 0.5, 0.0, 0.0, 90.0, 30.0, 60.0, 120.0, 1.0)
poly = struct.pack("<I6H6HHBB", 0, 0, 1, 2, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 3, 1)  # edge 0-1 has a neighbour
with tempfile.TemporaryDirectory() as tmp:
    tile = b"\0" * replay.MMTILE_HEADER + dt_header + struct.pack("<9f", *[c for v in verts for c in v]) + poly
    (Path(tmp) / "5990101.mmtile").write_bytes(tile)
    nav = replay.load_nav(tmp, 599, (0, 0, 200, 200), 0, 100)
    assert nav["polys"] == [3, 1000, 100, 500, 1000, 200, 500, 1100, 100, 500], nav
    assert replay.load_nav(tmp, 599, (0, 0, 200, 200), 60, 100)["polys"] == []  # other floor: dropped

# one model spawn turned 90 degrees and scaled 2x: vmap positions are (mid - x, mid - y, z), vertices pos + R * (v * scale)
mid = replay.VMAP_MID
spawn = struct.pack("<IHI3f3ff", 0, 0, 7, mid - 100, mid - 200, 50, 0, 90, 0, 2) + struct.pack("<I", 5) + b"t.wmo" + struct.pack("<I", 0)
group = (b"\0" * 24 + struct.pack("<II", 0, 0) + b"VERT" + struct.pack("<II", 40, 3) + struct.pack("<9f", 1, 0, 0, 0, 1, 0, 0, 0, 1)
         + b"TRIM" + struct.pack("<II", 16, 1) + struct.pack("<3I", 0, 1, 2) + b"MBIH" + b"\0" * 24 + struct.pack("<II", 0, 0)
         + b"LIQU" + struct.pack("<I", 0))
empty = b"\0" * 24 + struct.pack("<II", 0, 0) + b"VERT" + struct.pack("<II", 4, 0)  # no geometry: the group ends here
with tempfile.TemporaryDirectory() as tmp:
    (Path(tmp) / "599_30_30.vmtile").write_bytes(b"VMAP_4.8" + struct.pack("<I", 1) + spawn)
    (Path(tmp) / "t.wmo.vmo").write_bytes(b"VMAP_4.8WMOD" + struct.pack("<II", 8, 0) + b"GMOD" + struct.pack("<I", 2) + empty + group)
    vm = replay.load_scene(tmp, None, 599, (0, 0, 300, 300), 0, 100)
    pos = array.array("f", base64.b64decode(vm["pos"]))
    assert [round(v, 2) for v in pos] == [100, 198, 50, 102, 200, 50, 100, 200, 52], pos
    assert list(array.array("I", base64.b64decode(vm["idx"]))) == [0, 1, 2] and vm["draws"] == [[-1, 0, 3, 0]], vm
    assert replay.load_scene(tmp, None, 599, (0, 0, 300, 300), 60, 100)["tris"] == 0  # above the kept heights: dropped

# draws: opaque before blended and glow; a glow whose texture is missing is dropped, an opaque one is drawn grey
sc = replay._Scene((0, 0, 10, 10), 0, 10)
tri = [(1, 1, 1), (2, 1, 1), (1, 2, 1)]
sc.add(tri, [0, 1, 2], tex_of=lambda t: ("glow.blp", 3))
sc.add(tri, [0, 1, 2], tex_of=lambda t: ("wall.blp", 0))
sc.add(tri, [0, 1, 2], tex_of=lambda t: ("lost.blp", 0))
out = sc.export(lambda name: "data:x" if name == "wall.blp" else None)
assert out["draws"] == [[0, 0, 3, 0], [-1, 3, 3, 0]] and out["tex"] == ["data:x"], out
print("ok")
