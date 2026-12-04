"""Check the observation-only delta and replay the moving tank's geometry."""
import difflib
import hashlib
import json
import math
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
MODULE = ROOT / "azerothcore-wotlk/modules/mod-playerbots"
RUN = HERE.parent / "tribunal-gaze-safe-path-2026-11-11/brann-checkpoint"
NAMES = ["src/Ai/Base/Actions/GenericSpellActions.cpp", "src/Ai/Dungeon/HoS/HoSActions.cpp"]


def block(text, marker):
    start = text.index(marker)
    brace = text.index("{", start)
    depth = 0
    # Braces inside log strings balance; these particular bodies contain no unmatched literal brace.
    for end in range(brace, len(text)):
        depth += (text[end] == "{") - (text[end] == "}")
        if depth == 0:
            return text[start:end + 1]
    raise AssertionError(marker)


def compact(text):
    return re.sub(r"\s+", "", text)


before, after = {}, {}
patch = []
for name in NAMES:
    before[name] = (HERE / ("before-" + Path(name).name)).read_text()
    after[name] = (MODULE / name).read_text()
    patch.extend(difflib.unified_diff(before[name].splitlines(True), after[name].splitlines(True),
                                      fromfile="a/" + name, tofile="b/" + name))
(HERE / "observation.diff").write_text("".join(patch))

generic_before, generic_after = before[NAMES[0]], after[NAMES[0]]
traces = [
    'if (spell == "consecration")\n            TraceTribunalConsecration(botAI, target, "useful", reason, useful);',
    'if (spell == "consecration")\n            TraceTribunalConsecration(botAI, GetTarget(), "possible", "vehicle", false);',
    'if (spell == "consecration")\n        TraceTribunalConsecration(botAI, GetTarget(), "possible", possible ? "passed" : "cast_check", possible);',
    'if (spell == "consecration")\n            TraceTribunalConsecration(botAI, target, "useful", target ? "target_outside_melee" : "no_target", false);',
]
clean = compact(generic_after)
for trace in traces:
    assert compact(trace) in clean
    clean = clean.replace(compact(trace), "", 1)
clean = clean.replace("{returnfalse;}", "returnfalse;")
clean = clean.replace("boolconstpossible=botAI->CanCastSpell(spell,GetTarget());returnpossible;",
                      "returnbotAI->CanCastSpell(spell,GetTarget());")
for marker in ("bool CastSpellAction::isUseful()", "bool CastSpellAction::isPossible()",
               "bool CastMeleeSpellAction::isUseful()"):
    old = compact(block(generic_before, marker)).replace("{returnfalse;}", "returnfalse;")
    assert old == block(clean, compact(marker)), marker

handoff_before = block(before[NAMES[1]], "bool TribunalBringProtectorToTankAction::Execute")
handoff_after = block(after[NAMES[1]], "bool TribunalBringProtectorToTankAction::Execute")
trace_lambda = block(handoff_after, "auto const tracePosition =") + ";"
clean_handoff = handoff_after.replace(trace_lambda, "", 1)
for call in ('tracePosition("evaluate", current);', 'tracePosition("selected", end);'):
    assert call in clean_handoff
    clean_handoff = clean_handoff.replace(call, "", 1)
assert compact(handoff_before) == compact(clean_handoff)
trace_helper = block(generic_after, "void TraceTribunalConsecration(")
assert trace_helper.index('ShouldLog("playerbots.tribunaltaunt"') < trace_helper.index("GetValue<uint32>")
assert trace_helper.index("MAP_HALLS_OF_STONE") < trace_helper.index("GetCreatureListWithEntryInGrid")
for forbidden in ("CastSpell(", "CanCastSpell(", "CalcPowerCost(", "MoveSplinePath(", "InterruptSpell("):
    assert forbidden not in trace_helper and forbidden not in trace_lambda, forbidden


