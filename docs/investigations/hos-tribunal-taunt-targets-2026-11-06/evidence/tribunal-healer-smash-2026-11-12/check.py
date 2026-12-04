"""Check implementation scope/registration and emit actual-method tests without compiling them."""

import difflib
import hashlib
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
MODULE = CORE / "modules/mod-playerbots"


def block(text, marker):
    start = text.index(marker)
    brace = text.index("{", start)
    depth = 0
    for index in range(brace, len(text)):
        depth += (text[index] == "{") - (text[index] == "}")
        if depth == 0:
            return text[start:index + 1]
    raise AssertionError(marker)


def main():
    state = json.loads((HERE / "before-state.json").read_text())
    changes = {}
    for label, root, names, before in [
        ("playerbots", MODULE, state["scope_files"], HERE / "before"),
        ("core", CORE, state["core_scope_files"], HERE / "before-core"),
    ]:
        patch = []
        for name in names:
            old_path = before / name
            old = old_path.read_text() if old_path.exists() else ""
            new = (root / name).read_text()
            assert old != new, name
            patch.extend(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                              fromfile="a/" + name, tofile="b/" + name))
        (HERE / f"{label}-candidate.diff").write_text("".join(patch))
        changes[label] = names

    # Each product change must be accounted for; frozen unrelated sources/roster/routes must remain intact.
    reference = HERE.parent / "tribunal-consecration-self-2026-11-12/brann-checkpoint/n1-inputs.json"
    mismatches = []
    expected = {str(MODULE.relative_to(ROOT) / n) for n in state["scope_files"]}
    expected.update(str(CORE.relative_to(ROOT) / n) for n in state["core_scope_files"])
    preserved = 0
    for name, sha in json.loads(reference.read_text())["sha256"].items():
        actual = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        if actual != sha:
            assert name in expected, name
            mismatches.append(name)
        else:
            preserved += 1
    for name in set(state["before_files"]) - set(state["scope_files"]):
        assert hashlib.sha256((MODULE / name).read_bytes()).hexdigest() == state["before_files"][name], name

    hos = MODULE / "src/Ai/Dungeon/HoS"
    source, header = [(hos / n).read_text() for n in ("HoSActions.cpp", "HoSActions.h")]
    trigger = (hos / "HoSTriggers.cpp").read_text()
    context = (hos / "HoSActionContext.h").read_text()
    value = (hos / "HoSValueContext.h").read_text()
    for name in ("flee", "reach party member to heal"):
        assert f'creators["{name}"]' in context
    assert "public FleeAction" in header and "public ReachPartyMemberToHealAction" in header
    assert 'CalculatedValue<bool>(botAI, "tribunal healer smash exposure", 250)' in value
    assert "new WotlkDungeonHoSValueContext()" in (MODULE / "src/Bot/Engine/BuildSharedValueContexts.cpp").read_text()
    assert 'creators["tribunal healer avoid smash"]' in (hos / "HoSTriggerContext.h").read_text()
    assert 'NextAction("flee", ACTION_MOVE + 9)' in (hos / "HoSStrategy.cpp").read_text()
    active = block(trigger, "bool TribunalHealerAvoidSmashTrigger::IsActive()")
    assert 'AI_VALUE(bool, "tribunal healer smash exposure")' in active
    assert not any(word in active for word in ("GetCreatureList", "PathGenerator", "for ("))
    for cls, parent in (("TribunalHealerFleeAction", "FleeAction"),
                        ("TribunalHealerReachToHealAction", "ReachPartyMemberToHealAction")):
        method = block(source, f"bool {cls}::Execute")
        assert f"return {parent}::Execute(event);" in method
        for guard in ("IsWaitingForLastMove", "IsMovementPreventedByCasting", "UNIT_STATE_NOT_MOVE",
                      "UNIT_FLAG_DISABLE_MOVE", "GetVehicle", "GetDirectTransport", "RecordLastMovement"):
            assert guard in method, (cls, guard)
        assert not any(word in method for word in ("InterruptSpell", "MOVEMENT_FORCED"))
    launch = block(source, "char const* StartTribunalHealerPath")
    assert "MovementIntent::POSITIONING" in launch and "->MovePoint(" in launch
    assert "std::nullopt, &points" in launch and "->MoveSplinePath(&points)" in launch
    assert "spline_endpoint_rejected" in launch and "StopMoving()" in launch
    assert "points.insert" in launch
    core_header = (CORE / "src/server/game/Movement/MotionMaster.h").read_text()
    core_method = block((CORE / "src/server/game/Movement/MotionMaster.cpp").read_text(),
                        "void MotionMaster::MovePoint(uint32 id, float")
    assert "Movement::PointsArray const* path = nullptr" in core_header
    assert re.sub(r"\s+", " ", core_method).count("orientation, path, generatePath") == 2
    declaration_start = core_header.index("void MovePoint(uint32 id, float")
    declaration = core_header[declaration_start:core_header.index(";", declaration_start) + 1]
    point_test = (HERE / "point-template.cpp").read_text().replace(
        "// INJECT_POINT_DECLARATION", declaration).replace("// INJECT_POINT_METHOD", core_method)
    (HERE / "point-test.cpp").write_text(point_test)

    replay = HERE.parent / ("tribunal-consecration-self-2026-11-12/brann-checkpoint/"
                           "priest-movement-review/analysis.json")
    steps = json.loads(replay.read_text())["flee_steps"]
    assert len(steps) == 10
    historical = []
    historical_cpp = []
    for step in steps:
        row = step["candidate"]
        start = [float(n) for n in step["result"]["pos"].split(",")]
        end = [float(n) for n in row["corrected"].split(",")]
        origin = [float(n) for n in row["target_pos"].split(",")]
        distance = math.dist(end[:2], origin[:2])
        assert distance < 14
        historical.append({"app_ms": row["app_ms"], "endpoint_distance": distance, "endpoint_rejected": True})

        def vector(point):
            return "{" + ",".join(f"{n:.6f}f" for n in point) + "}"

        historical_cpp.append(f"    source.pos = {vector(origin)};\n"
                              f"    assert(!finite(TribunalSmashEscapePathLength("
                              f"{{{vector(start)},{vector(end)}}}, sources, {start[2]:.6f}f)));\n")
    historical_cpp.append("    source.pos = {0,0,0};\n")

    declarations = block((hos / "HoSTriggers.h").read_text(), "namespace HoSTribunal")
    methods = [block(trigger, "bool HoSTribunal::" + name) for name in
               ("IsHealerActive", "IsSmashSource", "CalculateHealerSmashExposure")]
    markers = ["float TribunalGazeEscapePathLength", "bool IsFiniteTribunalPoint",
               "float TribunalSmashEscapePathLength", "void CollectTribunalHealerHazards",
               "bool IsTribunalHealAnchor", "char const* TribunalHealingPointRejection",
               "float MinimumTribunalPathClearance", "char const* TribunalHealerPathRejection",
               "uint32 TribunalHealerGazeTier",
               "template <typename DestinationCheck>"]
    constants = re.findall(r"constexpr float TRIBUNAL_\w+ = [^;]+;", source)
    runtime = (MODULE / "src/Bot/PlayerbotAI.cpp").read_text()
    production = "\n".join([declarations, *constants, *methods,
                              *(block(source, marker) for marker in markers),
                              block(runtime, "struct MovementYieldVerdict") + ";",
                              block(runtime, "MovementYieldVerdict JudgeMovementForCast")])
    template = (HERE / "boundary-template.cpp").read_text()
    generated = template.replace("// INJECT_PRODUCTION", production).replace(
        "// INJECT_HISTORICAL_ENDPOINTS", "".join(historical_cpp))
    assert "// INJECT_" not in generated
    (HERE / "boundary-test.cpp").write_text(generated)
    test_records = json.loads((HERE / "cpp-tests.json").read_text()) if (HERE / "cpp-tests.json").exists() else []
    passed = {}
    for name in ("boundary-test", "point-test"):
        digest = hashlib.sha256((HERE / (name + ".cpp")).read_bytes()).hexdigest()
        passed[name] = any(r.get("test") == name and r.get("compile_returncode") == 0
                           and r.get("run_returncode") == 0 and r.get("test_source_sha256") == digest
                           for r in test_records)
    tests_passed = all(passed.values())
    result = {"changed_files": changes, "preserved_frozen_inputs": preserved,
              "changed_frozen_inputs": mismatches, "registration_and_guard_checks": "passed",
              "historical_endpoint_calculations": historical,
              "cpp_harness": {"generated": True, "compiled": tests_passed, "executed": tests_passed,
                              "matching_passed_tests": passed,
                              "sha256": hashlib.sha256(generated.encode()).hexdigest()},
              "limits": ["Static checks and historical endpoint arithmetic do not execute product C++.",
                         "Harness uses engine/navigation doubles, not live-core integration.",
                         "Path availability, real control state, dispatch and pmon still need an authorized run."]}
    (HERE / "static-checks.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(f"PASS: 9 module + 2 core files, {preserved} frozen inputs preserved, 10 old endpoints below 14yd")
    print("PASS: both actual-method C++ harnesses, source hashes match" if tests_passed
          else "PREPARED: actual-method C++ policies; not compiled or executed")


if __name__ == "__main__":
    main()
