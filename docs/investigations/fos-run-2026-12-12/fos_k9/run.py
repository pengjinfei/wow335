"""Forge of Souls on home-mbp 2026-12-12: ws-fos-1212t = ws-fos-1212s + K9 (Wailing: wells no longer block the picked player walk-in or the way out of the band; only the spot behind him avoids them); ws-fos-1212s = ws-fos-1212r + K8 (Wailing: any way out to the side waits for the first tick when on the line, also when a well shuts the way back); ws-fos-1212r = ws-fos-1212q + P3 (reaper rule: spot height from the ground, within 3 yd of the bot, sight checks at that height); ws-fos-1212q = ws-fos-1212p + W (Devourer: keep out of Well of Souls, in and out of Wailing; interrupt own cast before leaving the band from in front) + P2 (reaper rule ignores a reaper on the bot; spot within 28 yd and sight of the main tank); ws-fos-1212p = ws-fos-1212o + K7 (Wailing picked player holds the tick inside 4 yd; stop own cast before leaving the band) + P (healer and ranged stand 18 yd from Soulguard Reapers, Frost Nova 15 yd) + route pack 732 cc=0; ws-fos-1212o = ws-fos-1212n + K6 (Wailing picked player walks in to 3 yd during the cast; K5 wait only when the side exit is shorter); ws-fos-1212n = ws-fos-1212m + K5 (Wailing: on the beam's line, wait for its first turn and run the other way); ws-fos-1212m = ws-fos-1212l - both temporary Wailing diagnostics + N (priest healer Fear Wards himself in Bronjahm's storm phase, none on the tank in that fight); core clean; ws-fos-1212l = ws-fos-1212k + K4 (Wailing: leave the band 3 yd past its edge; hold the tick in his front half while it sweeps); ws-fos-1212k = ws-fos-1212j - core H (spell_cone difficulty copy; reverted, no effect on the CONE_LINE beam) + K3 (Wailing Souls: leave the beam band the short way); ws-fos-1212j = ws-fos-1212i + temporary core diagnostic fos-wail-beam (Server.log, boss_devourer_of_souls.cpp); ws-fos-1212i = ws-fos-1212h + M (no flee in Bronjahm's storm phase) + Wailing move diagnostic (fos-wail-diag in Playerbots.log); ws-fos-1212h = ws-fos-1212g + K2 (Wailing Souls: from in front, go round him at the same distance, 60 degrees a step); ws-fos-1212g = ws-fos-1212f + L (everyone stacks within 4 yd of Bronjahm in his storm phase, ranged too); ws-fos-1212f = ws-fos-1212e + J (everyone into Bronjahm's storm circle, fragments or not; FORCED moves) + K (Wailing Souls: stand away from the picked player during the cast; FORCED moves); ws-fos-1212e = ws-fos-1212d + Wailing Souls: the picked player holds still through the cast, anyone in front goes round the side; ws-fos-1212d = ws-fos-1212c + D' (Tremor Totem only within 8 yd of Bronjahm); ws-fos-1212c = ws-fos-1212b (FoS layer A C D E + route F) + core H (spell_cone
cones copied to SpellDifficulty variants: heroic Wailing Souls 70324 becomes the 5 degree beam) + FoS G (healer and tank
move into Bronjahm's storm circle even with a Corrupted Soul up), entrance full run on all 8 lanes.

    python3 run.py --plan 1:vh,2:uk --batch r1          # preflight only
    python3 run.py --plan 1:vh,2:uk --batch r1 --run    # launch
"""

