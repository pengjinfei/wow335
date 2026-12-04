"""Run one additional frozen checkpoint only when the reset window covers its full budget."""

import json
import os
from pathlib import Path
import re
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
OUT = HERE / "brann-after-reset"
PREVIOUS = HERE / "brann-checkpoint"
REFERENCE = HERE.parent / "tribunal-healer-smash-2026-11-12/run_checkpoint.py"
before = json.loads((OUT / "before-build.json").read_text())
assert before["build_ran_this_round"] is False
os.environ["WOW335_MYSQL_RO_DEFAULTS"] = before["private_mysql_ro_defaults"]
helpers = runpy.run_path(str(REFERENCE))
main, sha, query = (helpers[k] for k in ("main", "sha", "query"))
old = json.loads((PREVIOUS / "frozen-inputs.json").read_text())
frozen = old["sha256"] | old["baseline_config_sha256"]
assert len(frozen) == 72 and all(sha(ROOT/p) == h for p, h in frozen.items())
assert sha(ROOT / before["candidate_binary"]) == "b2e9b256172a8674eeb94c881cd67a3f3a7608a0fcae7efc0b83af2ff0ce11a2"
build = json.loads((OUT / "build-verification.json").read_text())
assert build["reused_existing_binary"] and not build["build_ran_this_round"] and build["cpp_tests_passed"]
assert sha(ROOT / before["reused_build_record"]) == before["reused_build_record_sha256"]
for name, path in [("core", CORE), ("playerbots", CORE / "modules/mod-playerbots"),
                   ("raidtest", CORE / "modules/mod-raidtest")]:
    assert subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=path) == (
        OUT / f"{name}-full.diff").read_bytes()


def reset_window_safe(reset_epoch, now_epoch, timeout_seconds):
    return reset_epoch-now_epoch >= timeout_seconds+600


assert reset_window_safe(5100, 0, 4500)
assert not reset_window_safe(5099, 0, 4500)
assert not reset_window_safe(0, 1, 4500)
scenario = CORE / "env/dist/etc/modules/mod-raidtest-scenario-heroic-hos-run-from-brann-h5g.conf"
timeout = int(re.search(r"^TimeoutSeconds\s*=\s*(\d+)\s*$", scenario.read_text(), re.M)[1])
assert timeout == 4500
sql = "SELECT resettime,UNIX_TIMESTAMP(),FROM_UNIXTIME(resettime),NOW() " \
      "FROM instance_reset WHERE mapid=599 AND difficulty=1"
row = query(sql).rstrip("\n").split("\t")
assert len(row) == 4, "A unique reset schedule is required"
assert reset_window_safe(int(row[0]), int(row[1]), timeout), "Insufficient reset window; no run dispatched"
reset_check = dict(query=sql, row=row, remaining_seconds=int(row[0])-int(row[1]),
                   required_seconds=timeout+600, scenario_timeout_seconds=timeout, startup_margin_seconds=600)
(OUT / "dispatch-reset-check.json").write_text(json.dumps(reset_check, indent=2) + "\n")


def save(name, value):
    if name == "preflight.json":
        value["reset_window"] = reset_check
        value["reused_binary_without_build"] = True
    if name == "frozen-inputs.json":
        value["sha256"] = {p: h for p, h in frozen.items() if p not in before["original_config_sha256"]}
        value["input_count"] = len(frozen)
        value["controller_sha256"] = sha(Path(__file__))
        value["reference_controller_sha256"] = sha(REFERENCE)
        value["plan_sha256"] = sha(OUT / "PLAN.md")
        value["reused_build_record"] = before["reused_build_record"]
        value["reused_build_record_sha256"] = before["reused_build_record_sha256"]
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


main.__globals__.update(OUT=OUT, BINARY=ROOT / before["candidate_binary"], save=save)

if __name__ == "__main__":
    main()
