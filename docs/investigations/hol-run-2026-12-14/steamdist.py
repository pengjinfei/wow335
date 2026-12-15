"""Distance from the casting Steamrager to each non-tank hit by Steam Blast (59141), and to members NOT hit
at the same cast. Usage: steamdist.py <batch>..."""
import gzip, sys, glob, math, collections
hitd = collections.Counter(); missd = collections.Counter()
for a in sys.argv[1:]:
    for d in sorted(glob.glob(a + "/realm*")):
        tank = None; pos = {}; casts = collections.defaultdict(set)
        rows = []
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8: continue
            if c[1] == "state" and tank is None and c[7].startswith("tank_state:"): tank = c[2]
            if c[1] == "state" and c[7].startswith("pos:"): pos[c[2]] = tuple(map(float, c[7][4:].split(",")[:3]))
            if c[1] == "state" and c[7].startswith("unit:pos="): pos["u" + c[2]] = tuple(map(float, c[7][9:].split()[0].split(",")[:3]))
            if c[1] == "damage" and c[4] == "59141" and ("u" + c[2]) in pos:
                key = (int(c[0]) // 300, c[2]); casts[key].add(c[3])
                if len(casts[key]) == 1: rows.append((key, dict(pos)))
        for key, p in rows:
            src = p.get("u" + key[1])
            for g in ("1072", "1073", "1074", "1075"):
                if g == tank or g not in p or src is None: continue
                dist = int(math.dist(src, p[g]))
                (hitd if g in casts[key] else missd)[min(dist, 30)] += 1
print("hit  ", sorted(hitd.items())); print("miss ", sorted(missd.items()))
