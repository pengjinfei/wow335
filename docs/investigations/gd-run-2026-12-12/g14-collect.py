"""Close g14 realms 1-7 after run.py died (22:28: I restarted realm 8 for a LOS probe while the batch was using it).

The servers, relays and FIFOs of realms 1-7 were left running by run.py's finally block; this script repeats
run.py's per-realm close (terminal row, pmon, server exit, logs, events, rosters, config and pmon restore) from the
private backups run.py wrote. Realm 8 (run 2630) was killed mid-run and is not part of g14.
"""
import gzip, json, os, shutil, subprocess, sys, time
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[2]
CORE = ROOT / "azerothcore-wotlk"
OUT = BASE / "g14"
PRIVATE = Path("/private/tmp/gd-ro-XiIetcI5")
RO = PRIVATE / "mysql-ro.cnf"
REALMS = [1, 2, 3, 4, 5, 6, 7]
began = (OUT / "inputs.json").stat().st_mtime


def conf(n):
    return (CORE / "env/dist/etc" / (f"realm{n}" if n > 1 else "")) / "worldserver.conf"


def cwd(n):
    return CORE / f"var/realm{n}" if n > 1 else CORE


os.environ["WOW335_MYSQL_RO_DEFAULTS"] = str(RO)
import runpy
query = runpy.run_path(str(ROOT / "docs/investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/"
                           "tribunal-healer-smash-2026-11-12/run_checkpoint.py"))["query"]  # same helper as run.py


def send(n, command):
    fd = os.open(PRIVATE / f"g14-realm{n}.fifo", os.O_WRONLY | os.O_NONBLOCK)
    try:
        os.write(fd, (command + "\n").encode())
    finally:
        os.close(fd)
    with (OUT / "commands.jsonl").open("a") as stream:
        stream.write(json.dumps(dict(at=time.strftime("%F %T"), realm=n, command=command, by="g14-collect")) + "\n")


def listener(n):
    out = subprocess.run(["lsof", "-t", "-nP", f"-iTCP:{45000 + n - 1}", "-sTCP:LISTEN"],
                         capture_output=True, text=True).stdout.split()
    return int(out[0]) if out else None


def gone(pid):
    try:
        os.kill(pid, 0)
        return False
    except ProcessLookupError:
        return True


assert conf(1).exists() and all((PRIVATE / f"g14-realm{n}.conf").exists() for n in REALMS)
runs = {r["realm"]: r for r in json.loads((OUT / "runs.json").read_text())}
open_realms = [n for n in REALMS if not runs[n]["closed"]]
while open_realms:
    for n in list(open_realms):
        r = runs[n]
        row = query("SELECT r.id,r.finished_at,a.id,a.result,a.duration_ms,a.deaths,COALESCE(a.notes,'') "
                    "FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id "
                    f"WHERE r.id={r['run']} AND a.id={r['attempt']}", n).rstrip("\n")
        parts = row.split("\t", 6)
        assert len(parts) == 7
        if parts[1] == "NULL":
            assert listener(n), f"realm {n} has no listener with an unfinished run"
            continue
        pid = listener(n)
        r.update(closed=True, finished_at=parts[1], terminal_row=row, closed_by="g14-collect.py")
        dest = OUT / f"realm{n}"
        (dest / "terminal.json").write_text(json.dumps(r, indent=2))
        (dest / "terminal.tsv").write_text(row + "\n")
        (OUT / "runs.json").write_text(json.dumps(list(runs.values()), indent=2))
        send(n, "playerbots pmon stack")
        send(n, "playerbots pmon toggle")
        time.sleep(2)
        send(n, "server exit")
        for _ in range(90):
            if pid is None or gone(pid):
                break
            time.sleep(1)
        assert pid is None or gone(pid), f"realm {n} server {pid} did not exit"
        for name in ["Playerbots.log", "Server.log"]:
            path = cwd(n) / name
            if path.exists() and path.stat().st_mtime >= began:
                with path.open("rb") as src, gzip.open(dest / (path.stem + ".txt.gz"), "wb") as dst:
                    shutil.copyfileobj(src, dst)
        pmon = cwd(n) / "pmon_total.json"
        if pmon.exists():
            shutil.copy2(pmon, dest / "pmon.json")
        events = query("SELECT rel_ms,event_type,source_guid,target_guid,spell_id,actor_entry,value,detail "
                       f"FROM raidtest_events WHERE attempt_id={r['attempt']} ORDER BY rel_ms,id", n)
        with gzip.open(dest / "events.tsv.gz", "wt") as stream:
            stream.write(events)
        roster_dir = dest / "rosters"
        roster_dir.mkdir(exist_ok=True)
        for path in (cwd(n) / "raidtest-rosters").glob(f"run-{r['run']}-attempt-1-slot-*.tsv"):
            shutil.copy2(path, roster_dir / path.name)
        conf(n).write_bytes((PRIVATE / f"g14-realm{n}.conf").read_bytes())
        backup_pmon = PRIVATE / f"g14-realm{n}-pmon.json"
        if backup_pmon.exists():
            shutil.copy2(backup_pmon, pmon)
        elif pmon.exists():
            pmon.unlink()
        (dest / "archived.json").write_text(json.dumps(dict(at=time.strftime("%F %T"), restored=True,
                                                            by="g14-collect.py")))
        print("CLOSED", n, row, flush=True)
        open_realms.remove(n)
    if open_realms:
        time.sleep(10)
print("ALL CLOSED (realms 1-7; realm 8 killed by me, excluded)", flush=True)
