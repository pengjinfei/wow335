"""Tank on the east forge-ring island (x 366-386, y -34..8: navmesh island holding Forge Master 205's spawn) after
FM 205 (guid 19) enters combat, until 90 s later. Paths starting there go round the ring past pack 238.

usage: island.py <realm dir>...     summary = runs where the tank stood on the island.
"""
import gzip, sys

hit = 0
for d in sys.argv[1:]:
    start, first = None, None
    for line in gzip.open(d + "/events.tsv.gz", "rt"):
        r = line.rstrip("\n").split("\t")
        if r[1] != "state":
            continue
        t = int(r[0]) // 1000
        if start is None and r[2] == "19" and r[7].startswith("unit:") and "combat=true" in r[7]:
            start = t
        if start is not None and r[2] == "1051" and r[7].startswith("pos:") and t <= start + 90:
            x, y = map(float, r[7][4:].split(",")[:2])
            if 366 <= x <= 386 and -34 <= y <= 8 and first is None:
                first = (t, round(x), round(y))
    hit += first is not None
    print(d.split("investigations/")[-1], "205 engaged", start, "tank on island", first)
print("runs with the tank on the east island:", hit, "/", len(sys.argv) - 1)
