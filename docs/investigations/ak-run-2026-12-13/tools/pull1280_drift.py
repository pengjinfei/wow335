"""For each realm: when the leader pulls item along=1280, the farthest a non-tank gets from the hold (497.3,-806.1) in the next 20 s."""
import gzip, sys, math, re
HOLD = (497.3, -806.1)
for d in sys.argv[1:]:
    t0 = None
    log = gzip.open(f"{d}/events.tsv.gz", "rt")
    rows = []
    for line in log:
        f = line.rstrip("\n").split("\t")
        if f[1] == "state" and "route_progress" in f[7] and t0 is None and "along=1280" in f[7] and "pull" in f[7]:
            t0 = int(f[0])
        rows.append(f)
    if t0 is None:
        # fall back: first engage of 131940
        for f in rows:
            if "creature_engage" in f[7] and "spawn_id=131940" in f[7]:
                t0 = int(f[0]); break
    if t0 is None:
        print(d, "no 1280"); continue
    far = {}
    for f in rows:
        t = int(f[0])
        if t0 <= t <= t0 + 20000 and f[1] == "state" and f[7].startswith("pos:") and f[2] != "1091":
            x, y = map(float, f[7][4:].split(",")[:2])
            far[f[2]] = max(far.get(f[2], 0), math.hypot(x - HOLD[0], y - HOLD[1]))
    print(d, t0 // 1000, " ".join(f"{k}:{v:.0f}" for k, v in sorted(far.items())))
