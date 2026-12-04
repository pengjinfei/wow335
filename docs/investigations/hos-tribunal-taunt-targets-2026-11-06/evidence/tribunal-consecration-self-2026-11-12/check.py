"""Static scope checks and prepare, but do not compile, the actual-method boundary harness."""
import difflib
import gzip
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
MODULE = ROOT / "azerothcore-wotlk/modules/mod-playerbots"
NAMES = ["src/Ai/Class/Paladin/Actions/PaladinActions.h", "src/Ai/Class/Paladin/Actions/PaladinActions.cpp"]


def block(text, marker):
    start = text.index(marker)
    brace = text.index("{", start)
    depth = 0
    for index in range(brace, len(text)):
        depth += (text[index] == "{") - (text[index] == "}")
        if depth == 0:
            return text[start:index + 1]
    raise AssertionError(marker)


state = json.loads((HERE / "before-state.json").read_text())
changed = [n for n, sha in state["source_sha256"].items()
           if hashlib.sha256((MODULE / n).read_bytes()).hexdigest() != sha]
assert set(changed) == set(NAMES), changed
header, source = [(MODULE / n).read_text() for n in NAMES]
declaration = block(header, "class CastConsecrationAction :") + ";"
method = block(source, "bool CastConsecrationAction::isUseful()")
assert 'public CastMeleeSpellAction' in declaration and 'return "self target";' in declaration
assert 'CastSpellAction::isUseful()' in method and 'CastMeleeSpellAction::isUseful()' not in method
assert 'CanStartAttack(enemy)' in method and 'CalcRadius(bot)' in method
assert not re.search(r'CastSpell\(|CanCastSpell\(|InterruptSpell\(|MoveTo\(|Database|GetCreatureList', method)
assert 'bool Execute' not in declaration and 'bool isPossible' not in declaration
context = (MODULE / "src/Ai/Class/Paladin/PaladinAiObjectContext.cpp").read_text()
assert 'creators["consecration"] = &PaladinAiObjectContextInternal::consecration;' in context
assert 'return new CastConsecrationAction(botAI);' in context
template = (HERE / "action-test-template.cpp").read_text()
test = template.replace("// INJECT_CLASS", declaration).replace("// INJECT_METHOD", method)
(HERE / "consecration-action-test.cpp").write_text(test)
verified = HERE / "cpp-test-verification.json"
test_verified = json.loads(verified.read_text()) if verified.exists() else {}
test_passed = bool(test_verified.get("executed") and test_verified.get("returncode") == 0
                   and test_verified.get("test_source_sha256") == hashlib.sha256(test.encode()).hexdigest())
patch = []
for name in NAMES:
    old = (HERE / ("before-" + Path(name).name)).read_text()
    new = (MODULE / name).read_text()
    patch.extend(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                      fromfile="a/" + name, tofile="b/" + name))
(HERE / "candidate.diff").write_text("".join(patch))
run = HERE.parent / "tribunal-consecration-position-2026-11-11/brann-checkpoint"
frames = json.loads(gzip.decompress((run / "nearby-add-rejections.json.gz").read_bytes()))
ready = [r for r in frames if r["frame"]["rel_ms"] < 487621 and r["frame"]["cd_active"] == "false"
         and r["frame"]["gcd_ms"] == "0"]
assert len(ready) == 3
geometry = [dict(rel_ms=r["frame"]["rel_ms"], current_dist=float(r["frame"]["target_dist3d"]),
                 eligible_distance=min(float(e["dist3d"]) for e in r["nearby_adds_hitting_others"])) for r in ready]
assert all(r["eligible_distance"] <= 8 and r["current_dist"] > 5 for r in geometry)
(HERE / "static-checks.json").write_text(json.dumps(dict(
    changed_sources=changed, preserved_source_files=len(state["source_sha256"]) - len(changed),
    original_melee_classification=True, inherited_cast_checks=True, replay_geometry=geometry,
    cpp_harness_prepared=True, cpp_harness_compiled=test_passed, cpp_harness_executed=test_passed,
    limitations=["Geometry replay does not execute C++ or establish actual cast/aggro success.",
                 "The prepared harness uses engine doubles and is not a live-core integration test."],
    sha256={n: hashlib.sha256((MODULE / n).read_bytes()).hexdigest() for n in NAMES}), indent=2) + "\n")
print("PASS: only 2 Paladin sources changed; inherited cast checks/classification retained; 3 historical geometries covered")
print("PASS: actual-method C++ policy harness (21 cases)" if test_passed
      else "PREPARED: actual-method C++ policy harness; not compiled or executed")
