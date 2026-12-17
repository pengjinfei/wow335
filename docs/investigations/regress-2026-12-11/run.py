"""Cross-dungeon regression (2026-12-11) before merging backlog/hor: one full-run scenario per realm per call
(--plan "1:vh,2:uk,..."), two runs per dungeon over four calls, live default (CombatReactDelayWithoutMaster = 100).
Binary ws-regress-1211 = the HoR binary that passed al219/al219b without its two diagnostics: core PathGenerator
(a one-point path across a polygon border is a path, not "no path"), playerbots shared changes (Divine Shield not for a
grouped tank, Divine Protection on critical health; group heals count members within heal distance; route gossip at
the core's interaction range) and the HoR strategy, raidtest kills reset the route stall clock. Pit of Saron is left
out: its full-run code is on home-mbp's branch, not on this machine's main. Preserve live games on monitoring
failure.
r5: ws-regress-1211b, the core special case narrowed to the smooth path's end tolerance (0.3 yd): Ahn'kahet still
stalled at node 1122 (r6 control without the core fix: passed twice). r7 on: ws-regress-1211c, complete corridors
only. hor added."""

import argparse
import sys
import datetime
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import tempfile
import time
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
ROOT = next(p for p in BASE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
EVIDENCE = ROOT / "docs/investigations/hos-tribunal-taunt-targets-2026-11-06/evidence"
HELPERS = runpy.run_path(str(EVIDENCE / "tribunal-healer-smash-2026-11-12/run_checkpoint.py"))
query, unfinished, sha = (HELPERS[name] for name in ("query", "unfinished", "sha"))
# key: scenario, map, route, PreparationX marker, kill marker in the scenario, preflight and dispatch reset budgets (s)
DUNGEONS = dict(
    uk=("heroic-uk-run-h5g", 574, "574-utgarde-keep.route", "153.8", "KillOnInstanceData = 2:3", 7200, 6900),
    nexus=("heroic-nexus-run-h5g", 576, "576-the-nexus.route", "145.9", "KillOnBossState = 3", 7200, 6900),
    an=("heroic-an-run-h5g", 601, "601-azjol-nerub.route", "413.3", "KillOnBossState = 2", 7200, 6900),
    ak=("heroic-ak-run-h5g", 619, "619-ahnkahet.route", "333.4", "KillOnBossState = 3", 7200, 6900),
    dtk=("heroic-dtk-run-h5g", 600, "600-drak-tharon-keep.route", "-517.3", "KillOnBossState = 4", 7200, 6900),
    vh=("heroic-vh-run-h5g", 608, "608-violet-hold.route", "1808.8", "KillOnBossState = 2", 7200, 6900),
    gd=("heroic-gd-run-h5g", 604, "604-gundrak.route", "1882.3", "KillOnBossState = 3", 7200, 6900),
    hos=("heroic-hos-run-h5g", 599, "599-halls-of-stone.route", "1153.24", "KillOnBossState = 3", 7200, 6900),
    hol=("heroic-hol-run-h5g", 602, "602-halls-of-lightning.route", "1331.5", "KillOnBossState = 2", 7200, 6900),
    cos=("heroic-cos-run-h5g", 595, "595-culling-of-stratholme.route", "2045.0", "KillOnInstanceData = 0:11", 7200, 6900),
    up=("heroic-up-run-h5g", 575, "575-utgarde-pinnacle.route", "584.1", "KillOnInstanceData = 3:3", 7200, 6900),
    fos=("heroic-fos-run-h5g", 632, "632-forge-of-souls.route", "4923.0", "KillOnBossState = 1", 7200, 6900),
    toc=("heroic-toc5-run-h5g", 650, "650-trial-of-the-champion.route", "805.2", "KillOnBossState = 2", 7200, 6900),
    hor=("heroic-hor-run-h219", 668, "668-halls-of-reflection.route", "5239.0", "KillOnBossState = 2", 4500, 4200),
)
PLAN = {int(n): key for n, key in (item.split(":") for item in sys.argv[sys.argv.index("--plan") + 1].split(","))}
assert PLAN and set(PLAN) <= set(range(1, 9)) and set(PLAN.values()) <= set(DUNGEONS), PLAN
REALMS = sorted(PLAN)
ROSTER = "mod-raidtest-roster-heroic5gear-n5talents-v2.conf"
# HoR heroic requires average item level 219 (dungeon_access_template); the user gave HoR its own 219 tier.
ROSTERS = {key: "mod-raidtest-roster-heroic5gear219-n5talents-v1.conf" if key == "hor" else ROSTER for key in DUNGEONS}
BATCH = sys.argv[sys.argv.index("--batch") + 1]
# Full batch (events, logs) goes to the untracked data dir; small files are mirrored next to this script for git.
DATA = Path(os.environ.get("WOW335_DATA", ROOT.parent / "wow335-data")) / "investigations" / BASE.name
OUT = DATA / BATCH
GIT_OUT = BASE / BATCH
BIG = ("*.gz", "runtime.txt", "pmon.json", "*.swap")
OUT.mkdir(parents=True, exist_ok=True)


def dungeon(n):
    """scenario, map, route, PreparationX marker, kill marker, preflight and dispatch budgets of realm n's dungeon."""
    return DUNGEONS[PLAN[n]]
# r6 control: the same tree without the core PathGenerator fix (patch in core-pathgen-narrow.patch).
CLEAN_CORE = "--clean-core" in sys.argv
BINARY = CORE / ("var/bin/ws-regress-1211-cleancore" if CLEAN_CORE else "var/bin/ws-regress-1211c")
BINARY_SHA = ("f350ff9ad8a9cc36867d79333f7f659ff4229f368a6444691f4594efb8126ff2" if CLEAN_CORE else
              "3b14952fc93cedea6676caf52073d754c425f04d40221a7799cc8cc847336ce6")
HEADS = dict(core="355e24fc6", playerbots="8d557519", raidtest="d954ae2")  # core = fork main 355e24fc6 (encounter resurrection fix)
# The playerbots source the binary was built from: HEAD plus this working-tree diff.
PLAYERBOTS_DIFF_SHA = "1935c596c672201a547717eb0e8819ce379278461ac735dd6e29d1e21f71ae83"  # backlog/hor as tested (al219/al219b) without the heal-move LOS diagnostic, comments wrapped to 120 columns
RAIDTEST_DIFF_SHA = "e8b75899a1129b014f0a9889d042b823f83e1f1a6cd29b98220c51533cba08dd"  # kills reset the route stall clock
# Uncommitted core files the binary was built with, and their diff: a diagnostic or a fix under test goes here
# (preflight refuses any other core change). Empty set and the sha of b"" for a clean core.
CORE_DIFF_SHA = "68677c4f64fc607fa34f33b89a23003f10379bb4cc70014c293cbf4d70e4b413"  # the PathGenerator fix only
# r7+: complete corridors within the smooth path end tolerance (r5 ws-regress-1211b 567da545...: 0.3 yd, partial
# corridors too; r1-r4 ws-regress-1211 61815ba7...: within 4 yd)
CORE_DIFF_FILES = {"src/server/game/Movement/MovementGenerators/PathGenerator.cpp"}
if CLEAN_CORE:
    CORE_DIFF_SHA, CORE_DIFF_FILES = hashlib.sha256(b"").hexdigest(), set()
RAIDTEST_DIFF_FILES = {"src/Orchestrator/AttemptRunner.cpp", "src/Orchestrator/AttemptRunner.h"}
PLAYERBOTS_DIFF_FILES = {"src/Ai/Base/Value/AoeHealValues.cpp",
                         "src/Ai/Base/Actions/DungeonRunActions.cpp", "src/Ai/Base/Actions/DungeonRunActions.h",
                         "src/Ai/Class/Paladin/Actions/PaladinActions.cpp", "src/Ai/Class/Paladin/Actions/PaladinActions.h",
                         "src/Ai/Class/Paladin/Strategy/TankPaladinStrategy.cpp"} | {
    f"src/Ai/Dungeon/HoR/{f}" for f in ("HoRActionContext.h", "HoRActions.cpp", "HoRActions.h", "HoRStrategy.cpp",
                                        "HoRMultipliers.cpp", "HoRMultipliers.h",
                                        "HoRTriggerContext.h", "HoRTriggers.cpp", "HoRTriggers.h")}
PB = CORE / "env/dist/etc/modules/playerbots.conf"
PRIVATE = Path(json.loads((BASE / "before-state.json").read_text())["private_directory"])
assert PRIVATE.parent == Path("/private/tmp") and PRIVATE.name.startswith("regress-ro-")
os.environ["WOW335_MYSQL_RO_DEFAULTS"] = str(PRIVATE / "mysql-ro.cnf")


def now():
    return datetime.datetime.now(ZoneInfo("Asia/Shanghai")).isoformat()


def save(name, value):
    dest = OUT / name
    tmp = dest.with_suffix(".swap")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(dest)
    mirror()


def mirror():
    for f in OUT.rglob("*"):
        if f.is_file() and not any(f.match(p) for p in BIG):
            d = GIT_OUT / f.relative_to(OUT)
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, d)


