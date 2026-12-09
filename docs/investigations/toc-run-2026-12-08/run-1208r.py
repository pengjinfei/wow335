"""Heroic Trial of the Champion full run, first batch (2026-12-08): route 650-trial-of-the-champion (entrance, then the
herald's three stages, each click held by until=<progress>), scenario heroic-toc5-run-h5g (KillOnBossState 2).
Binary ws-toc-1208a = playerbots main 044f3192 plus one change in DungeonRunAdvanceAction: a route gossip option is
clicked only when its DB conditions hold for the leader (the herald offers the joust only to a mounted player).
toc-1208d: ws-toc-1208d = ws-toc-1208c (raidtest roster fix, now committed d954ae2) plus one shared-layer change in
playerbots: a party member taking at least double damage (aura 87, the Black Knight's Marked For Death) below almost
full health is healed by its health divided by that factor - both the target pick and the party-member health
triggers. toc-1208b lost four marked ranged in phase 3. And DungeonRunAdvanceAction does not run while the bot is
charmed (toc-1208c realm 4: the mind-controlled leader took the east soldiers for cleared). Realms 1-8.
toc-1208e: ws-toc-1208e = playerbots b2a9b11b (both 1208d changes committed) plus one shared-layer change:
PlayerbotAI::HasFight - a healer in combat counts a group member within 2x heal distance on a threat list as a fight,
so engine-sync and drop target keep it in the combat engine when it sees no attacker (Blast Wave knocks it behind the
arena's north line-of-sight wall, 5 yd from the herald; 1208d realm 6: 23 s in the non-combat engine, 0 heals).
toc-1208f: ws-toc-1208f = ws-toc-1208e plus one shared-layer change in ConserveManaStrategy.cpp: the healer save-mana
multiplier judges by effective health (the mark) and lets any heal through to a non-tank below low health, as it
already did for a tank (1208e realms 1 and 4: Flash Heal on a marked member blocked at 55% mana, both died).
toc-1208g: ws-toc-1208g = ws-toc-1208f plus one Trial of the Champion change in TOCActions.cpp: a mounted rider casts
Defend before the charge cycle once below 2 stacks (with Charge ready the cycle only approached, charged or fled, and
mounts were lost after sitting on 0-1 stacks with Defend ready; joust-defend.patch).
toc-1208h: ws-toc-1208h = ws-toc-1208g plus one Trial of the Champion change: Marked For Death gets defensives - the
marked mage Ice Block, the marked rogue Cloak of Shadows, and the priest Pain Suppression on the marked member (the
generic "protect party member" wants a melee attacker and raw health under 30%). 1208g: 2 of 18 marked windows died.
toc-1208i: ws-toc-1208i = ws-toc-1208h plus one Trial of the Champion change: during Paletress's Memory phase the
healer Penances the lowest non-tank below almost-full health (priority 14, above Prayer of Mending/Renew, below every
medium/low/critical heal). 1208h: 2 of 3 Paletress fights had deaths, from back-to-back Holy Smite spikes.
toc-1208j: ws-toc-1208j = ws-toc-1208h (1208i's top-up reverted: Penance on non-tanks 3-5 -> 5-6, non-tank health in
the Memory phase unchanged, 2 of 4 Paletress fights still had deaths) plus one Trial of the Champion change: Heroism /
Bloodlust only during Paletress's Memory phase or on the Black Knight (it went on argent trash at ~330 s).
toc-1208k: ws-toc-1208k = ws-toc-1208j plus one Trial of the Champion change: the paladin covers a Marked For Death
member left unprotected 1.5 s into the mark (no Pain Suppression/Ice Block/Cloak) with Hand of Sacrifice, falling back
to Divine Sacrifice. 1208j: 8/8, 2 deaths, both a second mark on a member after Pain Suppression was used.
toc-1208l: ws-toc-1208l = ws-toc-1208k plus one Trial of the Champion change: non-tanks step out of the warrior
champion's Bladestorm (8 yd) to 11 yd. 1208k: 8/8, 1 death (rogue, champion fight); Bladestorm is the largest champion
damage on non-tanks (rogue 20.6k per fight on average).
toc-1208m: ws-toc-1208m = ws-toc-1208l plus one Trial of the Champion change: in the grand-champion ground fight
ranged and the healer stand 28 yd from the champions (towards the arena centre) whenever one is within 20 yd. 1208l:
8/8, 1 death (mage, champion fight); ranged fought 3-7 yd from the champions against the north wall.
toc-1208o: ws-toc-1208o = ws-toc-1208m plus one Trial of the Champion change: the healer keeps 32+ yd from Paletress
(moves to 34 yd), out of Holy Fire's 30 yd. 1208m 8/8 0 deaths; 1208n (same binary) 8/8, 1 death: the priest, 19k in
2.6 s (two Holy Fires, two Smites) at 24 yd from Paletress.
toc-1208r: ws-toc-1208r = ws-toc-1208q plus one fix to the 1208o healer range move: when straight back from Paletress
leaves the arena, go to the nearer rim point still 34 yd from her, and fail the move (so heals run) when no farther
spot exists. 1208q 8/8, 0 lost mounts, 2 deaths: rogues in the Memory phase; in realm 8 the priest re-ran the range
move in place for 10 s instead of healing."""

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
import time
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
ROOT = next(p for p in BASE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
EVIDENCE = ROOT / "docs/investigations/hos-tribunal-taunt-targets-2026-11-06/evidence"
HELPERS = runpy.run_path(str(EVIDENCE / "tribunal-healer-smash-2026-11-12/run_checkpoint.py"))
query, unfinished, sha = (HELPERS[name] for name in ("query", "unfinished", "sha"))
# key: scenario, map, route, PreparationX marker, KillOnBossState, preflight and dispatch reset budgets (s)
DUNGEONS = dict(
    hos=("heroic-hos-run-h5g", 599, "599-halls-of-stone.route", "1153.24", 3, 4500, 4200),
    ak=("heroic-ak-run-h5g", 619, "619-ahnkahet.route", "333.4", 3, 7200, 6900),
    hol=("heroic-hol-run-h5g", 602, "602-halls-of-lightning.route", "1331.5", 2, 7200, 6900),
    nexus=("heroic-nexus-run-h5g", 576, "576-the-nexus.route", "145.9", 3, 5400, 5100),
)
DUNGEONS["toc"] = ("heroic-toc5-run-h5g", 650, "650-trial-of-the-champion.route", "805.2", 2, 4500, 4200)
DUNGEONS["cos"] = ("heroic-cos-run-h5g", 595, "595-culling-of-stratholme.route", "2045.0", None, 4500, 4300)
KEY = sys.argv[sys.argv.index("--dungeon") + 1]
SCENARIO, MAP, ROUTE_NAME, PREP_X, KILL_STATE, PRE_BUDGET, DISPATCH_BUDGET = DUNGEONS[KEY]
OUT = BASE / f"{KEY}-1208r"
OUT.mkdir(exist_ok=True)
REALMS = [int(n) for n in sys.argv[sys.argv.index("--realms") + 1].split(",")]
assert REALMS and set(REALMS) <= set(range(1, 9))
BINARY = CORE / "var/bin/ws-toc-1208r"
BINARY_SHA = "e496ea8be44089982cfc326d16ccecd5b93d731c7f4cca50eecef7df197d3e6a"
HEADS = dict(core="c2af4a378", playerbots="b2a9b11b", raidtest="d954ae2")  # c2af4a378 changes only worldserver.conf.dist
# The playerbots source the binary was built from: HEAD plus this working-tree diff.
PLAYERBOTS_DIFF_SHA = "3bfdb52ef360a8d8c06b040beb356e67a94495fddc70b899ef380ec9add830ae"
PLAYERBOTS_DIFF_FILES = {"src/Ai/Base/Actions/ChooseTargetActions.cpp", "src/Ai/Base/Strategy/ConserveManaStrategy.cpp",
                         "src/Ai/Dungeon/TOC/TOCActions.cpp", "src/Ai/Dungeon/TOC/TOCActions.h",
                         "src/Ai/Dungeon/TOC/TOCActionContext.h", "src/Ai/Dungeon/TOC/TOCStrategy.cpp",
                         "src/Ai/Dungeon/TOC/TOCMultipliers.cpp", "src/Ai/Dungeon/TOC/TOCMultipliers.h",
                         "src/Ai/Dungeon/TOC/TOCTriggerContext.h", "src/Ai/Dungeon/TOC/TOCTriggers.cpp",
                         "src/Ai/Dungeon/TOC/TOCTriggers.h",
                         "src/Bot/PlayerbotAI.cpp", "src/Bot/PlayerbotAI.h"}
RAIDTEST_DIFF_FILES = set()
ROUTE = CORE / "modules/mod-playerbots/data/dungeon-routes" / ROUTE_NAME
PB = CORE / "env/dist/etc/modules/playerbots.conf"
PRIVATE = Path(json.loads((BASE / "before-state.json").read_text())["private_directory"])
assert PRIVATE.parent == Path("/private/tmp") and PRIVATE.name.startswith("toc-ro-")
os.environ["WOW335_MYSQL_RO_DEFAULTS"] = str(PRIVATE / "mysql-ro.cnf")


def now():
    return datetime.datetime.now(ZoneInfo("Asia/Shanghai")).isoformat()


def save(name, value):
    dest = OUT / name
    tmp = dest.with_suffix(".swap")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(dest)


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
        assert tracked == {"playerbots": PLAYERBOTS_DIFF_FILES, "raidtest": RAIDTEST_DIFF_FILES}.get(name, set()), (name, tracked)
        diff = subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=path)
        (OUT / f"{name}-full.diff").write_bytes(diff)
        result[name]["diff_sha256"] = hashlib.sha256(diff).hexdigest()
        if name == "playerbots":
            assert result[name]["diff_sha256"] == PLAYERBOTS_DIFF_SHA, "playerbots source differs from the binary's"
    return result


