"""Take over monitoring of toc-1208a realms 1-3 after run.py stopped at realm 4's roster failure (the servers kept
running, as designed). Same closing steps as run.py: wait for the terminal row, pmon, server exit, archive, restore."""
import gzip, hashlib, json, os, runpy, shutil, subprocess, sys, time
sys.argv = ["run.py", "--dungeon", "toc", "--realms", "1,2,3"]
G = runpy.run_path(str(os.path.join(os.path.dirname(os.path.abspath(__file__)), "run.py")), run_name="run")
query, save, now, conf, cwd, OUT, PRIVATE = (G[k] for k in ("query", "save", "now", "conf", "cwd", "OUT", "PRIVATE"))
inputs = json.loads((OUT / "inputs.json").read_text())
procs = json.loads((OUT / "owned-processes.json").read_text())["realms"]
runs = [r for r in json.loads((OUT / "runs.json").read_text()) if r["realm"] in (1, 2, 3)]
logger = (OUT / "logger.txt").read_bytes()
began = time.time() - 3600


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
        stream.write(json.dumps(dict(at=now(), realm=n, command=command)) + "\n")


last = 0
while not all(r["closed"] for r in runs):
    for r in runs:
        if r["closed"]:
            continue
        n, run_id, attempt = r["realm"], r["run"], r["attempt"]
        ws, relay = procs[str(n)]["worldserver"], procs[str(n)]["relay"]
        row = query("SELECT r.id,r.finished_at,a.id,a.result,a.duration_ms,a.deaths,COALESCE(a.notes,'') "
                    "FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id "
                    f"WHERE r.id={run_id} AND a.id={attempt}", n).rstrip("\n")
        parts = row.split("\t", 6)
        assert len(parts) == 7
        if parts[1] == "NULL":
            assert alive(ws), f"Realm {n} exited with an unfinished run"
            continue
        r.update(closed=True, finished_at=parts[1], terminal_row=row)
        save(f"realm{n}/terminal.json", r)
        (OUT / f"realm{n}/terminal.tsv").write_text(row + "\n")
        send(n, "playerbots pmon stack")
        send(n, "playerbots pmon toggle")
        time.sleep(2)
        send(n, "server exit")
        for _ in range(45):
            if not alive(ws):
                break
            time.sleep(2)
        assert not alive(ws)
        if alive(relay):
            os.kill(relay, 15)
        dest = OUT / f"realm{n}"
        path = cwd(n) / "Playerbots.log"
        if path.exists():
            with path.open("rb") as src, gzip.open(dest / "Playerbots.txt.gz", "wb") as dst:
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
        for p in (cwd(n) / "raidtest-rosters").glob(f"run-{run_id}-attempt-1-slot-*.tsv"):
            shutil.copy2(p, roster_dir / p.name)
        original = (PRIVATE / f"{OUT.name}-realm{n}.conf").read_bytes()
        assert conf(n).read_bytes() == original + b"\n" + logger
        conf(n).write_bytes(original)
        po = inputs["original_pmon"][str(n)]
        if po["exists"]:
            shutil.copy2(PRIVATE / f"{OUT.name}-realm{n}-pmon.json", pmon)
        elif pmon.exists():
            pmon.unlink()
        save(f"realm{n}/archived.json", dict(at=now(), restored=True, processes_exited=True, by="resume.py"))
        print("CLOSED", n, row, flush=True)
    if time.monotonic() - last >= 60:
        progress = [dict(realm=r["realm"], latest=query(
            "SELECT rel_ms,detail FROM raidtest_events "
            f"WHERE attempt_id={r['attempt']} AND detail LIKE 'route_progress:%' ORDER BY id DESC LIMIT 1",
            r["realm"]).strip()) for r in runs if not r["closed"]]
        print("PROGRESS", json.dumps(progress), flush=True)
        last = time.monotonic()
    time.sleep(10)
print("ALL CLOSED", flush=True)
