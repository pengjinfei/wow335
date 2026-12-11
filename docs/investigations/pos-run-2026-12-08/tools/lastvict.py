"""Last N seconds of a victim: damage taken by spell, position, distance to nearest live icy patch (69232 dst), hp."""
import gzip, sys, math
f, vic, tdeath, win = sys.argv[1], sys.argv[2], int(sys.argv[3]) * 1000, int(sys.argv[4]) * 1000
pos = None; patches = []; hp = None
with gzip.open(f, "rt") as fh:
    for l in fh:
        p = l.rstrip("\n").split("\t")
        if len(p) < 8: continue
        t = int(p[0])
        if t > tdeath + 1000: break
        if p[1] == "state" and p[2] == vic and p[7].startswith("pos:"): pos = tuple(map(float, p[7][4:].split(",")[:2]))
        if p[1] == "state" and p[2] == vic and p[7].startswith("resource:"): hp = p[7].split()[0][12:]
        if p[1] == "spell" and p[4] in ("69232", "69628", "69238") and "dst=" in p[7]:
            patches.append((t, tuple(map(float, p[7].split("dst=")[1].split(",")[:2]))))
        if t < tdeath - win: continue
        if p[1] == "damage" and p[3] == vic:
            live = [q for q in patches if t - q[0] < 40000]
            d = min((math.dist(q[1], pos) for q in live), default=99) if pos else 99
            print(f"{t/1000:.1f} {p[4]} {p[6]} from={p[5]} pos={pos} hp={hp} nearest_patch={d:.1f}")
        if p[1] == "spell" and p[2] == vic: print(f"{t/1000:.1f}   cast {p[4]}")
