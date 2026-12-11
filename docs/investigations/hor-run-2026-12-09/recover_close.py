"""Close a batch whose run.py controller died mid-monitoring (servers still up): the same per-realm close steps as
run.py (wait for finished_at, pmon, server exit, archive logs/events/rosters, restore world config and pmon), using
the pids in owned-processes.json and the private config backups. Usage: python3 recover_close.py --dungeon K --batch B"""
import sys, json, os, time, gzip, shutil, hashlib, signal
sys.argv += ["--run"]
import runpy
G = runpy.run_path(str(__import__("pathlib").Path(__file__).with_name("run.py")), run_name="not_main")
OUT, PRIVATE, query, save, now, conf, cwd, sha = (G[k] for k in
    ("OUT", "PRIVATE", "query", "save", "now", "conf", "cwd", "sha"))
procs = json.loads((OUT / "owned-processes.json").read_text())
runs = json.loads((OUT / "runs.json").read_text())
inputs = json.loads((OUT / "inputs.json").read_text())
logger = (OUT / "logger.txt").read_bytes()
began = os.path.getmtime(OUT / "inputs.json")

def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False

def send(n, command):
    fd = os.open(PRIVATE / f"{OUT.name}-realm{n}.fifo", os.O_WRONLY | os.O_NONBLOCK)
    try:
        os.write(fd, (command + "\n").encode())
    finally:
        os.close(fd)
    with (OUT / "commands.jsonl").open("a") as stream:
        stream.write(json.dumps(dict(at=now(), realm=n, command=command, by="recover_close")) + "\n")

while not all(r["closed"] for r in runs):
    for r in runs:
        if r["closed"]:
            continue
        n, run_id, attempt = r["realm"], r["run"], r["attempt"]
        p = procs["realms"][str(n)]
        row = query("SELECT r.id,r.finished_at,a.id,a.result,a.duration_ms,a.deaths,COALESCE(a.notes,'') "
                    "FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id "
                    f"WHERE r.id={run_id} AND a.id={attempt}", n).rstrip("\n")
        parts = row.split("\t", 6)
        assert len(parts) == 7
        if parts[1] == "NULL":
            assert alive(p["worldserver"]), f"Realm {n} exited with an unfinished run"
            continue
        r.update(closed=True, finished_at=parts[1], terminal_row=row, closed_by="recover_close")
        save(f"realm{n}/terminal.json", r)
        (OUT / f"realm{n}/terminal.tsv").write_text(row + "\n")
        save("runs.json", runs)
        send(n, "playerbots pmon stack")
        send(n, "playerbots pmon toggle")
        time.sleep(2)
        send(n, "server exit")
        for _ in range(90):
            if not alive(p["worldserver"]):
                break
            time.sleep(1)
        assert not alive(p["worldserver"]), f"Realm {n} did not exit"
        if alive(p["relay"]):
            os.kill(p["relay"], signal.SIGTERM)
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
        original = (PRIVATE / f"{OUT.name}-realm{n}.conf").read_bytes()
        assert conf(n).read_bytes() == original + b"\n" + logger, "World config changed externally"
        conf(n).write_bytes(original)
        po = inputs["original_pmon"][str(n)]
        if po["exists"]:
            shutil.copy2(PRIVATE / f"{OUT.name}-realm{n}-pmon.json", pmon)
        elif pmon.exists():
            pmon.unlink()
        save(f"realm{n}/archived.json", dict(at=now(), restored=True, processes_exited=True, by="recover_close"))
        print("CLOSED", n, row, flush=True)
    if not all(r["closed"] for r in runs):
        time.sleep(10)
if alive(procs["caffeinate"]):
    os.kill(procs["caffeinate"], signal.SIGTERM)
save("closure.json", dict(at=now(), by="recover_close", dispatched_runs=len(runs)))
print("ALL CLOSED", flush=True)
