"""Slag pit: where members drop from the pit floor (z>=22.5) to the layer under it (z<21.5), and where they leave it.
Prints the last position on top before each drop and the first after it, plus the route progress then.
usage: pitdrop.py <batch>..."""
import gzip, glob, sys
for b in sys.argv[1:]:
    for d in sorted(glob.glob(b + "/realm*")):
        last, under, prog = {}, {}, "?"
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8 or c[1] != "state":
                continue
            if c[7].startswith("route_progress:"):
                prog = c[7].split()[0][len("route_progress:along="):]
                continue
            if not c[7].startswith("pos:") or not c[2].isdigit() or int(c[2]) < 1000:
                continue
            x, y, z = map(float, c[7][4:].split(","))
            g, t = c[2], int(c[0]) // 1000
            inpit = 1320 < x < 1375 and -230 < y < -130
            low = inpit and 17 < z < 21.5
            if low and not under.get(g):
                p = last.get(g)
                print(d.split("/")[-2], d.split("/")[-1], g, f"t={t} drop from={p} to=({x:.1f},{y:.1f},{z:.1f}) along={prog}")
            if under.get(g) and not low:
                print(d.split("/")[-2], d.split("/")[-1], g, f"t={t} up   to=({x:.1f},{y:.1f},{z:.1f}) after {t - under[g]}s")
            if low and not under.get(g):
                under[g] = t
            elif not low:
                under[g] = 0
            last[g] = f"({x:.1f},{y:.1f},{z:.1f})"
