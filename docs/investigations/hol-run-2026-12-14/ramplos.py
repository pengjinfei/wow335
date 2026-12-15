"""Two-pass .raidtest los on an idle realm for the slag-pit ramp (Steam Blast fight spots).
Floors are probed from 3 yd above each route node (the two ramp legs may overlap in height).
Usage: ramplos.py [realm]"""
import re, sys, time, itertools
from pathlib import Path
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
LOG = Path(f"/tmp/wow335-worldserver-realm{N}.log")
FIFO = f"/tmp/ac_world_fifo{N}" if N > 1 else "/tmp/ac_world_fifo"
SPOTS = {"549": (1340.7, -212.4, 30.0), "567": (1340.8, -228.4, 38.7), "583": (1348.6, -226.0, 39.6),
         "H627": (1348.5, -221.0, 41.7), "602": (1349.2, -210.0, 48.8), "619": (1349.8, -194.0, 52.7),
         "532": (1340.5, -196.4, 23.9)}
PAIRS = [("549", "567"), ("549", "602"), ("567", "602"), ("583", "602"), ("H627", "602"), ("532", "567"),
         ("549", "619"), ("583", "619"), ("567", "619"), ("532", "602")]

def ask(a, b, za, zb):
    mark = LOG.stat().st_size
    with open(FIFO, "w") as f:
        f.write(f"raidtest los 602 {a[0]} {a[1]} {za} {b[0]} {b[1]} {zb}\n")
    for _ in range(40):
        time.sleep(0.25)
        text = LOG.open("rb").read()[mark:].decode(errors="replace")
        lines = [l for l in text.splitlines() if "los map=602" in l]
        if lines:
            return lines[-1]
    return text[-300:]

floors = {}
for name, p in SPOTS.items():
    t = ask(p, p, p[2] + 3, p[2] + 3)
    m = re.search(r"vmap_floor_from=(-?[\d.]+)", t)
    floors[name] = float(m.group(1)) if m else None
print("floors", floors)
for a, b in PAIRS:
    t = ask(SPOTS[a], SPOTS[b], floors[a], floors[b])
    m = re.search(r"los=\w+", t)
    print(a, "->", b, m.group(0) if m else t[-200:])
