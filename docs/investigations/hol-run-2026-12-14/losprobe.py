"""Two-pass .raidtest los on an idle realm (default 8): floors first, then sight from each spot at its own floor.
Usage: losprobe.py [realm]  - writes to the realm FIFO and reads its Server.log."""
import re, subprocess, sys, time
from pathlib import Path
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
CORE = Path.home() / "IdeaProjects/github/wow335/azerothcore-wotlk"
LOG = Path(f"/tmp/wow335-worldserver-realm{N}.log")  # restart_realm.sh: the console (stdout) log
FIFO = f"/tmp/ac_world_fifo{N}" if N > 1 else "/tmp/ac_world_fifo"
SPOTS = dict(F=(1056.5, 21.0), RM=(1050.0, 21.0), RT=(1043.5, 15.0))
PATROL = [(1067.0, 12.6), (1072.5, 10.8), (1080.0, 8.2), (1087.0, 12.0), (1094.5, 16.6), (1099.0, 19.6)]

def ask(a, b, za, zb):
    mark = LOG.stat().st_size
    with open(FIFO, "w") as f:
        f.write(f"raidtest los 602 {a[0]} {a[1]} {za} {b[0]} {b[1]} {zb}\n")
    for _ in range(40):
        time.sleep(0.25)
        with open(LOG, "rb") as f:
            f.seek(mark)
            text = f.read().decode(errors="replace")
        lines = [l for l in text.splitlines() if "los map=602" in l]
        if lines:
            return lines[-1]
    return text

floors = {}
for name, p in list(SPOTS.items()) + [(f"P{i}", p) for i, p in enumerate(PATROL)]:
    t = ask(p, p, 70, 70)
    m = re.search(r"vmap_floor_from=(-?[\d.]+)", t)
    floors[name] = float(m.group(1)) if m else None
print("floors", floors)
for s, sp in SPOTS.items():
    for i, pp in enumerate(PATROL):
        t = ask(sp, pp, floors[s], floors[f"P{i}"])
        print(s, f"P{i}", pp, re.search(r"los=\w+", t).group(0) if re.search(r"los=\w+", t) else t[-200:])
t = ask(SPOTS["RT"], SPOTS["F"], floors["RT"], floors["F"])
print("RT->F", re.search(r"los=\w+", t).group(0) if re.search(r"los=\w+", t) else t[-200:])
