"""Validate the isolated delta and prepare actual-method C++ fixtures without compiling."""

import difflib
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
MODULE = ROOT / "azerothcore-wotlk/modules/mod-playerbots"
FOLDER = "src/Ai/Dungeon/HoS/"
INPUTS = {}


def read(path):
    data = path.read_bytes()
    INPUTS[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data.decode()


def block(text, marker):
    start = text.index(marker)
    opening = text.index("{", start)
    depth = 1
    end = opening+1
    while depth:
        depth += (text[end] == "{") - (text[end] == "}")
        end += 1
    return text[start:end]


state = json.loads(read(HERE / "before-state.json"))
files = {str(p.relative_to(MODULE)): hashlib.sha256(p.read_bytes()).hexdigest()
         for p in (MODULE / "src").rglob("*") if p.suffix in (".h", ".cpp")}
assert files.keys() == state["module_source_sha256"].keys()
names = {p.name for p in (HERE / "before").iterdir()}
changed = {p for p, sha in files.items() if sha != state["module_source_sha256"][p]}
assert changed == {FOLDER + name for name in names} and len(changed) == 7
new = {name: read(MODULE / FOLDER / name) for name in names}
old = {name: read(HERE / "before" / name) for name in names}
helper = block(new["HoSTriggers.cpp"], "Unit* HoSTribunal::FindPickupProtectorTarget(")
trigger = block(new["HoSTriggers.cpp"], "bool TribunalPickupProtectorTrigger::IsActive()")
target = block(new["HoSActions.cpp"], "Unit* TribunalPickupProtectorAction::GetTarget()")
execute = block(new["HoSActions.cpp"], "bool TribunalPickupProtectorAction::Execute(")
trigger_class = block(new["HoSTriggers.h"], "class TribunalPickupProtectorTrigger :") + ";"
action_class = block(new["HoSActions.h"], "class TribunalPickupProtectorAction :") + ";"
restored = dict(new)
restored["HoSTriggers.cpp"] = restored["HoSTriggers.cpp"].replace(helper+"\n\n", "", 1).replace(trigger+"\n\n", "", 1)
restored["HoSTriggers.h"] = restored["HoSTriggers.h"].replace(
    "Unit* FindPickupProtectorTarget(PlayerbotAI* botAI);\n", "", 1).replace(trigger_class+"\n\n", "", 1)
restored["HoSActions.cpp"] = restored["HoSActions.cpp"].replace(target+"\n\n", "", 1).replace(execute+"\n\n", "", 1)
restored["HoSActions.h"] = restored["HoSActions.h"].replace('#include "PaladinActions.h"\n', "", 1).replace(
    action_class+"\n\n", "", 1)
restored["HoSStrategy.cpp"] = restored["HoSStrategy.cpp"].replace(
    '    triggers.push_back(new TriggerNode("tribunal pickup protector", '
    '{NextAction("tribunal pickup protector", 54.0f)}));\n\n', "", 1)
for file, creator in [("HoSTriggerContext.h", "tribunal_pickup_protector"), ("HoSActionContext.h", "pickup_protector")]:
    context = "WotlkDungeonHoS" + ("TriggerContext" if "Trigger" in file else "ActionContext")
    line = f'            creators["tribunal pickup protector"] = &{context}::{creator};\n'
    factory = block(new[file], f"        static {'Trigger' if 'Trigger' in file else 'Action'}* {creator}(")
    restored[file] = restored[file].replace(line, "", 1).replace(factory+"\n\n", "", 1)
assert restored == old, [name for name in names if restored[name] != old[name]]
assert '"current target"' in helper and 'GetCreatureList' not in helper and 'for (' not in helper
assert 'target && botAI->CanCastSpell("hand of reckoning", target)' in trigger
assert "return GetTarget() && CastHandOfReckoningAction::Execute(event);" in execute
assert 'std::string const getName() override { return "tribunal pickup protector"; }' in action_class
assert "bool isUseful()" not in action_class and "bool isPossible()" not in action_class
paladin_h = read(MODULE / "src/Ai/Class/Paladin/Actions/PaladinActions.h")
paladin_cpp = read(MODULE / "src/Ai/Class/Paladin/Actions/PaladinActions.cpp")
parent = block(paladin_h, "class CastHandOfReckoningAction :") + ";"
useful = block(paladin_cpp, "bool CastHandOfReckoningAction::isUseful()")
possible = block(paladin_cpp, "bool CastHandOfReckoningAction::isPossible()")
assert "target && target->GetVictim() != bot && CastSpellAction::isUseful()" in useful
queue = read(MODULE / "src/Script/WorldThr/Queue.cpp")
assert "action->getAction()->getName() == basket->getAction()->getName()" in queue
strategy = read(MODULE / "src/Ai/Class/Paladin/Strategy/TankPaladinStrategy.cpp")
assert 'NextAction("hand of reckoning", ACTION_HIGH + 7)' in strategy
assert 'NextAction("righteous defense on party", ACTION_HIGH + 35.0f)' in strategy
assert 'NextAction("consecration", 52.0f)' in strategy
template = read(HERE / "test-template.cpp")
production = "\n\n".join([parent, useful, possible, trigger_class, action_class, helper, trigger, target, execute])
(HERE / "pickup-action-test.cpp").write_text(template.replace("// INJECT_PRODUCTION", production))
unsafe = production.replace(target, "Unit* TribunalPickupProtectorAction::GetTarget() "
                            "{ return CastHandOfReckoningAction::GetTarget(); }")
(HERE / "pickup-unguarded-test.cpp").write_text(template.replace("// INJECT_PRODUCTION", unsafe))
patch = "".join("".join(difflib.unified_diff(old[name].splitlines(True), new[name].splitlines(True),
                                          fromfile="a/"+FOLDER+name, tofile="b/"+FOLDER+name))
                for name in sorted(names))
(HERE / "candidate.diff").write_text(patch)
read(Path(__file__))
report = dict(passed=True, changed_sources=sorted(changed), other_sources_unchanged=len(files)-7,
              previous_content_preserved_exactly=True, original_paladin_strategy_actions_and_queue_unchanged=True,
              independent_action_name=True, no_current_target_cache=True, no_scans=True,
              cpp_fixture_prepared=True, cpp_fixture_executed=False,
              prepared_boundary_cases=template.count('rejected("') + template.count('check("'),
              negative_control_prepared=True, input_sha256=INPUTS)
(HERE / "static-checks.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: v for k, v in report.items() if k != "input_sha256"}, ensure_ascii=False))
