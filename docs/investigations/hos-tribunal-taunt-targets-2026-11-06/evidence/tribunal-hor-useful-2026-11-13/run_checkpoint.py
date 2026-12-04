"""Reuse the proven single-checkpoint controller, preserving its orchestration and natural terminal rules."""

import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
OUT = HERE / "brann-checkpoint"
CORE = ROOT / "azerothcore-wotlk"
REFERENCE = HERE.parent / "tribunal-healer-smash-2026-11-12/run_checkpoint.py"
before = json.loads((OUT / "before-build.json").read_text())
os.environ["WOW335_MYSQL_RO_DEFAULTS"] = before["private_mysql_ro_defaults"]
helpers = runpy.run_path(str(REFERENCE))
main = helpers["main"]
shared = main.__globals__
sha = helpers["sha"]
old = json.loads((HERE.parent / "hos-original-full-2026-11-13/inputs.json").read_text())
expected_changes = set(before["candidate_source_sha256"])
changed = {p for p, h in old["sha256"].items() if sha(ROOT / p) != h}
assert changed == expected_changes, changed
assert all(sha(ROOT / p) == h for p, h in before["candidate_source_sha256"].items())
assert len(old["sha256"]) == 72
frozen = {p: sha(ROOT / p) for p in old["sha256"] if p != old["binary"]}
frozen[before["candidate_binary"]] = sha(ROOT / before["candidate_binary"])
assert len(frozen) == 72
build = json.loads((OUT / "build-verification.json").read_text())
assert build["returncode"] == 0 and build["built_target"] and build["error_lines"] == 0
assert build["source_sha256"] == before["candidate_source_sha256"]
assert build["binary_sha256"] == frozen[before["candidate_binary"]]
tests = json.loads((HERE / "cpp-test-verification.json").read_text())
assert tests["hor-action-test"]["returncode"] == 0 and "PASS: 14" in tests["hor-action-test"]["stdout"]
assert tests["hor-before-test"]["returncode"] == 1
assert all(sha(HERE / tests[n]["source"]) == tests[n]["source_sha256"]
           for n in ("hor-action-test", "hor-before-test"))
build["cpp_tests_passed"] = True
build["cpp_boundary_test_record_sha256"] = sha(HERE / "cpp-test-verification.json")
(OUT / "build-verification.json").write_text(json.dumps(build, indent=2) + "\n")
for name, path in [("core", CORE), ("playerbots", CORE / "modules/mod-playerbots"),
                   ("raidtest", CORE / "modules/mod-raidtest")]:
    diff = subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=path)
    assert diff == (OUT / f"{name}-full.diff").read_bytes(), name
if before["original_pmon"]["exists"]:
    shutil.copy2(Path(before["private_directory"]) / "pmon.original.json", OUT / "original-pmon.json")


def save(name, value):
    if name == "frozen-inputs.json":
        value["sha256"] = {p: h for p, h in frozen.items() if p not in before["original_config_sha256"]}
        value["input_count"] = len(frozen)
        value["controller_sha256"] = sha(Path(__file__))
        value["reference_controller_sha256"] = sha(REFERENCE)
        value["plan_sha256"] = sha(OUT / "PLAN.md")
        value["seven_line_delta_sha256"] = sha(HERE / "candidate.diff")
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


shared.update(OUT=OUT, BINARY=ROOT / before["candidate_binary"], save=save)

if __name__ == "__main__":
    main()
