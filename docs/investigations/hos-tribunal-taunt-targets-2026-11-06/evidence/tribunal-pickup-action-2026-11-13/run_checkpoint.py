"""Dispatch exactly one authorized pickup checkpoint using the established controller."""

import json
import os
from pathlib import Path
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
OUT = HERE / "brann-checkpoint"
REFERENCE = HERE.parent / "tribunal-healer-smash-2026-11-12/run_checkpoint.py"
before = json.loads((OUT / "before-build.json").read_text())
build = json.loads((OUT / "build-verification.json").read_text())
os.environ["WOW335_MYSQL_RO_DEFAULTS"] = before["private_mysql_ro_defaults"]
helpers = runpy.run_path(str(REFERENCE))
main, sha, query = (helpers[k] for k in ("main", "sha", "query"))
old = json.loads((HERE.parent / "tribunal-hor-useful-2026-11-13/brann-after-reset/frozen-inputs.json").read_text())
frozen = old["sha256"] | old["baseline_config_sha256"] | build["source_sha256"]
frozen[build["binary"]] = build["binary_sha256"]
assert len(frozen) == 73 and all(sha(ROOT / p) == value for p, value in frozen.items())
assert build["returncode"] == 0 and build["cpp_tests_passed"] and build["threads"] == 4
assert sha(OUT / "build.py") == build["controller_sha256"]
assert sha(OUT / "PLAN.md") == build["plan_sha256"]
assert sha(OUT / "cpp-test-verification.json") == build["cpp_boundary_test_record_sha256"]
for name, path in [("core", CORE), ("playerbots", CORE / "modules/mod-playerbots"),
                   ("raidtest", CORE / "modules/mod-raidtest")]:
    assert subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=path) == (
        OUT / f"{name}-full.diff").read_bytes()


def reset_window_safe(reset_epoch, now_epoch):
    return reset_epoch-now_epoch >= 4500+600


assert reset_window_safe(5100, 0)
assert not reset_window_safe(5099, 0)
assert not reset_window_safe(0, 1)
sql = "SELECT resettime,UNIX_TIMESTAMP(),FROM_UNIXTIME(resettime),NOW() " \
      "FROM instance_reset WHERE mapid=599 AND difficulty=1"
row = query(sql).rstrip("\n").split("\t")
assert len(row) == 4 and reset_window_safe(int(row[0]), int(row[1])), "Reset budget insufficient; no dispatch"
reset = dict(query=sql, row=row, remaining_seconds=int(row[0])-int(row[1]), required_seconds=5100)
(OUT / "dispatch-reset-check.json").write_text(json.dumps(reset, indent=2) + "\n")


def save(name, value):
    if name == "preflight.json":
        value["reset_window"] = reset
    if name == "frozen-inputs.json":
        value["sha256"] = {p: h for p, h in frozen.items() if p not in before["original_config_sha256"]}
        value["input_count"] = len(frozen)
        value["controller_sha256"] = sha(Path(__file__))
        value["reference_controller_sha256"] = sha(REFERENCE)
        value["plan_sha256"] = sha(OUT / "PLAN.md")
        value["build_controller_sha256"] = sha(OUT / "build.py")
        value["build_verification_sha256"] = sha(OUT / "build-verification.json")
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


main.__globals__.update(OUT=OUT, BINARY=ROOT / before["candidate_binary"], save=save)

if __name__ == "__main__":
    main()
