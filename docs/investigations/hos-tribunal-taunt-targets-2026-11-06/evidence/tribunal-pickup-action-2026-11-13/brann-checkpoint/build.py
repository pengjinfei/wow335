"""Build exactly the authorized candidate in the existing tree, without installing configs."""

import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
before = json.loads((HERE / "before-build.json").read_text())
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

tests = json.loads((HERE / "cpp-test-verification.json").read_text())
assert tests["passed"]
assert not (HERE / "build-start.json").exists(), "Build already requested; do not silently rebuild"
binary = ROOT / before["candidate_binary"]
assert not binary.exists(), "Preserve an existing variant"
assert all(sha(ROOT/p) == h for p, h in before["original_config_sha256"].items())
assert all(sha(ROOT/p) == h for p, h in before["candidate_source_sha256"].items())
command = ["cmake", "--build", str(CORE/"var/build/obj"), "--target", "worldserver", "--parallel", "4"]
sdk = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
environment = os.environ | dict(SDKROOT=sdk, CCACHE_DISABLE="1", MTHREADS="4")
start = dict(at=datetime.datetime.now().astimezone().isoformat(), command=command, threads=4, sdk=sdk,
             controller_sha256=sha(Path(__file__)), plan_sha256=sha(HERE/"PLAN.md"))
(HERE/"build-start.json").write_text(json.dumps(start, indent=2)+"\n")
with (HERE/"build.txt").open("wb") as log:
    result = subprocess.run(command, cwd=CORE, env=environment, stdout=log, stderr=subprocess.STDOUT)
text = (HERE/"build.txt").read_text(errors="replace")
record = start | dict(finished_at=datetime.datetime.now().astimezone().isoformat(), returncode=result.returncode,
                      built_target="Built target worldserver" in text, error_lines=text.count("error:"))
if result.returncode == 0 and record["built_target"] and record["error_lines"] == 0:
    assert all(sha(ROOT/p) == h for p, h in before["original_config_sha256"].items())
    assert all(sha(ROOT/p) == h for p, h in before["candidate_source_sha256"].items())
    shutil.copy2(CORE/"var/build/obj/src/server/apps/worldserver", binary)
    symbols = subprocess.check_output(["nm", "-C", str(binary)], text=True)
    wanted = ["HoSTribunal::FindPickupProtectorTarget(", "TribunalPickupProtectorTrigger::IsActive()",
              "TribunalPickupProtectorAction::GetTarget()", "TribunalPickupProtectorAction::Execute("]
    matched = [line for line in symbols.splitlines() if any(token in line for token in wanted)]
    assert all(any(token in line for line in matched) for token in wanted), "Candidate method symbol absent"
    record.update(cpp_tests_passed=True, cpp_boundary_test_record_sha256=sha(HERE / "cpp-test-verification.json"),
                  binary=before["candidate_binary"], binary_sha256=sha(binary), method_symbols=matched,
                  configs_unchanged=True, source_sha256=before["candidate_source_sha256"])
(HERE/"build-verification.json").write_text(json.dumps(record, indent=2)+"\n")
print(json.dumps(record), flush=True)
assert result.returncode == 0 and record["built_target"] and record["error_lines"] == 0