import argparse
import datetime
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
ROOT = next(p for p in BASE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
DIST = CORE / "env/dist"
BINARY = CORE / "var/bin/ws-fos-1212t"
BINARY_SHA = "4a8a7528a55a2794a57dfea26a95d547465d7dbe557554d5c71213fcaf471946"
ROUTES = CORE / "modules/mod-playerbots/data/dungeon-routes"
MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
SCENARIO = dict(toc="heroic-toc5-run-h5g", hor="heroic-hor-run-h219")
WAVE = {int(n): k for n, k in (i.split(":") for i in sys.argv[sys.argv.index("--plan") + 1].split(","))}
assert WAVE and set(WAVE) <= set(range(1, 9)), WAVE
SCEN = {n: SCENARIO.get(d, f"heroic-{d}-run-h5g") for n, d in WAVE.items()}
HEADS = dict(core="b852136f6", playerbots="b5bb1150", raidtest="557d7a3")
# The playerbots source of the binary: HEAD plus this working-tree diff (git diff HEAD), uncommitted.
PLAYERBOTS_DIFF_SHA = "0852c702a7861b3e29eb5b4bc71665a836f4bd68d2be0f7c9b7b69c214530775"
CORE_DIFF_SHA = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"  # no core changes
OUT = BASE / sys.argv[sys.argv.index("--batch") + 1]
LANES = sorted(WAVE)
# The scripts' opt-out of the daily instance reset (scripts/restart_realm.sh): with this marker the reset rows are pushed
# a year ahead before the servers start and the servers run with a 365x reset period, so refilled rows are a year out too.
# This script starts worldserver itself and skipped that step (fixed since 2026-12-08).
NO_RESET_MARKER = DIST / "etc/no-daily-instance-reset"
RESET_ENV = dict(AC_RATE_INSTANCE_RESET_TIME="365")
BUDGET_S = 5800  # one attempt's timeout (4500 s) plus the harness's own margin
# Every lane's playerbots shares Playerbots.CommandServerPort = 8888 and its command-server thread logs a bind
# error when another lane owns it; the thread catches it and the world server is unaffected (PlayerbotCommandServer.
# Run() wraps the bind in try/catch), so this is noise, not a failure mode.
LOG_BLOCK = b"""
# PoS batch trace: raidtest lifecycle on the console appender (same block as earlier batches).
Logger.raidtest=Debug,Console
Appender.Console=1,4,0,"1 9 3 6 5 8"
"""


def now():
    return datetime.datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(timespec="seconds")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def lane(n):
    conf_dir = DIST / "etc" if n == 1 else DIST / "etc" / f"realm{n}"
    # Realm 1 keeps its own config's WorldServerPort (8085); realms 2+ were built by make-realm.sh at 45000+n-1.
    return dict(conf=conf_dir / "worldserver.conf", cwd=CORE if n == 1 else CORE / "var" / f"realm{n}",
                port=8085 if n == 1 else 45000 + n - 1,
                db="acore_characters" if n == 1 else f"acore_characters{n}")


def query(sql, db="acore_characters"):
    assert sql.lstrip().upper().startswith("SELECT "), "read-only"
    args = [MYSQL, "--protocol=TCP", "--host=127.0.0.1", "--port=3306", "--user=acore", "--password=acore",
            "--batch", "--raw", "--skip-column-names", db, "--execute", sql]
    result = subprocess.run(args, capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, "database query failed"
    return result.stdout


def push_resets(n):
    """The scripts' UPDATE, with every server stopped (the core only reads the table at startup)."""
    args = [MYSQL, "--protocol=TCP", "--host=127.0.0.1", "--port=3306", "--user=acore", "--password=acore",
            "--batch", "--raw", "--skip-column-names", lane(n)["db"], "--execute",
            "UPDATE instance_reset SET resettime = UNIX_TIMESTAMP() + 365*86400; SELECT ROW_COUNT();"]
    result = subprocess.run(args, capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, "instance_reset push failed"
    return int(result.stdout.split()[-1])


def listener(port):
    p = subprocess.run(["lsof", "-t", "-nP", f"-iTCP:{port}", "-sTCP:LISTEN"], capture_output=True, text=True)
    return p.stdout.split()


def scene_conf(n):
    return lane(n)["conf"].parent / "modules" / f"mod-raidtest-scenario-{SCEN[n]}.conf"


def map_of(n):
    return int(next(l for l in scene_conf(n).read_text().splitlines() if l.startswith("MapId")).split("=")[1])


def reset_budget(n):
    row = query(f"SELECT resettime-UNIX_TIMESTAMP(), FROM_UNIXTIME(resettime) FROM instance_reset "
                f"WHERE mapid={map_of(n)} AND difficulty=1", lane(n)["db"]).strip().split("\t")
    return dict(realm=n, remaining_seconds=int(row[0]), reset_at=row[1])


def preflight():
    problems, info = [], {}
    info["binary"] = dict(path=str(BINARY.relative_to(ROOT)), sha256=sha(BINARY))
    if info["binary"]["sha256"] != BINARY_SHA:
        problems.append("binary sha256 is not ws-fos-1212t")
    info["routes"] = {p.name: sha(p) for p in sorted(ROUTES.glob("*.route"))}
    info["heads"] = {name: subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
                     for name, path in [("management", ROOT), ("core", CORE),
                                        ("playerbots", CORE / "modules/mod-playerbots"),
                                        ("raidtest", CORE / "modules/mod-raidtest")]}
    info["worktrees"] = {name: subprocess.check_output(["git", "-C", str(path), "status", "--short"], text=True)
                         .splitlines()
                         for name, path in [("core", CORE), ("playerbots", CORE / "modules/mod-playerbots"),
                                            ("raidtest", CORE / "modules/mod-raidtest")]}
    dirty = {k: v for k, v in info["worktrees"].items() if k not in ("playerbots", "core") and any(not l.startswith("??") for l in v)}
    pb_diff = hashlib.sha256(subprocess.check_output(["git", "-C", str(CORE / "modules/mod-playerbots"), "diff", "HEAD"]))\
        .hexdigest()
    info["playerbots_diff_sha256"] = pb_diff
    if pb_diff != PLAYERBOTS_DIFF_SHA:
        problems.append(f"playerbots working-tree diff {pb_diff[:12]} is not the tested one")
    core_diff = hashlib.sha256(subprocess.check_output(["git", "-C", str(CORE), "diff", "HEAD"])).hexdigest()
    info["core_diff_sha256"] = core_diff
    if core_diff != CORE_DIFF_SHA:
        problems.append(f"core working-tree diff {core_diff[:12]} is not the tested one")
    if any(not l.startswith("??") and not l.endswith("ForgeOfSouls/boss_devourer_of_souls.cpp") for l in info["worktrees"]["core"]):
        problems.append("core has changes outside the Devourer diagnostic")
    if dirty:
        problems.append(f"worktrees not clean: {dirty}")
    for name, want in HEADS.items():
        if not info["heads"][name].startswith(want):
            problems.append(f"{name} HEAD {info['heads'][name][:9]} is not {want}")
    scenarios, confs, resets, orphans = {}, {}, {}, {}
    for n in LANES:
        l = lane(n)
        scene = scene_conf(n)
        if not scene.exists():
            problems.append(f"lane {n}: no {SCEN[n]} config")
            continue
        text = scene.read_text()
        if "DungeonDifficulty = heroic" not in text or "DungeonRun = 1" not in text:
            problems.append(f"lane {n}: scenario flags changed")
        scenarios[n] = sha(scene)
        confs[n] = sha(l["conf"])
        if listener(l["port"]):
            problems.append(f"lane {n}: port {l['port']} already listening")
        orphans[n] = int(query("SELECT COUNT(*) FROM raidtest_runs WHERE finished_at IS NULL", l["db"]).strip())
        if orphans[n]:
            problems.append(f"lane {n}: {orphans[n]} open run rows")
        resets[n] = reset_budget(n)
        if resets[n]["remaining_seconds"] < BUDGET_S and not NO_RESET_MARKER.exists():
            problems.append(f"lane {n}: map {map_of(n)} resets in {resets[n]['remaining_seconds']} s (< {BUDGET_S})")
    info.update(scenario_sha256=scenarios, lane_conf_sha256=confs, resets=resets, open_runs=orphans)
    OUT.mkdir(exist_ok=True)
    (OUT / "preflight.json").write_text(json.dumps(dict(at=now(), problems=problems, **info), indent=2) + "\n")
    return problems, info


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--plan", required=True)
    parser.add_argument("--batch", required=True)
    args = parser.parse_args()
    problems, info = preflight()
    print(json.dumps(dict(problems=problems, resets={n: r["reset_at"] for n, r in info["resets"].items()}),
                     ensure_ascii=False, indent=1), flush=True)
    if problems:
        sys.exit("preflight FAILED")
    print("PREFLIGHT PASSED", flush=True)
    if not args.run:
        return
    assert not (OUT / "request.json").exists(), "this batch has already dispatched"
    import atexit
    lock = open("/private/tmp/posrun-batch.lock", "w")
    lock.write(str(os.getpid()))
    lock.flush()
    # The wrappers around this runner carry the same command line and are not others: the shell that launched it, and
    # caffeinate, which on macOS runs as a child of this process.
    def parent(pid):
        return int(subprocess.run(["ps", "-o", "ppid=", "-p", str(pid)], capture_output=True, text=True).stdout or 1)
    mine, pid = set(), os.getpid()
    while pid > 1:
        mine.add(pid)
        pid = parent(pid)
    others = [pid for pid in subprocess.run(["pgrep", "-f", "pos_(base|cwfirst|cwmult|tyrwait|kill|focus|painsup|garfhide|combo|noaw|wait|lane|lane2|icy|icy2|hold|cand|hoar|walk|conf|merge|merge2|appr|dflos|dflos2|glac|glac2|appr2|appr3|rock|wgap|icyesc|icicle|necro|tlane|toxic|head1|toxic2|brand|forced|tland2|head2|tankds|drake|ghoul|head3|amb|nova|nova2|drk2|xd1|xd2|xd3|xd4|xd5|xd6|xd7|xd8|xd9|xd10|xd_an|xd_anb|lowatk|lowatk2|open2|pull|open|hold1586|hold1441|reach2|icyfw|forge|forge2|an_[a-z0-9]+|fos_[a-z0-9]+)/run.py --run|run.py --plan .* --run"], capture_output=True,
                                            text=True).stdout.split()
              if int(pid) not in mine and parent(int(pid)) != os.getpid()]
    assert not others, f"another batch runner is alive: {others}"
    previous = {n: int(query("SELECT COALESCE(MAX(id),0) FROM raidtest_runs", lane(n)["db"]).strip())
                for n in LANES}
    run_confs, relays, servers, runs = {}, {}, {}, []
    runtime_files = {}

    def log_failure():
        with open("/private/tmp/fos-ro-CiYjCQDs/batch-tb.txt", "a") as tb:
            traceback.print_exc(file=tb)

    def deserters():
        """A lane whose server exited on its own (no `server exit` from this script reached it). Stopping now keeps
        the real cause in its runtime.txt; if the batch disabled everything instead, the other lanes would be shot
        too and the evidence lost."""
        return [n for n in servers if servers[n].poll() is not None
                and b"server exit" not in (OUT / f"realm{n}/runtime.txt").read_bytes()]

    def watch():
        gone = deserters()
        assert not gone, f"lane(s) {gone} exited without a server exit command; check realm*/runtime.txt"

    try:
        for n in LANES:
            l = lane(n)
            conf = DIST / "etc" / f"worldserver-posrun-l{n}.conf"
            assert not conf.exists()
            conf.write_bytes(l["conf"].read_bytes() + LOG_BLOCK)
            run_confs[n] = conf
            fifo = Path(f"/private/tmp/posrun-l{n}.fifo")
            if fifo.exists():
                fifo.unlink()
            os.mkfifo(fifo, 0o600)
            dest = OUT / f"realm{n}"
            # A lane directory that already owns a live relay means another instance of this script is driving the
            # same lanes (seen 2026-12-07: an earlier detached run closing lanes 1-3 under the new one).
            assert not list(dest.glob("request.json")) and not list(dest.glob("owned-processes.json")), \
                f"lane {n}: evidence dir in use by another run"
            dest.mkdir(exist_ok=True)
            runtime_files[n] = (dest / "runtime.txt").open("wb")
            relays[n] = subprocess.Popen(["python3", "-u", str(ROOT / "scripts/fifo_relay.py"), str(fifo)],
                                         stdout=subprocess.PIPE)
            if NO_RESET_MARKER.exists():
                print(f"lane {n}: instance_reset pushed one year ahead: {push_resets(n)} rows", flush=True)
            servers[n] = subprocess.Popen([str(BINARY), "-c", str(conf)], cwd=l["cwd"], stdin=relays[n].stdout,
                                          stdout=runtime_files[n], stderr=subprocess.STDOUT,
                                          env={**os.environ, **RESET_ENV} if NO_RESET_MARKER.exists() else None)
            relays[n].stdout.close()
            (dest / "owned-processes.json").write_text(
                json.dumps(dict(at=now(), worldserver=servers[n].pid, relay=relays[n].pid)) + "\n")
            print(f"lane {n}: started worldserver {servers[n].pid}", flush=True)
        deadline = time.monotonic() + 900
        while time.monotonic() < deadline:
            if all(b"(worldserver-daemon) ready" in tail(runtime_files[n].name) for n in LANES):
                break
            watch()
            time.sleep(5)
        else:
            raise RuntimeError("startup timeout")
        for n in LANES:
            l = lane(n)
            assert listener(l["port"]) == [str(servers[n].pid)], f"lane {n}: unexpected port owner"
            fifo = Path(f"/private/tmp/posrun-l{n}.fifo")

            def send(command, fifo=fifo, n=n):
                fd = os.open(fifo, os.O_WRONLY | os.O_NONBLOCK)
                try:
                    os.write(fd, (command + "\n").encode())
                finally:
                    os.close(fd)
                with (OUT / f"realm{n}/commands.jsonl").open("a") as stream:
                    stream.write(json.dumps(dict(at=now(), command=command)) + "\n")
            send("raidtest status")
            send("raidtest scenario show " + SCEN[n])
            send(f"raidtest run {SCEN[n]} --attempts 1")
            (OUT / f"realm{n}/request.json").write_text(json.dumps(
                dict(at=now(), scenario=SCEN[n], attempts=1, previous_max_run_id=previous[n])) + "\n")
        (OUT / "request.json").write_text(json.dumps(dict(at=now(), scenarios=SCEN, lanes=list(LANES),
                                                         previous_max_run_id=previous)) + "\n")
        for n in LANES:
            started = time.monotonic() + 180
            while time.monotonic() < started:
                row = query(f"SELECT id, started_at FROM raidtest_runs WHERE id>{previous[n]} "
                            f"AND scenario_key='{SCEN[n]}' ORDER BY id DESC LIMIT 1", lane(n)["db"]).strip()
                if row:
                    run_id, at = row.split("\t")
                    runs.append(dict(realm=n, run=int(run_id), started_at=at, closed=False))
                    print("QUEUED", json.dumps(runs[-1]), flush=True)
                    break
                watch()
                time.sleep(2)
            else:
                raise RuntimeError(f"lane {n}: run never registered")
        (OUT / "runs.json").write_text(json.dumps(runs, indent=2) + "\n")
        last_report = 0.0
        while not all(r["closed"] for r in runs):
            for r in runs:
                if r["closed"]:
                    continue
                n = r["realm"]
                row = query("SELECT r.finished_at, a.id, a.result, a.duration_ms, a.deaths, COALESCE(a.notes,'') "
                            "FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id "
                            f"WHERE r.id={r['run']} ORDER BY a.seq", lane(n)["db"]).strip("\n")  # notes may be empty: keep its tab
                parts = row.split("\t")[:6] if row else []
                if len(parts) < 6 or parts[0] == "NULL":
                    watch()
                    continue
                r.update(closed=True, finished_at=parts[0], result=parts[2], duration_ms=int(parts[3]),
                         deaths=int(parts[4]), notes=parts[5], attempt=int(parts[1]))
                (OUT / f"realm{n}/terminal.tsv").write_text(row + "\n")
                (OUT / "runs.json").write_text(json.dumps(runs, indent=2) + "\n")
                print("CLOSED", n, row, flush=True)
                close_lane(n, servers, relays, runtime_files, run_confs)
            if time.monotonic() - last_report >= 120:
                progress = []
                for r in runs:
                    if r["closed"]:
                        continue
                    latest = query("SELECT rel_ms, detail FROM raidtest_events "
                                   f"WHERE attempt_id IN (SELECT id FROM raidtest_attempts WHERE run_id={r['run']}) "
                                   "AND detail LIKE 'route_progress:%' ORDER BY id DESC "
                                   "LIMIT 1", lane(r["realm"])["db"]).strip()
                    progress.append(dict(realm=r["realm"], run=r["run"], latest=latest))
                (OUT / "latest.json").write_text(json.dumps(dict(at=now(), progress=progress), indent=2) + "\n")
                print("PROGRESS", json.dumps(progress), flush=True)
                last_report = time.monotonic()
            time.sleep(15)
        (OUT / "done.json").write_text(json.dumps(dict(at=now(), runs=runs), indent=2) + "\n")
        print("ALL CLOSED", flush=True)
    except BaseException as exc:
        (OUT / "error.json").write_text(json.dumps(dict(at=now(), reason=str(exc), live_state_preserved=True,
                                                        traceback=traceback.format_exc())) + "\n")
        raise
    finally:
        for n in list(servers):
            close_lane(n, servers, relays, runtime_files, run_confs)


def close_lane(n, servers, relays, runtime_files, run_confs):
    """Stop one lane (server exit through its FIFO), archive its logs and events, remove its run config."""
    dest = OUT / f"realm{n}"
    fifo = Path(f"/private/tmp/posrun-l{n}.fifo")
    began = (dest / "runtime.txt").stat().st_mtime if (dest / "runtime.txt").exists() else 0
    try:
        fd = os.open(fifo, os.O_WRONLY | os.O_NONBLOCK)
        os.write(fd, b"server exit\n")
        os.close(fd)
    except OSError:
        pass
    try:
        servers[n].wait(timeout=240)
    except subprocess.TimeoutExpired:
        servers[n].terminate()
        servers[n].wait(timeout=120)
    for _ in range(15):
        if relays[n].poll() is not None:
            break
        time.sleep(1)
    if relays[n].poll() is None:
        relays[n].terminate()
        relays[n].wait(timeout=15)
    runtime_files[n].close()
    for name in ("Playerbots.log", "Server.log", "Errors.log", "TribunalTaunt.log"):
        path = lane(n)["cwd"] / name
        if path.exists() and path.stat().st_mtime >= began:
            with path.open("rb") as src, gzip.open(dest / (path.stem + ".txt.gz"), "wb") as dst:
                shutil.copyfileobj(src, dst)
    terminal = (dest / "terminal.tsv")
    if terminal.exists():
        attempt = terminal.read_text().split("\t")[1].strip()
        events = query("SELECT rel_ms,event_type,source_guid,target_guid,spell_id,actor_entry,value,detail "
                       f"FROM raidtest_events WHERE attempt_id={attempt} ORDER BY rel_ms,id", lane(n)["db"])
        with gzip.open(dest / "events.tsv.gz", "wt") as stream:
            stream.write(events)
    if run_confs.get(n) and run_confs[n].exists():
        run_confs[n].unlink()
    fifo.unlink(missing_ok=True)
    (dest / "archived.json").write_text(json.dumps(dict(at=now(), stopped=True)) + "\n")


def tail(path):
    try:
        size = Path(path).stat().st_size
        with Path(path).open("rb") as stream:
            stream.seek(max(0, size - 40000))
            return stream.read()
    except FileNotFoundError:
        return b""


if __name__ == "__main__":
    main()