def reset_budget(realm, minimum, allow_stale=False):
    row = query("SELECT resettime,UNIX_TIMESTAMP(),FROM_UNIXTIME(resettime),NOW() "
                f"FROM instance_reset WHERE mapid={MAP} AND difficulty=1", realm).strip().split("\t")
    assert len(row) == 4, "Reset query shape differs"
    remaining = int(row[0])-int(row[1])
    assert remaining >= minimum or (allow_stale and remaining <= 0), "Insufficient reset budget; no dispatch"
    return dict(realm=realm, row=row, remaining_seconds=int(row[0])-int(row[1]), required_seconds=minimum)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--dungeon", choices=("toc",), required=True)
    parser.add_argument("--realms", required=True)  # read above into REALMS; the other calls own the other realms
    args = parser.parse_args()
    expected = {str(ROUTE.relative_to(ROOT)): sha(ROUTE)}
    for n in REALMS:
        expected[str((conf(n).parent / "modules/playerbots.conf").relative_to(ROOT))] = sha(conf(n).parent / "modules/playerbots.conf")
    assert sha(BINARY) == BINARY_SHA
    scenarios = {}
    for n in REALMS:
        scene = conf(n).parent / f"modules/mod-raidtest-scenario-{SCENARIO}.conf"
        text = scene.read_text()
        assert f"PreparationX = {PREP_X}" in text and "DungeonDifficulty = heroic" in text
        assert "FixtureDespawnSpawns" not in text and "FixtureBossStates" not in text
        assert "heroic5gear-n5talents-v2" in text and ("KillOnInstanceData = 0:11" if KEY == "cos" else f"KillOnBossState = {KILL_STATE}") in text
        scenarios[str(scene.relative_to(ROOT))] = sha(scene)
        assert re.search(r"^Playerbots.PerfMonEnabled\s*=\s*0\s*$",
                         (conf(n).parent / "modules/playerbots.conf").read_text(), re.M)
    assert len(set(scenarios.values())) == 1
    assert all((conf(n).parent / "modules/playerbots.conf").resolve() == PB.resolve() for n in REALMS)
    assert re.search(rb"^Playerbots.CombatReactDelayWithoutMaster = 100$", PB.read_bytes(), re.M)
    assert re.search(rb"^Playerbots.DynamicReactDelay = 0$", PB.read_bytes(), re.M)
    expected.update(scenarios)
    assert not any(owners(str(44999 + n)) for n in REALMS), "An existing realm owns a port"
    counts = {n: c for n, c in unfinished().items() if n in REALMS}
    assert len(counts) == len(REALMS) and not any(counts.values()), counts
    account = query("SELECT CURRENT_USER()").strip()
    assert account == "codex_ro@127.0.0.1"
    # A reset time already past is stale (no server ran across it); startup rolls it forward and the per-dispatch
    # check below (>=4200 s) still guards each slot.
    reset_checks = {n: reset_budget(n, PRE_BUDGET, allow_stale=True) for n in REALMS}
    save("initial-reset-checks.json", reset_checks)
    repos = repository_state()
    save("preflight.json", dict(at=now(), frozen_inputs=len(expected), unfinished=counts, listeners=[],
                                read_only_database_account=account, repositories=repos,
                                binary_sha256=sha(BINARY), scenario_sha256=scenarios))
    print(f"PREFLIGHT PASSED: {KEY} on realms {list(REALMS)}, inputs frozen, databases idle, entry slots free", flush=True)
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
    save("inputs.json", dict(at=now(), scenario=SCENARIO, sha256=expected, binary=str(BINARY.relative_to(ROOT)),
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
        pass  # pb_run is pb_original; side-by-side calls must not rewrite the shared file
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
            save(f"realm{n}/dispatch-reset-check.json", reset_budget(n, DISPATCH_BUDGET))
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
                # A roster that failed to build (toc-1208a realm 4): never redispatch; shut the slot down and go on.
                save(f"realm{n}/not-registered.json", dict(at=now(), previous_max_run_id=previous))
                send(n, "server exit")
                server.wait(timeout=90)
                if relay.poll() is None:
                    relay.terminate()
                relay.wait(timeout=15)
                restore(n)
                print("NOT REGISTERED", n, flush=True)
                continue
            run_id, start, attempt_id = row.split("\t")
            runs.append(dict(realm=n, run=int(run_id), attempt=int(attempt_id), started_at=start,
                             scenario=SCENARIO,
                             react_conf_sha256=sha(PB), closed=False))
            save("runs.json", runs)
            print("QUEUED", json.dumps(runs[-1]), flush=True)
        assert PB.read_bytes() == pb_run, "playerbots.conf changed externally"
        pass  # unchanged, see above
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
                for name in ["Playerbots.log", "TribunalTaunt.log", "TribunalGaze.log", "TribunalCleave.log",
                             "KrystallusProbe.log"]:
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
            pass  # unchanged, see above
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
    assert runs and all(r["closed"] for r in runs)
    assert all(sha(ROOT / p) == h for p, h in expected.items()), "Inputs drifted"
    counts = {n: c for n, c in unfinished().items() if n in REALMS}  # the side-by-side calls may still run
    assert not any(counts.values()) and not any(owners(str(44999 + n)) for n in REALMS)
    assert all(p.poll() is not None for pair in children.values() for p in pair)
    assert all((not (cwd(n) / "pmon_total.json").exists() if not pmon_original[n]["exists"]
                else sha(cwd(n) / "pmon_total.json") == pmon_original[n]["sha256"]) for n in REALMS)
    save("closure.json", dict(at=now(), unfinished=counts, listeners=[], configs_restored=True,
                               pmon_restored=True, frozen_inputs_unchanged=len(expected),
                               owned_processes_absent=True, dispatched_runs=len(runs)))
    print("ALL CLOSED", flush=True)


if __name__ == "__main__":
    main()