def log_arguments(text):
    # Split C++ call arguments while ignoring commas in strings and nested calls.
    for match in re.finditer(r"LOG_TRACE\(", text):
        args, start, depth, quoted, escaped = [], match.end(), 0, False, False
        for index in range(start, len(text)):
            char = text[index]
            if quoted:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == '"':
                    quoted = False
                continue
            if char == '"':
                quoted = True
            elif char in "({[":
                depth += 1
            elif char in ")}]":
                if char == ")" and depth == 0:
                    args.append(text[start:index])
                    break
                depth -= 1
            elif char == "," and depth == 0:
                args.append(text[start:index])
                start = index + 1
        yield args


logs = list(log_arguments(trace_helper)) + list(log_arguments(trace_lambda))
assert len(logs) == 4
for arguments in logs:
    assert len(re.findall(r"\{[^{}]*\}", arguments[1])) == len(arguments) - 2

trace_text = (RUN / "n1-realm1-TribunalTaunt.txt").read_text()
move, = [line for line in trace_text.splitlines() if "app_ms=516551 " in line
         and "bot=Jeisdeanfive " in line and "result=accepted_path " in line]


def point(text, key):
    return tuple(map(float, re.search(r"\b" + key + r"=([-\d.]+),([-\d.]+),([-\d.]+)", text).groups()))


old_tank = point(move, "pos")
new_tank = point(move, "destination")
handoff_text = (RUN / "n1-realm1-protector-handoff.txt").read_text()
assert "app_ms=516286 bot=Jeisdednfive protector=218 tank=1146" in handoff_text
assert "end=(958.49,383.36,205.99)" in handoff_text
cleaves = (RUN / "fatal-cleaves.tsv").read_text().splitlines()
selects = [line for line in cleaves if "tribunal-cleave-select " in line and "Type: Player Low: 1149" in line
           and "selected=[guid=GUID Full: 0x000000000000047d" in line]
assert len(selects) == 2
geometry = []
for line in selects:
    guard = line.split("guard=[", 1)[1].split("]", 1)[0]
    mage = line.split("primary=[", 1)[1].split("]", 1)[0]
    gp, mp = point(guard, "pos"), point(mage, "pos")
    facing = float(re.search(r"\bo=([-\d.]+)", guard)[1])
    bearing = math.atan2(mp[1] - gp[1], mp[0] - gp[0])
    angle = abs(math.remainder(bearing - facing, 2 * math.pi))
    assert angle < math.pi / 2 and math.dist(gp[:2], mp[:2]) < 3
    assert math.dist(old_tank[:2], mp[:2]) < 4.01 and math.dist(new_tank[:2], mp[:2]) < 3.25
    geometry.append(dict(app_ms=int(re.search(r"app_ms=(\d+)", line)[1]), guard=gp, mage=mp,
                         facing_radians=facing, mage_angle_from_front_deg=math.degrees(angle),
                         guard_mage_center_distance=math.dist(gp, mp),
                         guard_tank_center_distance=math.dist(gp, new_tank)))
assert math.dist(old_tank, new_tank) > 7
report = dict(
    run="realm1/run2503", selection_rel_ms=504187, tank_move_rel_ms=504452,
    tank_old=old_tank, tank_new=new_tank, tank_move_yd=math.dist(old_tank, new_tank),
    selected_point_to_old_tank_yd=math.dist(old_tank, geometry[0]["mage"]),
    selected_point_to_new_tank_yd=math.dist(new_tank, geometry[0]["mage"]), fatal_geometry=geometry,
    checks="Original decision bodies are identical after removing diagnostic calls/lambda.",
    limitations=["Static checks are not compilation or runtime evidence.",
                 "Initial guard facing was not recorded; do not infer the original choice was already unsafe.",
                 "Grid samples and center_within8 are geometric observations, not actual spell hit selection."],
    sha256={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in
            [RUN / "n1-realm1-TribunalTaunt.txt", RUN / "fatal-cleaves.tsv",
             RUN / "n1-realm1-protector-handoff.txt"] + [MODULE / n for n in NAMES]})
(HERE / "checks.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(f"PASS: decision bodies preserved; moving tank {report['tank_move_yd']:.3f}yd; both fatal fronts confirmed")
