"""Members under the slag pit floor (z < 22 within x 1320-1370, y -215..-130 while the floor is 23.2): seconds per
member kind, per batch. usage: pithole.py <batch>..."""
import gzip, glob, sys
for b in sys.argv[1:]:
    runs = tank_runs = 0
    secs = {"tank": 0, "other": 0}
    for d in sorted(glob.glob(b + "/realm*")):
        runs += 1
        tank, last, hit = None, {}, False
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8 or c[1] != "state":
                continue
            if tank is None and c[7].startswith("tank_state:"):
                tank = c[2]
            elif c[7].startswith("pos:"):
                x, y, z = map(float, c[7][4:].split(","))
                if 1320 < x < 1370 and -215 < y < -130 and 17 < z < 22:
                    t = int(c[0]) // 1000
                    if last.get(c[2]) != t:
                        last[c[2]] = t
                        secs["tank" if c[2] == tank else "other"] += 1
                        hit = hit or c[2] == tank
        tank_runs += hit
    print(f"{b}\truns={runs}\ttank_under_runs={tank_runs}\tsample_secs={secs}")
