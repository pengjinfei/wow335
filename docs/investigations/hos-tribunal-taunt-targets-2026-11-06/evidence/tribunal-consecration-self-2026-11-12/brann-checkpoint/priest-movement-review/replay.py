"""Offline replay of run2505 priest movement; reads archives/DBC, never starts a server."""
import collections
import gzip
import hashlib
import json
import math
from pathlib import Path
import re
import runpy
import struct

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
helpers = runpy.run_path(str(RUN.parent.parent / "tribunal-gaze-movement-2026-11-11/analyze.py"))
fields = helpers["fields"]
inputs = {}


def read(path):
    data = path.read_bytes()
    inputs[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data


def dbc(name, ids, fmt=None):
    data = read(ROOT / "data/world/dbc" / name)
    magic, count, columns, size, _ = struct.unpack_from("<4s4I", data)
    assert magic == b"WDBC"
    return {r[0]: r for r in struct.iter_unpack(fmt or f"<{columns}I", data[20:20+count*size]) if r[0] in ids}


spell = dbc("Spell.dbc", {59865})[59865]
assert spell[71:74] == (2, 6, 0) and spell[95:98] == (0, 12, 0)
duration = dbc("SpellDuration.dbc", {spell[40]}, "<I3i")[spell[40]][1]
radius = dbc("SpellRadius.dbc", {spell[92]}, "<I3f")[spell[92]][1]
assert duration == 2000 and radius == 10
assert spell[86:89] == (22, 22, 0) and spell[89:92] == (15, 15, 0)

rows = [l.split("\t") for l in gzip.decompress(read(RUN / "n1-realm1-events.tsv.gz")).decode().splitlines()]
assert all(len(r) == 8 for r in rows)
smashes = [r for r in rows if r[1] == "damage" and r[3] == "1147" and r[4] == "59865"]
actions = json.loads(gzip.decompress(read(RUN / "gaze-actions.json.gz")))
priest = [a for a in actions if a["begin"]["guid_low"] == 1147]
offset = 11961
blocked = []
for a in priest:
    if a["end"]["reason"] != "movement_blocked":
        continue
    ms = int(a["end"]["app_ms"]) - offset
    hit = max((s for s in smashes if int(s[0]) <= ms), key=lambda r: int(r[0]))
    delta = ms - int(hit[0])
    assert 0 <= delta < duration
    blocked.append(dict(rel_ms=ms, impact_ms=int(hit[0]), impact_damage=int(hit[6]),
                        base_stun_delay_ms=delta, nominal_stun_end_ms=int(hit[0])+duration,
                        outcome=a["end"]))
assert len(blocked) == 6 and collections.Counter(r["impact_ms"] for r in blocked) == {538871: 3, 550900: 3}
no_paths = [a for a in priest if a["end"]["reason"] == "no_safe_path"]
assert len(no_paths) == 4 and all(not a["routes"] for a in no_paths)
assert not any(a["end"]["reason"] == "casting" for a in priest)
started = [a for a in priest if "selected" in a]
assert len(started) == 2 and all(a["arrival"] is not None for a in started)
assert started[-1]["rel_ms"] == 542338 and started[-1]["arrival"]["ms"] == 544235

trace = read(RUN / "n1-realm1-TribunalTaunt.txt").decode().splitlines()
point = lambda text: tuple(map(float, text.split(",")))
current_candidate = None
flee, matched_collision = [], []
for number, line in enumerate(trace, 1):
    if "Low: 1147" not in line or not (m := re.search(r"app_ms=(\d+)", line)):
        continue
    if not 555000 <= int(m[1]) <= 564705:
        continue
    if "tribunal-move-away " in line and "action='flee'" in line:
        current_candidate = dict(line=number, **fields(line))
    elif "tribunal-move " in line and "action='flee'" in line and "result=begin" not in line:
        r = dict(line=number, **fields(line))
        if r["result"] == "path_recovery_failed":
            assert current_candidate and current_candidate["collision_valid"] == "false"
            matched_collision.append(dict(result=r, candidate=current_candidate))
        if r["result"] == "accepted_direct":
            c = current_candidate
            assert c and c["collision_valid"] == "true" and "Low: 233" in c["target"]
            assert abs(int(c["app_ms"]) - int(r["app_ms"])) <= 3
            assert math.dist(point(c["corrected"]), point(r["destination"])) < 0.02
            step = math.dist(point(r["pos"]), point(r["destination"]))
            raw_step = math.dist(point(r["pos"]), point(c["raw"]))
            distance = math.dist(point(r["destination"]), point(c["target_pos"]))
            assert step < 1 and abs(raw_step - 5) < 0.01 and distance < radius
            flee.append(dict(result=r, candidate=c, actual_step_yd=step, raw_step_yd=raw_step,
                             caster_distance_after_step_yd=distance))
assert len(flee) == 10 and len(matched_collision) == 48
last = point(flee[-1]["result"]["destination"])
old_gaze = next(point(re.search(r"trigger_pos=([-\d.,]+)", r[7])[1]) for r in rows
                if r[2] == "234" and "gaze_spawn:" in r[7])
new_spawn = next(r for r in rows if r[2] == "243" and "gaze_spawn:" in r[7])
new_gaze = point(re.search(r"trigger_pos=([-\d.,]+)", new_spawn[7])[1])
assert int(new_spawn[0]) - 550900 == 82
assert math.dist(last[:2], old_gaze[:2]) > 12 and math.dist(last[:2], new_gaze[:2]) < 3

sources = [
    ROOT / "azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/HoS/HoSActions.cpp",
    ROOT / "azerothcore-wotlk/modules/mod-playerbots/src/Ai/Base/Actions/MovementActions.cpp",
    ROOT / "azerothcore-wotlk/modules/mod-playerbots/src/Bot/PlayerbotAI.cpp",
    ROOT / "azerothcore-wotlk/src/server/game/Spells/Auras/SpellAuraEffects.cpp",
    ROOT / "azerothcore-wotlk/src/server/game/Spells/Auras/SpellAuraDefines.h",
    ROOT / "azerothcore-wotlk/src/server/game/Entities/Unit/UnitDefines.h",
]
for path in sources:
    read(path)
frozen = json.loads((RUN / "n1-inputs.json").read_text())["sha256"]
source_changes = [p for p, sha in frozen.items() if "/modules/" in p and "/src/" in p
                  and hashlib.sha256((ROOT / p).read_bytes()).hexdigest() != sha]
assert not source_changes
report = dict(run="realm1/run2505", clock_offset_ms=offset, clock_tolerance_ms=3,
              ground_smash=dict(spell=59865, aura_type=12, base_stun_ms=duration, base_radius_yd=radius),
              blocked=blocked, live_unit_flags_or_aura_observed=False,
              no_safe_path=[dict(rel_ms=int(a["end"]["app_ms"])-offset, end=a["end"],
                                 post_geometry_route_logs=len(a["routes"])) for a in no_paths],
              casting_refusals=0, priest_started_and_arrived=len(started),
              last_safe_escape=dict(start_ms=542338, arrival_ms=544235, end=started[-1]["end"]["spline_end"]),
              flee_steps=flee, failed_recoveries=matched_collision,
              final_distance_to_old_gaze=math.dist(last[:2], old_gaze[:2]),
              final_distance_to_new_gaze=math.dist(last[:2], new_gaze[:2]),
              new_gaze_ms=int(new_spawn[0]), after_smash_ms=82, source_changes=source_changes,
              limits=["Spell data plus timing supports stun attribution; live aura/UnitState was not sampled.",
                      "No route log means rejection preceded collision/duplicate-point checks; exact early gate is unknown.",
                      "Short collision-corrected moves are observed; a safe alternate navigable route is not yet proven."],
              sha256=inputs)
(HERE / "analysis.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
numbers = sorted({int(r["line"]) for pair in flee + matched_collision for r in (pair["result"], pair["candidate"])})
(HERE / "flee-key-frames.txt").write_text("\n".join(f"{n}\t{trace[n-1]}" for n in numbers) + "\n")
print("PASS: 6 blocked samples inside two base stun windows; 48 collision/nav failures; 10 clipped short moves")
print("PASS: both priest gaze starts arrived; four no-safe-path episodes have no post-geometry logs; source unchanged")
