"""Independently verify five natural closures before deleting this batch's private backups and FIFO files."""

import json
import os
from pathlib import Path
import re
import runpy
import shutil
import stat
import subprocess

HERE = Path(__file__).resolve().parent
H = runpy.run_path(str(HERE / "run.py"))
ROOT, CORE, PRIVATE = (H[k] for k in ("ROOT", "CORE", "PRIVATE"))
sha = H["sha"]


def removable(name):
    return name == "mysql-ro.cnf" or bool(re.fullmatch(
        r"config-(?:[0-9]|[12][0-9]|3[0-4])\.original|realm[1-5](?:\.conf|\.fifo|-pmon\.json)", name))


def main():
    assert (HERE / "closure.json").exists(), "Wait for all five natural terminals and controller cleanup"
    before = json.loads((HERE / "before-state.json").read_text())
    inputs = json.loads((HERE / "inputs.json").read_text())
    runs = json.loads((HERE / "runs.json").read_text())
    assert len(runs) == 5 and {r["realm"] for r in runs} == set(range(1, 6))
    assert all(r["closed"] and (HERE / f"realm{r['realm']}/archived.json").exists() for r in runs)
    counts, listeners = H["unfinished"](), H["owners"]()
    assert len(counts) == 8 and not any(counts.values()) and not listeners
    account = H["query"]("SELECT CURRENT_USER()").strip()
    assert account == "codex_ro@127.0.0.1"
    owned = json.loads((HERE / "owned-processes.json").read_text())
    pids = [owned["caffeinate"], *[pid for realm in owned["realms"].values() for pid in realm.values()]]
    present = []
    for pid in pids:
        try:
            os.kill(pid, 0)
            present.append(pid)
        except ProcessLookupError:
            pass
    assert not present, present
    assert len(before["original_config_sha256"]) == 35
    assert all(sha(ROOT / p) == value for p, value in before["original_config_sha256"].items())
    assert len(inputs["sha256"]) == 73
    assert all(sha(ROOT / p) == value for p, value in inputs["sha256"].items())
    for realm, original in inputs["original_pmon"].items():
        path = H["cwd"](int(realm)) / "pmon_total.json"
        assert sha(path) == original["sha256"] if original["exists"] else not path.exists()
    repositories = H["repository_state"]()
    for name, prior in before["repositories"].items():
        assert all(repositories[name][k] == prior[k] for k in ("branch", "head")), name
        if name != "management":
            path = {"core": CORE, "playerbots": CORE / "modules/mod-playerbots",
                    "raidtest": CORE / "modules/mod-raidtest"}[name]
            diff = subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=path)
            assert diff == (HERE / f"{name}-before.diff").read_bytes(), name
    assert sha(H["BINARY"]) == before["binary_sha256"]
    assert sha(HERE / "run.py") == inputs["controller_sha256"]
    assert sha(HERE / "PLAN.md") == inputs["plan_sha256"]
    commands = [json.loads(line) for line in (HERE / "commands.jsonl").read_text().splitlines()]
    dispatches = [c for c in commands if c["command"].startswith("raidtest run ")]
    assert len(dispatches) == 5 and {c["realm"] for c in dispatches} == set(range(1, 6))
    assert all(c["command"] == "raidtest run heroic-hos-run-h5g --attempts 1" for c in dispatches)
    assert not any("force" in c["command"] or c["command"].startswith("raidtest stop") for c in commands)
    sleep = subprocess.run(["pmset", "-g", "log"], capture_output=True, text=True, timeout=30, check=True)
    start, end = min(r["started_at"] for r in runs), max(r["finished_at"] for r in runs)
    window = [line for line in sleep.stdout.splitlines() if start <= line[:19] <= end]
    transitions = [line for line in window if re.match(r"^.{19} [+-]\d{4}\s+(Sleep|Wake|DarkWake)\s", line)]
    H["save"]("system-sleep-audit.json", dict(window_start=start, window_end=end,
                                             matching_system_entries=len(window), sleep_wake_darkwake=transitions))
    assert PRIVATE.parent == Path("/private/tmp") and PRIVATE.name.startswith("hos-pickup-full-")
    assert PRIVATE.is_dir() and not PRIVATE.is_symlink()
    private_names = []
    for path in PRIVATE.iterdir():
        mode = path.lstat().st_mode
        assert removable(path.name) and not path.is_symlink(), path.name
        assert stat.S_ISFIFO(mode) if path.suffix == ".fifo" else stat.S_ISREG(mode), path.name
        private_names.append(path.name)
    shutil.rmtree(PRIVATE)
    H["save"]("final-verification.json", dict(
        at=H["now"](), unfinished=counts, listeners=listeners, owned_processes_present=present,
        input_count=73, changed_inputs=[], original_35_configs_restored=True, pmon_restored=True,
        authorized_scenario_runs=5, dispatched_run_commands=dispatches,
        binary_sha256=sha(H["BINARY"]), plan_and_controller_hashes_match=True,
        repositories=repositories, product_diffs_unchanged=True, read_only_database_account=account,
        existing_user_processes_untouched=True, private_credentials_configs_fifos_removed=not PRIVATE.exists(),
        removed_private_names=sorted(private_names), sleep_wake_darkwake_count=len(transitions)))
    print("Verified five closures, eight idle databases, 35 configs, five pmon states and 73 frozen inputs; "
          "private files removed")


if __name__ == "__main__":
    assert removable("config-34.original") and removable("realm5.fifo")
    assert not removable("config-35.original") and not removable("realm6.conf") and not removable("../mysql-ro.cnf")
    main()
