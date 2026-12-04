"""Run the single authorized original realm1 Brann checkpoint and archive its natural terminal state."""

import argparse
import datetime
import gzip
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import tempfile
import time
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
OUT = HERE / "brann-checkpoint"
SCENARIO = "heroic-hos-run-from-brann-h5g"
BINARY = CORE / "var/bin/ws-hos-healer-smash-1112"
CONFIG = CORE / "env/dist/etc/worldserver.conf"
MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"


def now():
    return datetime.datetime.now(ZoneInfo("Asia/Shanghai")).isoformat()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def query(sql, realm=1):
    assert sql.lstrip().upper().startswith("SELECT ")
    database = "acore_characters" + (str(realm) if realm > 1 else "")
    args = [MYSQL, "--defaults-extra-file=" + os.environ["WOW335_MYSQL_RO_DEFAULTS"],
            "--protocol=TCP", "--host=127.0.0.1", "--port=3306", "--batch", "--raw",
            "--skip-column-names", database, "--execute", sql]
    for attempt in range(5):
        result = subprocess.run(args, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            return result.stdout
        if attempt < 4:
            time.sleep(1)
    raise RuntimeError("Read-only local database query failed; credentials omitted")


def unfinished():
    return {n: int(query("SELECT COUNT(*) FROM raidtest_runs WHERE finished_at IS NULL", n))
            for n in range(1, 9)}


def listeners():
    result = subprocess.run(["lsof", "-nP", "-iTCP:45000-45007", "-sTCP:LISTEN"],
                            capture_output=True, text=True)
    assert result.returncode in (0, 1), result.stderr
    return result.stdout.splitlines()


def realm1_owner():
    result = subprocess.run(["lsof", "-t", "-nP", "-iTCP:45000", "-sTCP:LISTEN"],
                            capture_output=True, text=True)
    assert result.returncode in (0, 1), result.stderr
    return result.stdout.strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    before = json.loads((OUT / "before-build.json").read_text())
    build = json.loads((OUT / "build-verification.json").read_text())
    assert build["returncode"] == 0 and build["cpp_tests_passed"]
    before["candidate_source_sha256"] = build["source_sha256"]
    for path, expected in before["original_config_sha256"].items():
        assert sha(ROOT / path) == expected, path
    for path, expected in before["candidate_source_sha256"].items():
        assert sha(ROOT / path) == expected, path
    assert not listeners(), "A realm already listens; do not replace it"
    counts = unfinished()
    assert not any(counts.values()), counts
    assert re.search(r"^Playerbots.PerfMonEnabled\s*=\s*0\s*$",
                     (CORE / "env/dist/etc/modules/playerbots.conf").read_text(), re.M)
    scenario_file = CORE / f"env/dist/etc/modules/mod-raidtest-scenario-{SCENARIO}.conf"
    baseline_scenario = HERE.parent / "tribunal-consecration-self-2026-11-12/brann-checkpoint" / scenario_file.name
    assert scenario_file.read_bytes() == baseline_scenario.read_bytes()
    assert BINARY.is_file()
    save("preflight.json", {"at": now(), "unfinished": counts, "listeners": [], "scenario": SCENARIO,
                            "scenario_sha256": sha(scenario_file), "binary_sha256": sha(BINARY)})
    print("PREFLIGHT PASSED", flush=True)
    if not args.run:
        return
    assert not (OUT / "run-request.json").exists(), "Single-run authorization already dispatched"

    private = Path(tempfile.mkdtemp(prefix="hos-healer-checkpoint-", dir="/private/tmp"))
    fifo = private / "console.fifo"
    os.mkfifo(fifo, 0o600)
    assert stat.S_ISFIFO(fifo.stat().st_mode)
    original = CONFIG.read_bytes()
    logger = (HERE.parent / "tribunal-consecration-self-2026-11-12/brann-checkpoint/logger.txt").read_bytes()
    traced = original + b"\n" + logger
    (OUT / "logger.txt").write_bytes(logger)
    reference = json.loads((HERE.parent / "tribunal-consecration-self-2026-11-12/brann-checkpoint/"
                            "n1-inputs.json").read_text())["sha256"]
    old_binary = str((CORE / "var/bin/ws-hos-consecration-self-1112").relative_to(ROOT))
    sources = {path: sha(ROOT / path) for path in reference
               if path not in before["original_config_sha256"] and path != old_binary}
    sources.update(before["candidate_source_sha256"])
    sources[str(BINARY.relative_to(ROOT))] = sha(BINARY)
    for name, repo in [("core", CORE), ("playerbots", CORE / "modules/mod-playerbots"),
                       ("raidtest", CORE / "modules/mod-raidtest")]:
        result = subprocess.run(["git", "diff", "HEAD"], cwd=repo, capture_output=True, check=True)
        (OUT / (name + "-full.diff")).write_bytes(result.stdout)
    save("frozen-inputs.json", {"at": now(), "scenario": SCENARIO, "sha256": sources,
                                "baseline_config_sha256": before["original_config_sha256"],
                                "runtime_worldserver_sha256": hashlib.sha256(traced).hexdigest(),
                                "input_count": len(sources) + len(before["original_config_sha256"]),
                                "controller_sha256": sha(__file__)})
    relay = server = caffeine = None
    terminal = False
    start_wall = time.time()

    def send(command):
        fd = os.open(fifo, os.O_WRONLY | os.O_NONBLOCK)
        try:
            os.write(fd, (command + "\n").encode())
        finally:
            os.close(fd)
        with (OUT / "commands.jsonl").open("a") as stream:
            stream.write(json.dumps({"at": now(), "realm": 1, "command": command}) + "\n")

    try:
        assert CONFIG.read_bytes() == original, "Configuration changed after preflight"
        CONFIG.write_bytes(traced)
        caffeine = subprocess.Popen(["caffeinate", "-ims"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        relay = subprocess.Popen(["python3", "-u", str(ROOT / "scripts/fifo_relay.py"), str(fifo)],
                                 stdout=subprocess.PIPE)
        with (OUT / "runtime.txt").open("wb") as runtime:
            server = subprocess.Popen([str(BINARY), "-c", str(CONFIG)], cwd=CORE, stdin=relay.stdout,
                                      stdout=runtime, stderr=subprocess.STDOUT)
        relay.stdout.close()
        save("owned-processes.json", {"at": now(), "worldserver": server.pid, "relay": relay.pid,
                                      "caffeinate": caffeine.pid, "fifo": str(fifo)})
        for _ in range(150):
            assert server.poll() is None, "Server exited during startup"
            if realm1_owner():
                assert realm1_owner() == str(server.pid), "Realm1 port is held by another process"
                break
            time.sleep(2)
        else:
            raise RuntimeError("Server startup timed out; no run dispatched")
        baseline_id = int(query("SELECT COALESCE(MAX(id),0) FROM raidtest_runs"))
        send("raidtest status")
        send("raidtest scenario show " + SCENARIO)
        send("playerbots pmon toggle")
        send("playerbots pmon reset")
        save("run-request.json", {"at": now(), "scenario": SCENARIO, "attempts": 1,
                                   "previous_max_run_id": baseline_id})
        send("raidtest run " + SCENARIO + " --attempts 1")
        for _ in range(90):
            row = query("SELECT r.id,r.started_at,a.id FROM raidtest_runs r "
                        "JOIN raidtest_attempts a ON a.run_id=r.id "
                        f"WHERE r.id>{baseline_id} ORDER BY r.id DESC LIMIT 1").rstrip("\n")
            if row:
                break
            assert server.poll() is None, "Server exited before run registration"
            time.sleep(1)
        else:
            raise RuntimeError("Dispatched run did not register; do not dispatch again")
        run_id, started, attempt_id = row.split("\t")
        run_id, attempt_id = int(run_id), int(attempt_id)
        entry = {"realm": 1, "run": run_id, "attempt": attempt_id, "started_at": started,
                 "scenario": SCENARIO, "full_hos_denominator": False}
        save("run.json", entry)
        print("QUEUED", json.dumps(entry), flush=True)
        while True:
            row = query("SELECT r.id,r.finished_at,a.id,a.result,a.duration_ms,a.deaths,a.notes "
                        "FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id "
                        f"WHERE r.id={run_id}").rstrip("\n")
            fields = row.split("\t")
            terminal = fields[1] != "NULL"
            save("latest.json", {**entry, "at": now(), "closed": terminal, "terminal_row": row})
            if terminal:
                (OUT / "terminal.tsv").write_text(row + "\n")
                break
            assert server.poll() is None, "Server exited with an unfinished run; preserve state for recovery"
            time.sleep(5)
        send("playerbots pmon stack")
        send("playerbots pmon toggle")
        time.sleep(2)
        send("server exit")
        server.wait(timeout=90)
        for helper in (relay, caffeine):
            if helper.poll() is None:
                helper.terminate()
            helper.wait(timeout=10)
        for name in ["Playerbots.log", "TribunalTaunt.log", "TribunalGaze.log", "TribunalCleave.log",
                     "KrystallusProbe.log", "pmon_total.json"]:
            path = CORE / name
            if path.exists() and path.stat().st_mtime >= start_wall:
                if name == "pmon_total.json":
                    shutil.copy2(path, OUT / "pmon.json")
                else:
                    with path.open("rb") as source, gzip.open(OUT / (path.stem + ".txt.gz"), "wb") as dest:
                        shutil.copyfileobj(source, dest)
        events = query("SELECT rel_ms,event_type,source_guid,target_guid,spell_id,actor_entry,value,detail "
                       f"FROM raidtest_events WHERE attempt_id={attempt_id} ORDER BY rel_ms,id")
        with gzip.open(OUT / "events.tsv.gz", "wt") as stream:
            stream.write(events)
        roster_dir = OUT / "rosters"
        roster_dir.mkdir(exist_ok=True)
        for path in (CORE / "raidtest-rosters").glob(f"run-{run_id}-attempt-1-slot-*.tsv"):
            shutil.copy2(path, roster_dir / path.name)
        shutil.copy2(scenario_file, OUT / scenario_file.name)
        print("NATURAL TERMINAL", row, flush=True)
    finally:
        # Do not restore live inputs or terminate a still-running encounter after a monitoring failure.
        stopped = server is None or server.poll() is not None
        if stopped:
            for helper in (relay, caffeine):
                if helper and helper.poll() is None:
                    helper.terminate()
                    helper.wait(timeout=10)
            assert CONFIG.read_bytes() == traced, "Configuration changed externally; private original retained"
            CONFIG.write_bytes(original)
            pmon = CORE / "pmon_total.json"
            if before["original_pmon"]["exists"]:
                shutil.copy2(OUT / "original-pmon.json", pmon)
            elif pmon.exists():
                pmon.unlink()
            for path, expected in before["original_config_sha256"].items():
                assert sha(ROOT / path) == expected, path
            for path, expected in sources.items():
                assert sha(ROOT / path) == expected, path
            counts = unfinished()
            save("closure.json", {"at": now(), "natural_terminal": terminal, "unfinished": counts,
                                  "listeners": listeners(), "configs_restored": 35,
                                  "pmon_restored": (not pmon.exists() if not before["original_pmon"]["exists"]
                                                    else sha(pmon) == before["original_pmon"]["sha256"]),
                                  "owned_processes_absent": all(p is None or p.poll() is not None
                                                                for p in (server, relay, caffeine))})
        else:
            save("monitoring-error.json", {"at": now(), "server_pid": server.pid,
                                           "run_preserved": True, "configuration_left_for_live_server": True})


if __name__ == "__main__":
    main()
