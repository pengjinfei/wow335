"""Where the tank stands when Forge Master 205 (guid 19) dies: main floor (y < -43, paths onward complete) or the slope
/ island (y >= -43, paths onward snap to the east island).  usage: tank205.py <realm dir>...
"""
import gzip, sys

slope = 0
for d in sys.argv[1:]:
    tank, at = None, None
    for line in gzip.open(d + "/events.tsv.gz", "rt"):
        r = line.rstrip("\n").split("\t")
        if r[1] != "state":
            continue
        if r[2] == "1051" and r[7].startswith("pos:"):
            tank = tuple(round(float(v), 1) for v in r[7][4:].split(",")[:2])
        if r[2] == "19" and r[7].startswith("unit:") and "alive=false" in r[7] and at is None:
            at = (int(r[0]) // 1000, tank)
    off = at is None or at[1] is None or at[1][1] >= -43
    slope += off
    print(d.split("investigations/")[-1], "FM 205 died", at, "<-- off the main floor" if off else "")
print("runs with the tank off the main floor at the 205 kill:", slope, "/", len(sys.argv) - 1)
