"""Two-pass .raidtest los on an idle realm for HoL 324, 627, 700.
Floors are probed from 3 yd above each route node (the two ramp legs may overlap in height).
Usage: probe.py [realm]"""
import re, sys, time, itertools
from pathlib import Path
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
LOG = Path(f"/tmp/wow335-worldserver-realm{N}.log")
FIFO = f"/tmp/ac_world_fifo{N}" if N > 1 else "/tmp/ac_world_fifo"
SPOTS = dict(hold=(1354,-160,52), south=(1354,-164,52), fight=(1340,-142,53), near=(1342,-142,53),
             pull=(1340.7,-127.6,57), cast=(1332,-131,56), boss=(1332.4,-102.1,57),
             h627=(1348.6,-226,39.6),f627=(1349.2,-210,48.8),a=(1347,-206,50),b=(1348,-206,50),
             c=(1348,-208,50), m1=(1360.9,-186.8,52),m2=(1366.6,-183.4,52),m3=(1370,-180,52),
             n268=(1267.4,33,34),n284=(1268.9,17,34),short=(1267,0,34),stage=(1266,-5,34))
PAIRS = [(a,b) for a in ('hold','south') for b in ('fight','near','cast','pull')] + [('fight','cast'),('near','cast'),('fight','pull'),('near','pull'),('h627','f627')] + [(a,b) for a in ('a','b','c','f627') for b in ('m1','m2','m3','h627')] + [(a,b) for a in ('n268','n284') for b in ('short','stage')]
PAIRS += [(b,a) for a,b in PAIRS[:13]]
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