def conf(n):
    return (CORE / "env/dist/etc" / (f"realm{n}" if n > 1 else "")) / "worldserver.conf"


def cwd(n):
    return CORE / f"var/realm{n}" if n > 1 else CORE


def owners(port="45000-45007"):
    p = subprocess.run(["lsof", "-t", "-nP", f"-iTCP:{port}", "-sTCP:LISTEN"],
                       capture_output=True, text=True, timeout=20)
    assert p.returncode in (0, 1) and not p.stderr, "Port ownership query failed"
    return p.stdout.split()


def repository_state():
    """Core, playerbots and raidtest clean at the baseline heads."""
    result = {}
    for name, path in [("management", ROOT), ("core", CORE),
                       ("playerbots", CORE / "modules/mod-playerbots"),
                       ("raidtest", CORE / "modules/mod-raidtest")]:
        def git(*args, repo=path):
            return subprocess.check_output(["git", *args], cwd=repo, text=True).rstrip("\n")
        result[name] = dict(branch=git("branch", "--show-current"), head=git("rev-parse", "HEAD"),
                            status=git("status", "--short").splitlines())
        if name == "management":
            continue
        assert result[name]["head"].startswith(HEADS[name]), (name, result[name]["head"])
        tracked = {line[3:] for line in result[name]["status"] if not line.startswith("??")}
        assert tracked == {"playerbots": PLAYERBOTS_DIFF_FILES, "raidtest": RAIDTEST_DIFF_FILES,
                           "core": CORE_DIFF_FILES}.get(name, set()), (name, tracked)
        diff = subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=path)
        (OUT / f"{name}-full.diff").write_bytes(diff)
        result[name]["diff_sha256"] = hashlib.sha256(diff).hexdigest()
        if name == "playerbots":
            assert result[name]["diff_sha256"] == PLAYERBOTS_DIFF_SHA, "playerbots source differs from the binary's"
        if name == "raidtest":
            assert result[name]["diff_sha256"] == RAIDTEST_DIFF_SHA, "raidtest source differs from the binary's"
        if name == "core":
            assert result[name]["diff_sha256"] == CORE_DIFF_SHA, "core source differs from the binary's"
    return result


