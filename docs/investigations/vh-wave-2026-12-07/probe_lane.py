#!/usr/bin/env python3
"""Probe one worldserver lane's console while it runs, then stop it cleanly.

    python3 probe_lane.py <lane> [--seconds 90]

Starts the lane's worldserver with a trace config (this config is also what the batch needs), answers every
console prompt with `raidtest status`, keeps the whole console output in evidence dir, and at the end sends one
`server exit`. Run it on a separate lane from any batch so it cannot disturb a run.
"""
import os
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = next(p for p in BASE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
DIST = CORE / "env/dist"
BINARY = CORE / "var/build/obj/src/server/apps/worldserver"
LOG_BLOCK = b"\nLogger.raidtest=Debug,Console\nAppender.Console=1,4,0,\"1 9 3 6 5 8\"\n"
lane = int(sys.argv[1])
seconds = int(sys.argv[sys.argv.index("--seconds") + 1]) if "--seconds" in sys.argv else 90
conf_src = DIST / "etc" / (f"realm{lane}/worldserver.conf" if lane > 1 else "worldserver.conf")
run_conf = DIST / "etc" / f"worldserver-probe-l{lane}.conf"
run_conf.write_bytes(conf_src.read_bytes() + LOG_BLOCK)
fifo = Path(f"/private/tmp/probe-l{lane}.fifo")
if fifo.exists():
    fifo.unlink()
os.mkfifo(fifo, 0o600)
out = BASE / "probe" / f"lane{lane}"
out.mkdir(parents=True, exist_ok=True)
runtime = (out / "runtime.txt").open("wb")
relay = subprocess.Popen(["python3", "-u", str(ROOT / "scripts/fifo_relay.py"), str(fifo)], stdout=subprocess.PIPE)
server = subprocess.Popen([str(BINARY), "-c", str(run_conf)], cwd=CORE if lane == 1 else CORE / "var" / f"realm{lane}",
                          stdin=relay.stdout, stdout=runtime, stderr=subprocess.STDOUT)
relay.stdout.close()
(out / "owned-processes.json").write_text(str(dict(worldserver=server.pid, relay=relay.pid)) + "\n")
began = time.time()
try:
    def send(cmd):
        fd = os.open(fifo, os.O_WRONLY | os.O_NONBLOCK)
        try:
            os.write(fd, (cmd + "\n").encode())
        finally:
            os.close(fd)
        with (out / "commands.jsonl").open("a") as s:
            s.write(f"t={time.time()-began:.1f} {cmd}\n")
    port = 45000 + lane - 1
    seen_ready = False
    while time.time() - began < 600:
        assert server.poll() is None, "server exited: see runtime.txt"
        tail = Path(out / "runtime.txt").read_bytes()[-40000:]
        if not seen_ready and b"(worldserver-daemon) ready" in tail:
            seen_ready = True
            print("ready", flush=True)
            send("raidtest status")
        elif seen_ready and time.time() - began > seconds:
            break
        time.sleep(2)
    send("server exit")
    server.wait(timeout=180)
finally:
    runtime.close()
    try:
        if server.poll() is None:
            server.terminate()
    except Exception:
        pass
    for _ in range(60):
        if relay.poll() is not None:
            break
        time.sleep(1)
    if relay.poll() is None:
        relay.terminate()
    fifo.unlink(missing_ok=True)
    print("stopped", flush=True)
