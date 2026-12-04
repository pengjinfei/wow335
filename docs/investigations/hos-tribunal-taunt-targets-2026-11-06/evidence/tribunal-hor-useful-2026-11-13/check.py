"""Check the exact two-file delta and generate an isolated harness from actual production methods."""

import difflib
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
MODULE = ROOT / "azerothcore-wotlk/modules/mod-playerbots"
NAMES = ["src/Ai/Class/Paladin/Actions/PaladinActions.h", "src/Ai/Class/Paladin/Actions/PaladinActions.cpp"]
HELPER = HERE.parent / "tribunal-consecration-self-2026-11-12/check.py"
# Import only its function definition; that historical script also has top-level evidence writes.
helper = HELPER.read_text()
definition = helper[helper.index("def block("):helper.index("\n\nstate =")]
namespace = {}
exec(definition, namespace)
block = namespace["block"]
inputs = {}


def read(path):
    data = path.read_bytes()
    inputs[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data.decode()


state = json.loads(read(HERE / "before-state.json"))
assert {str(p.relative_to(MODULE)) for p in (MODULE/"src").rglob("*")
        if p.is_file() and p.suffix in (".cpp", ".h")} == set(state["source_sha256"])
changed = [name for name, sha in state["source_sha256"].items()
           if hashlib.sha256((MODULE/name).read_bytes()).hexdigest() != sha]
assert set(changed) == set(NAMES), changed
header, source = [read(MODULE/name) for name in NAMES]
old_header, old_source = [read(HERE/("before-"+Path(name).name)) for name in NAMES]
marker = "class CastHandOfReckoningAction :"
declaration = block(header, marker)+";"
old_declaration = block(old_header, marker)+";"
method = block(source, "bool CastHandOfReckoningAction::isUseful()")
possible = block(source, "bool CastHandOfReckoningAction::isPossible()")
assert possible == block(old_source, "bool CastHandOfReckoningAction::isPossible()")
assert declaration.replace("    bool isUseful() override;\n", "") == old_declaration
assert source.replace(method+"\n\n", "", 1) == old_source
assert header.replace(declaration, old_declaration, 1) == old_header
assert method.count("GetTarget()") == 1
assert "target && target->GetVictim() != bot && CastSpellAction::isUseful()" in method
assert not re.search(r"CastSpell\(|CanCastSpell\(|InterruptSpell\(|HasStrategy|LOG_|Database|MoveTo", method)
engine = read(MODULE/"src/Bot/Engine/Engine.cpp")
assert re.search(r'else\s*\{\s*LogAction\("A:%s - USELESS", action->getName\(\).c_str\(\)\);'
                 r'\s*lastRelevance = relevance;\s*\}', engine)
assert 'MultiplyAndPush(actionNode->getAlternatives(), relevance + 0.003f' in engine
context = read(MODULE/"src/Ai/Class/Paladin/PaladinAiObjectContext.cpp")
assert 'creators["hand of reckoning"] = &PaladinAiObjectContextInternal::hand_of_reckoning;' in context
assert 'return new CastHandOfReckoningAction(botAI);' in context
for filename in ["TankPaladinStrategy.cpp", "GenericPaladinStrategyActionNodeFactory.h"]:
    factory = read(MODULE/"src/Ai/Class/Paladin/Strategy"/filename)
    assert 'creators["taunt spell"] = &hand_of_reckoning;' in factory
    assert 'NextAction("righteous defense")' in factory
pull = block(read(MODULE/"src/Ai/Base/Actions/PullActions.cpp"), "bool PullAction::Execute(Event event)")
assert pull.index("if (target->IsInCombat())") < pull.index('context->GetValue<Unit*>("current target")->Set(target)')
assert 'DoSpecificAction(strategy->GetPullActionName(), event, true)' in pull
read(HELPER)
template = read(HERE/"action-test-template.cpp")
for name, decl, useful in [("hor-action-test.cpp", declaration, method),
                          ("hor-before-test.cpp", old_declaration, "")]:
    generated = template.replace("// INJECT_CLASS", decl).replace("// INJECT_USEFUL", useful)
    generated = generated.replace("// INJECT_POSSIBLE", possible)
    (HERE/name).write_text(generated)
patch = []
for name, old, new in zip(NAMES, [old_header, old_source], [header, source], strict=True):
    patch.extend(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                      fromfile="a/"+name, tofile="b/"+name))
(HERE/"candidate.diff").write_text("".join(patch))
read(Path(__file__))
(HERE/"static-checks.json").write_text(json.dumps(dict(
    passed=True, changed_sources=changed, other_module_sources_unchanged=len(state["source_sha256"])-2,
    original_isPossible_unchanged=True, execute_inherited=True, useless_does_not_push_alternatives=True,
    action_factory_and_aliases_preserved=True, pull_sets_current_target_and_calls_same_action=True,
    isolated_actual_method_harness_prepared=True, input_sha256=inputs), ensure_ascii=False, indent=2)+"\n")
print("PASS: exact two-file delta, unchanged original methods/factories/pull path; actual-method harness prepared")
