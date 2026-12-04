"""Offline regression checks against the recorded run2500 cleaves."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
MODULE = ROOT / "azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/HoS"
TRACE = HERE.parent / "tribunal-cleave-observe-2026-11-11/brann-checkpoint/cleave-analysis.json"


def safe(point, guards):
    for guard in guards:
        dx = point[0] - guard["pos"][0]
        dy = point[1] - guard["pos"][1]
        angle = (math.atan2(dy, dx) - guard["heading"] + math.pi) % (2 * math.pi) - math.pi
        if math.hypot(dx, dy) <= 20 and abs(angle) <= math.pi / 2:
            return False
    return True


trace = json.loads(TRACE.read_text())
historical = []
for cast in trace["casts"]:
    if cast["guard_guid"] not in (186, 187, 199, 207):
        continue
    selected = next(row for row in cast["records"] if row["kind"] == "select" and
                    row["selected"]["guid"] in (1149, 1150))
    point = selected["selected"]["end"]
    guard = selected["guard"]
    assert not safe(point, [guard]), cast["guard_guid"]
    tank = next(row["member"] for row in cast["records"]
                if row["kind"] == "member" and row["member"]["guid"] == 1146)
    bot = selected["selected"]
    angle = math.atan2(bot["pos"][1] - tank["pos"][1], bot["pos"][0] - tank["pos"][0])
    ring = [(tank["pos"][0] + 4 * math.cos(angle + i * math.pi / 4),
             tank["pos"][1] + 4 * math.sin(angle + i * math.pi / 4)) for i in range(8)]
    historical.append({"guard": cast["guard_guid"], "old_endpoint_rejected": True,
                       "points_behind_this_guard": sum(safe(point, [guard]) for point in ring)})
assert len(historical) == 4
assert all(row["points_behind_this_guard"] for row in historical)

guard = {"pos": [0, 0, 0], "heading": 0}
opposite = {"pos": [0, 0, 0], "heading": math.pi}
assert not safe((4, 0), [guard])
assert safe((-4, 0), [guard])
assert not any(safe((4 * math.cos(i * math.pi / 4), 4 * math.sin(i * math.pi / 4)),
                    [guard, opposite]) for i in range(8))

source = (MODULE / "HoSActions.cpp").read_text()
action = source[source.index("bool TribunalBringProtectorToTankAction::isUseful()"):]
assert "_pendingProtectors.empty()" in action and 'AI_VALUE(uint8, "my attacker count")' in action
assert "std::erase_if(_pendingProtectors" in action and "state=released reason=dead_or_missing" in action
assert "return protector && protector->GetVictim() == tank;" in action
assert "allOnTank && !bot->isMoving()" in action
assert "state=confirmed" in action and "state=no_safe_path" in action
assert "_instanceId != bot->GetInstanceId()" in action
assert "CURRENT_AUTOREPEAT_SPELL" in action and "CURRENT_GENERIC_SPELL" in action
assert action.index("IsPositive()") < action.index("bot->InterruptSpell(type)")
assert "CANDIDATE_COUNT = 8" in action
assert all(guard in action for guard in ("PATHFIND_NORMAL", "IsTribunalHandoffPointSafe(protectors, requested)",
                                       "IsTribunalHandoffPointSafe(protectors, end)", "IsWaitingForLastMove(priority)"))
assert "segment.distanceSquared(center)" in source and "GAZE_CLEARANCE * GAZE_CLEARANCE" in source
for file in ("HoSTriggers.h", "HoSTriggerContext.h", "HoSStrategy.cpp"):
    assert '"tribunal protector handoff"' in (MODULE / file).read_text(), file

def confirmed(victims, at_safe_point=True, moving=False):
    return bool(victims) and all(victim == 1146 for victim in victims) and at_safe_point and not moving

assert confirmed([1146, 1146])
assert not confirmed([])
assert not any(confirmed(victims) for victims in ([1149], [1147], [189], [None], [1146, 1147]))
assert not confirmed([1146], moving=True)
assert not confirmed([1146], at_safe_point=False)
report = {"historical_endpoint_checks": historical, "confirmed_cases": 9,
          "limits": "Geometry and source checks only. Alternative points still require native terrain and navigation."}
(HERE / "static-replay.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report))
