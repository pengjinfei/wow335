"""1182's Darkcaster (spawn 131943) after it is engaged: where it is 10/30/60 s later, and when it dies."""
import gzip, sys, math
for d in sys.argv[1:]:
    uid = t0 = None; pos = {}; death = None
    for line in gzip.open(f"{d}/events.tsv.gz", "rt"):
        f = line.rstrip("\n").split("\t")
        if uid is None and "creature_engage" in f[7] and "spawn_id=131943" in f[7]:
            uid, t0 = f[2], int(f[0])
        if uid and f[2] == uid and f[1] == "state" and f[7].startswith("unit:pos="):
            x, y = map(float, f[7][9:].split(",")[:2])
            pos[int(f[0]) - t0] = (x, y)
        if uid and f[1] == "death" and f[2] == uid:
            death = (int(f[0]) - t0) // 1000
    if uid is None:
        print(d, "-"); continue
    def at(s):
        k = [t for t in pos if t >= s * 1000]
        if not k: return "  -  "
        x, y = pos[min(k)]
        return f"{math.hypot(x - 461.88, y + 762.67):5.1f}"
    print(d, t0 // 1000, "moved@10/30/60:", at(10), at(30), at(60), "death+", death)
