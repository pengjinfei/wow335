"""Two-pass .raidtest los on an idle realm: pull spots for packs 1143 (to the 1160 hold) and 1205/1221 (to node
1168), plus floors under the slag-pit ramp foot. Usage: los5.py [realm]"""
import re, sys, time
from pathlib import Path
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
LOG = Path(f"/tmp/wow335-worldserver-realm{N}.log")
FIFO = f"/tmp/ac_world_fifo{N}" if N > 1 else "/tmp/ac_world_fifo"
SPOTS = {"C1": (1065.9, -209.2, 61.3), "C2": (1081.4, -209.6, 61.3), "H1160": (1072.0, -245.0, 61.2),
         "F1143": (1072.0, -232.0, 61.2), "V": (1045.8, -146.4, 61.3), "S": (1049.8, -134.0, 61.3),
         "N88": (1062.2, -163.7, 57.6), "N68": (1063.1, -183.7, 57.6), "F1205": (1062.0, -168.0, 56.6), "F1221": (1058.0, -155.0, 58.0)}
PAIRS = [("F1143", "C1"), ("F1143", "C2"), ("H1160", "F1143"), ("H1160", "C1"), ("N88", "V"), ("N88", "S"),
         ("F1205", "V"), ("F1205", "S"), ("N68", "F1205"), ("N68", "V"), ("F1221", "S"), ("N68", "F1221"), ("F1221", "V")]
PIT = [(1347, -207), (1343, -203), (1345, -209), (1343, -200), (1340, -180), (1350, -190)]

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

def floor(p, z):
    m = re.search(r"vmap_floor_from=(-?[\d.]+)", ask(p, p, z, z))
    return float(m.group(1)) if m else None

floors = {n: floor(p, p[2] + 3) for n, p in SPOTS.items()}
print("floors", floors)
for a, b in PAIRS:
    t = ask(SPOTS[a], SPOTS[b], floors[a] + 0.1, floors[b] + 0.1)
    m = re.search(r"los=\w+", t)
    print(a, "->", b, m.group(0) if m else t[-200:])
for x, y in PIT:
    print("pit", x, y, "from z28:", floor((x, y), 28.0), "from z22:", floor((x, y), 22.0), "from z19:", floor((x, y), 19.0))
