"""Violet Hold smoke: one attempt of a short scenario on one lane (docs/investigations/vh-wave-2026-12-07).

Lane 1 always owns world port 8085 and its CharacterDatabaseInfo names acore_characters, so a server started for
lane 1 here takes the port and trace config that lane 2 would otherwise claim. Smokes therefore run on lane 2
(port 45001, acore_characters2) with the shared base config, unless --lane 1 is given on a machine where nothing
is holding 8085.

ConfigMgr only opens configs under its own directory ("File not allowed" for any other path), so the run config is
written to env/dist/etc/<name>.conf, removed when the run ends and archived next to the evidence. Stopping the
server closes its relay (stdin EOF) by itself; the relay is never killed while a server might still hold its pipe,
because a server whose stdin closes stops instantly, mid-run if it was busy.

    python3 run_smoke.py --scenario heroic-vh-xevozz-h5g --attempts 3 --out xevozz-iso-A --logger logger.conf
"""

import argparse
import datetime
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import time
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
ROOT = next(p for p in BASE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
DIST = CORE / "env/dist"
MODULES_CONF = DIST / "etc/modules/playerbots.conf"
BINARY = CORE / "var/build/obj/src/server/apps/worldserver"
MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
STARTUP_TIMEOUT = 900  # s; a cold start loads maps and smart_scripts


def now():
    return datetime.datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(timespec="seconds")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def lane_paths(n):
    conf_dir = DIST / "etc" if n == 1 else DIST / "etc" / f"realm{n}"
    return dict(conf=conf_dir / "worldserver.conf", cwd=CORE if n == 1 else CORE / "var" / f"realm{n}",
                port=45000 + n - 1,
                db="acore_characters" if n == 1 else f"acore_characters{n}")


def query(sql, db):
    assert sql.lstrip().upper().startswith("SELECT "), "read-only"
    args = [MYSQL, "--protocol=TCP", "--host=127.0.0.1", "--port=3306", "--user=acore", "--password=acore",
            "--batch", "--raw", "--skip-column-names", db, "--execute", sql]
    result = subprocess.run(args, capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, "database query failed"
    return result.stdout


def listener(port):
    p = subprocess.run(["lsof", "-t", "-nP", f"-iTCP:{port}", "-sTCP:LISTEN"], capture_output=True, text=True)
    return p.stdout.split()


def scenarios():
    return sorted(p.stem.removeprefix("mod-raidtest-scenario-")
                  for p in (DIST / "etc/modules").glob("mod-raidtest-scenario-*.conf"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", default="heroic-vh-xevozz-h5g")
    parser.add_argument("--attempts", type=int, default=1)
    parser.add_argument("--lane", type=int, default=2)
    parser.add_argument("--out", default="")
    parser.add_argument("--logger", default="", help="file appended to the run config (Logger.*/Appender.* lines)")
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()
    if args.list:
        print("\n".join(scenarios()))
        return
    assert args.scenario in scenarios(), "unknown scenario"
    lane = lane_paths(args.lane)
    assert lane["conf"].exists(), f"lane {args.lane} has no config; run build_realms.py first"
    out = BASE / (args.out or f"smoke-{args.scenario}")
    out.mkdir(exist_ok=True)
    assert not (out / "request.json").exists(), "this directory already dispatched"
    assert not listener(lane["port"]), f"lane {args.lane} already has a listener on {lane['port']}"
    orphans = int(query("SELECT COUNT(*) FROM raidtest_runs WHERE finished_at IS NULL", lane["db"]))
    assert orphans == 0, f"{orphans} open run rows; run close_orphans.py first"
    previous = int(query("SELECT COALESCE(MAX(id),0) FROM raidtest_runs", lane["db"]))
    conf = lane["conf"].read_bytes()
    if args.logger:
        conf += b"\n" + Path(args.logger).read_bytes()
    run_conf = DIST / "etc" / f"worldserver-vhsmoke-l{args.lane}.conf"
    assert not run_conf.exists(), "a previous smoke config is still there"
    run_conf.write_bytes(conf)
    fifo = Path(f"/private/tmp/vhsmoke-l{args.lane}.fifo")
    if fifo.exists():
        fifo.unlink()
    os.mkfifo(fifo, 0o600)
    identity = dict(at=now(), lane=args.lane, scenario=args.scenario, attempts=args.attempts,
                    db=lane["db"], port=lane["port"], binary_sha256=sha(BINARY), lane_conf_sha256=sha(lane["conf"]),
                    run_conf_sha256=hashlib.sha256(conf).hexdigest(), modules_conf_sha256=sha(MODULES_CONF),
                    previous_max_run_id=previous,
                    heads={name: subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"],
                                                         text=True).strip()
                           for name, path in [("core", CORE), ("playerbots", CORE / "modules/mod-playerbots"),
                                              ("raidtest", CORE / "modules/mod-raidtest")]})
    (out / "identity.json").write_text(json.dumps(identity, indent=2, sort_keys=True) + "\n")
    mtime_before = {name: (CORE / name).stat().st_mtime if (CORE / name).exists() else 0
                    for name in ["Playerbots.log", "Server.log", "Errors.log"]}

    def send(command):
        assert "\n" not in command
        fd = os.open(fifo, os.O_WRONLY | os.O_NONBLOCK)
        try:
            os.write(fd, (command + "\n").encode())
        finally:
            os.close(fd)
        with (out / "commands.jsonl").open("a") as stream:
            stream.write(json.dumps(dict(at=now(), command=command)) + "\n")

    runtime = (out / "runtime.txt").open("wb")
    relay = subprocess.Popen(["python3", "-u", str(ROOT / "scripts/fifo_relay.py"), str(fifo)], stdout=subprocess.PIPE)
    server = subprocess.Popen([str(BINARY), "-c", str(run_conf)], cwd=lane["cwd"], stdin=relay.stdout,
                              stdout=runtime, stderr=subprocess.STDOUT)
    relay.stdout.close()
    (out / "owned-processes.json").write_text(json.dumps(dict(at=now(), worldserver=server.pid, relay=relay.pid)) + "\n")
    try:
        deadline = time.monotonic() + STARTUP_TIMEOUT
        while time.monotonic() < deadline:
            assert server.poll() is None, "worldserver exited on startup (see runtime.txt)"
            if b"(worldserver-daemon) ready" in runtime_tail(out / "runtime.txt"):
                break
            time.sleep(3)
        else:
            raise RuntimeError("startup timeout")
        assert listener(lane["port"]) == [str(server.pid)], "unexpected port owner"
        send("raidtest status")
        send("raidtest scenario show " + args.scenario)
        send("raidtest run " + args.scenario + f" --attempts {args.attempts}")
        (out / "request.json").write_text(json.dumps(dict(at=now(), scenario=args.scenario,
                                                          attempts=args.attempts, previous_max_run_id=previous)) + "\n")
        run_id = 0
        deadline = time.monotonic() + 180
        while time.monotonic() < deadline and not run_id:
            row = query(f"SELECT id FROM raidtest_runs WHERE id>{previous} AND scenario_key='{args.scenario}' "
                        "ORDER BY id DESC LIMIT 1", lane["db"]).strip()
            run_id = int(row) if row else 0
            assert server.poll() is None
            time.sleep(2)
        assert run_id, "no run row registered; never redispatch"
        print(f"RUN {run_id}", flush=True)
        last = ""
        while True:
            row = query(f"SELECT r.finished_at,a.id,a.seq,a.result,a.duration_ms,a.deaths,COALESCE(a.notes,'') "
                        f"FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id WHERE r.id={run_id} "
                        "ORDER BY a.seq", lane["db"]).strip()
            if row != last:
                (out / "attempts.tsv").write_text(row + "\n")
                print("ATTEMPTS\n" + row, flush=True)
                last = row
            if query(f"SELECT finished_at IS NOT NULL FROM raidtest_runs WHERE id={run_id}", lane["db"]).strip() == "1":
                break
            assert server.poll() is None, "worldserver exited with an open run"
            time.sleep(15)
        send("server exit")
        server.wait(timeout=180)
        deadline = time.monotonic() + 60
        while relay.poll() is None and time.monotonic() < deadline:
            time.sleep(1)
        if relay.poll() is None:
            relay.terminate()
        relay.wait(timeout=15)
        for name in mtime_before:
            path = CORE / name
            if path.exists() and path.stat().st_mtime > mtime_before[name]:
                with path.open("rb") as src, gzip.open(out / (path.stem + ".txt.gz"), "wb") as dst:
                    shutil.copyfileobj(src, dst)
        for attempt in query(f"SELECT id FROM raidtest_attempts WHERE run_id={run_id}", lane["db"]).split():
            events = query("SELECT rel_ms,event_type,source_guid,target_guid,spell_id,actor_entry,value,detail "
                           f"FROM raidtest_events WHERE attempt_id={attempt} ORDER BY rel_ms,id", lane["db"])
            with gzip.open(out / f"events-{attempt}.tsv.gz", "wt") as stream:
                stream.write(events)
        (out / "done.json").write_text(json.dumps(dict(at=now(), run=run_id)) + "\n")
        print("DONE", flush=True)
    except BaseException as exc:
        (out / "error.json").write_text(json.dumps(dict(at=now(), reason=str(exc), live_state_preserved=True)) + "\n")
        raise
    finally:
        runtime.close()
        fifo.unlink(missing_ok=True)
        if run_conf.exists():
            shutil.copy2(run_conf, out / "worldserver.conf")
            run_conf.unlink()


def runtime_tail(path):
    try:
        with path.open("rb") as stream:
            stream.seek(max(0, path.stat().st_size - 40000))
            return stream.read()
    except FileNotFoundError:
        return b""


if __name__ == "__main__":
    main()