def reset_budget(realm, minimum, allow_stale=False):
    row = query("SELECT resettime,UNIX_TIMESTAMP(),FROM_UNIXTIME(resettime),NOW() "
                f"FROM instance_reset WHERE mapid={dungeon(realm)[1]} AND difficulty=1", realm).strip().split("\t")
    assert len(row) == 4, "Reset query shape differs"
    remaining = int(row[0])-int(row[1])
    assert remaining >= minimum or (allow_stale and remaining <= 0), "Insufficient reset budget; no dispatch"
    return dict(realm=realm, row=row, remaining_seconds=int(row[0])-int(row[1]), required_seconds=minimum)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--plan", required=True)  # read above into PLAN
    parser.add_argument("--batch", required=True)
    parser.add_argument("--clean-core", action="store_true")  # read above into CLEAN_CORE
    args = parser.parse_args()
    expected = {}
    for n in REALMS:
        route = CORE / "modules/mod-playerbots/data/dungeon-routes" / dungeon(n)[2]
        expected[str(route.relative_to(ROOT))] = sha(route)
    for n in REALMS:
        expected[str((conf(n).parent / "modules/playerbots.conf").relative_to(ROOT))] = sha(conf(n).parent / "modules/playerbots.conf")
    assert sha(BINARY) == BINARY_SHA
    scenarios = {}
    for n in REALMS:
        scenario, map_id, _, prep_x, kill = dungeon(n)[:5]
        scene = conf(n).parent / f"modules/mod-raidtest-scenario-{scenario}.conf"
        text = scene.read_text()
        assert f"PreparationX = {prep_x}" in text and "DungeonDifficulty = heroic" in text and kill in text
        assert f'RosterFile = "{ROSTERS[PLAN[n]]}"' in text and f"MapId = {map_id}" in text
        scenarios[str(scene.relative_to(ROOT))] = sha(scene)
        assert re.search(r"^Playerbots.PerfMonEnabled\s*=\s*0\s*$",
                         (conf(n).parent / "modules/playerbots.conf").read_text(), re.M)
    for key in set(PLAN.values()):  # one scenario file per dungeon, the same on every realm that runs it
        assert len({h for p, h in scenarios.items() if f"-{DUNGEONS[key][0]}.conf" in p}) == 1, key
    assert all((conf(n).parent / "modules/playerbots.conf").resolve() == PB.resolve() for n in REALMS)
    assert re.search(rb"^Playerbots.CombatReactDelayWithoutMaster = 100$", PB.read_bytes(), re.M)
    assert re.search(rb"^Playerbots.DynamicReactDelay = 0$", PB.read_bytes(), re.M)
    expected.update(scenarios)
    for name in {ROSTERS[key] for key in PLAN.values()}:
        roster = CORE / "env/dist/etc/modules" / name
        expected[str(roster.relative_to(ROOT))] = sha(roster)
    assert not owners(), "An existing realm owns a port"
    counts = unfinished()
    assert len(counts) == 8 and not any(counts.values()), counts
    account = query("SELECT CURRENT_USER()").strip()
    assert account == "codex_ro@127.0.0.1"
    # A reset time already past is stale (no server ran across it); startup rolls it forward and the per-dispatch
    # check below (>=4200 s) still guards each slot.
    reset_checks = {n: reset_budget(n, dungeon(n)[5], allow_stale=True) for n in REALMS}
    save("initial-reset-checks.json", reset_checks)
    repos = repository_state()
    save("preflight.json", dict(at=now(), frozen_inputs=len(expected), unfinished=counts, listeners=[],
                                read_only_database_account=account, repositories=repos,
                                binary_sha256=sha(BINARY), scenario_sha256=scenarios))
    print(f"PREFLIGHT PASSED: {PLAN}, inputs frozen, eight databases idle", flush=True)
    if not args.run:
        return
    assert not list(OUT.glob("realm*/request.json")), "This batch has already dispatched; do not repeat"
    original = {n: conf(n).read_bytes() for n in REALMS}
    pb_original = PB.read_bytes()
    pb_run = pb_original  # the live default is the batch's setting: nothing to switch
    pmon_original = {}
    logger = (EVIDENCE / "nexus644-1120/logger.txt").read_bytes()
    (OUT / "logger.txt").write_bytes(logger)
    traced = {n: original[n] + b"\n" + logger for n in REALMS}
    for n in REALMS:
        dest = OUT / f"realm{n}"
        dest.mkdir(exist_ok=True)
        backup = PRIVATE / f"{OUT.name}-realm{n}.conf"
        assert not backup.exists()
        backup.write_bytes(original[n])
        backup.chmod(0o600)
        pmon = cwd(n) / "pmon_total.json"
        pmon_original[n] = dict(exists=pmon.exists(), sha256=sha(pmon) if pmon.exists() else None)
        if pmon.exists():
            shutil.copy2(pmon, PRIVATE / f"{OUT.name}-realm{n}-pmon.json")
        os.mkfifo(PRIVATE / f"{OUT.name}-realm{n}.fifo", 0o600)
    save("inputs.json", dict(at=now(), plan=PLAN, sha256=expected, binary=str(BINARY.relative_to(ROOT)),
                             repositories=repos, controller_sha256=sha(__file__), plan_sha256=sha(BASE / "PLAN.md"),
                             runtime_world_config_sha256={n: hashlib.sha256(traced[n]).hexdigest() for n in REALMS},
                             original_pmon=pmon_original, private_directory=str(PRIVATE),
                             react=100, playerbots_conf_sha256=dict(
                                 original=hashlib.sha256(pb_original).hexdigest(),
                                 run=hashlib.sha256(pb_run).hexdigest())))
    children, runs = {}, []
    caffeine = None
    began = time.time()

    def send(n, command):
        assert "\n" not in command
        fd = os.open(PRIVATE / f"{OUT.name}-realm{n}.fifo", os.O_WRONLY | os.O_NONBLOCK)
        try:
            os.write(fd, (command + "\n").encode())
        finally:
            os.close(fd)
        with (OUT / "commands.jsonl").open("a") as stream:
            stream.write(json.dumps(dict(at=now(), realm=n, command=command)) + "\n")

    def restore(n):
        assert conf(n).read_bytes() == traced[n], "World config changed externally; private backup retained"
        conf(n).write_bytes(original[n])
        pmon = cwd(n) / "pmon_total.json"
        if pmon_original[n]["exists"]:
            shutil.copy2(PRIVATE / f"{OUT.name}-realm{n}-pmon.json", pmon)
        elif pmon.exists():
            pmon.unlink()

    try:
        caffeine = subprocess.Popen(["caffeinate", "-ims"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        PB.write_bytes(pb_run)
        for n in REALMS:
            assert PB.read_bytes() == pb_run, "playerbots.conf changed externally"
            assert conf(n).read_bytes() == original[n]
            conf(n).write_bytes(traced[n])
            relay = subprocess.Popen(["python3", "-u", str(ROOT / "scripts/fifo_relay.py"),
                                      str(PRIVATE / f"{OUT.name}-realm{n}.fifo")], stdout=subprocess.PIPE)
            with (OUT / f"realm{n}/runtime.txt").open("wb") as runtime:
                server = subprocess.Popen([str(BINARY), "-c", str(conf(n))], cwd=cwd(n), stdin=relay.stdout,
                                          stdout=runtime, stderr=subprocess.STDOUT)
            relay.stdout.close()
            children[n] = (server, relay)
            save("owned-processes.json", dict(at=now(), caffeinate=caffeine.pid,
                                               realms={k: dict(worldserver=a.pid, relay=b.pid)
                                                       for k, (a, b) in children.items()}))
            for _ in range(150):
                assert server.poll() is None, f"Realm {n} server exited on startup"
                port = owners(str(44999 + n))
                if port:
                    assert port == [str(server.pid)], "Unexpected port owner"
                    break
                time.sleep(2)
            else:
                raise RuntimeError(f"Realm {n} startup timeout")
            assert int(query("SELECT COUNT(*) FROM raidtest_runs WHERE finished_at IS NULL", n)) == 0
            save(f"realm{n}/dispatch-reset-check.json", reset_budget(n, dungeon(n)[6]))
            SCENARIO = dungeon(n)[0]
            previous = int(query("SELECT COALESCE(MAX(id),0) FROM raidtest_runs", n))
            send(n, "raidtest status")
            send(n, "raidtest scenario show " + SCENARIO)
            send(n, "playerbots pmon toggle")
            send(n, "playerbots pmon reset")
            request = dict(at=now(), scenario=SCENARIO, attempts=1, previous_max_run_id=previous)
            save(f"realm{n}/request.json", request)
            send(n, "raidtest run " + SCENARIO + " --attempts 1")
            for _ in range(90):
                row = query("SELECT r.id,r.started_at,a.id FROM raidtest_runs r JOIN raidtest_attempts a "
                            f"ON a.run_id=r.id WHERE r.id>{previous} AND r.scenario_key='{SCENARIO}' "
                            "ORDER BY r.id DESC LIMIT 1", n).rstrip("\n")
                if row:
                    break
                assert server.poll() is None
                time.sleep(1)
            else:
                raise RuntimeError(f"Realm {n} request did not register; never redispatch")
            run_id, start, attempt_id = row.split("\t")
            runs.append(dict(realm=n, run=int(run_id), attempt=int(attempt_id), started_at=start,
                             scenario=SCENARIO,
                             react_conf_sha256=sha(PB), closed=False))
            save("runs.json", runs)
            print("QUEUED", json.dumps(runs[-1]), flush=True)
        assert PB.read_bytes() == pb_run, "playerbots.conf changed externally"
        PB.write_bytes(pb_original)
        last_report = 0
        while not all(r["closed"] for r in runs):
            for r in runs:
                if r["closed"]:
                    continue
                n, run_id, attempt = r["realm"], r["run"], r["attempt"]
                server, relay = children[n]
                row = query("SELECT r.id,r.finished_at,a.id,a.result,a.duration_ms,a.deaths,COALESCE(a.notes,'') "
                            "FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id "
                            f"WHERE r.id={run_id} AND a.id={attempt}", n).rstrip("\n")
                parts = row.split("\t", 6)
                assert len(parts) == 7, "Terminal query shape differs"
                if parts[1] == "NULL":
                    assert server.poll() is None, f"Realm {n} exited with an unfinished run"
                    continue
                r.update(closed=True, finished_at=parts[1], terminal_row=row)
                save(f"realm{n}/terminal.json", r)
                (OUT / f"realm{n}/terminal.tsv").write_text(row + "\n")
                save("runs.json", runs)
                send(n, "playerbots pmon stack")
                send(n, "playerbots pmon toggle")
                time.sleep(2)
                send(n, "server exit")
                server.wait(timeout=90)
                if relay.poll() is None:
                    relay.terminate()
                relay.wait(timeout=15)
                dest = OUT / f"realm{n}"
                # Server.log carries core diagnostics (LOG_ERROR "server"); the next start overwrites it.
                for name in ["Playerbots.log", "Server.log", "TribunalTaunt.log", "TribunalGaze.log",
                             "TribunalCleave.log", "KrystallusProbe.log"]:
                    path = cwd(n) / name
                    if path.exists() and path.stat().st_mtime >= began:
                        with path.open("rb") as src, gzip.open(dest / (path.stem + ".txt.gz"), "wb") as dst:
                            shutil.copyfileobj(src, dst)
                pmon = cwd(n) / "pmon_total.json"
                if pmon.exists():
                    shutil.copy2(pmon, dest / "pmon.json")
                events = query("SELECT rel_ms,event_type,source_guid,target_guid,spell_id,actor_entry,value,detail "
                               f"FROM raidtest_events WHERE attempt_id={attempt} ORDER BY rel_ms,id", n)
                with gzip.open(dest / "events.tsv.gz", "wt") as stream:
                    stream.write(events)
                roster_dir = dest / "rosters"
                roster_dir.mkdir(exist_ok=True)
                for path in (cwd(n) / "raidtest-rosters").glob(f"run-{run_id}-attempt-1-slot-*.tsv"):
                    shutil.copy2(path, roster_dir / path.name)
                restore(n)
                save(f"realm{n}/archived.json", dict(at=now(), restored=True, processes_exited=True))
                print("CLOSED", n, row, flush=True)
            if time.monotonic() - last_report >= 60:
                progress = []
                for r in runs:
                    if r["closed"]:
                        continue
                    latest = query("SELECT rel_ms,detail FROM raidtest_events "
                                   f"WHERE attempt_id={r['attempt']} AND detail LIKE 'route_progress:%' "
                                   "ORDER BY id DESC LIMIT 1", r["realm"]).strip()
                    progress.append(dict(realm=r["realm"], latest=latest))
                save("latest.json", dict(at=now(), runs=runs, progress=progress))
                print("PROGRESS", json.dumps(progress), flush=True)
                last_report = time.monotonic()
            if not all(r["closed"] for r in runs):
                time.sleep(10)
    except BaseException as exc:
        save("monitoring-error.json", dict(at=now(), reason=str(exc), live_runs_preserved=True))
        raise
    finally:
        if PB.read_bytes() == pb_run:
            PB.write_bytes(pb_original)
        for n, (server, relay) in children.items():
            if server.poll() is not None:
                if relay.poll() is None:
                    relay.terminate()
                    relay.wait(timeout=15)
                if conf(n).read_bytes() == traced[n]:
                    restore(n)
        if caffeine and all(server.poll() is not None for server, _ in children.values()):
            caffeine.terminate()
            caffeine.wait(timeout=15)
    assert len(runs) == len(REALMS) and all(r["closed"] for r in runs)
    assert all(sha(ROOT / p) == h for p, h in expected.items()), "Inputs drifted"
    counts = unfinished()
    assert not any(counts.values()) and not owners()
    assert all(p.poll() is not None for pair in children.values() for p in pair)
    assert all((not (cwd(n) / "pmon_total.json").exists() if not pmon_original[n]["exists"]
                else sha(cwd(n) / "pmon_total.json") == pmon_original[n]["sha256"]) for n in REALMS)
    save("closure.json", dict(at=now(), unfinished=counts, listeners=[], configs_restored=True,
                               pmon_restored=True, frozen_inputs_unchanged=len(expected),
                               owned_processes_absent=True, dispatched_runs=len(runs)))
    print("ALL CLOSED", flush=True)


if __name__ == "__main__":
    saved = Path.home() / ".config/wow335/mysql-ro.cnf"
    if (PRIVATE / "mysql-ro.cnf").exists() or not saved.exists():
        main()
    else:
        with tempfile.TemporaryDirectory(dir="/private/tmp", prefix="wow335-ro-") as tmp:
            os.environ["WOW335_MYSQL_RO_DEFAULTS"] = shutil.copy(saved, tmp)
            main()
