"""655 patrol Steam Blast hits on non-tanks: victim guid, distance to the tank, and the along then.
usage: steamwho.py <batch>..."""
import gzip, glob, sys, re, math, collections
for b in sys.argv[1:]:
    who = collections.Counter(); dist = collections.Counter(); alongs = collections.Counter()
    for d in sorted(glob.glob(b + "/realm*")):
        tank = None; pos = {}; along = "?"
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            if c[1] == "state":
                if tank is None and c[7].startswith("tank_state:"):
                    tank = c[2]
                elif c[7].startswith("pos:"):
                    pos[c[2]] = tuple(map(float, c[7][4:].split(",")))
                elif c[7].startswith("route_progress:along="):
                    along = c[7].split("=")[1].split()[0]
            elif c[1] == "damage" and c[4] == "59141" and c[3] != tank and re.search(r"spawn_id=12695[45]\b", c[7]):
                who[c[3]] += 1; alongs[along] += 1
                if tank in pos and c[3] in pos:
                    dist[int(math.dist(pos[c[3]][:2], pos[tank][:2]) // 5 * 5)] += 1
    print(b, "victims", dict(who), "dist-to-tank(5yd bins)", dict(sorted(dist.items())), "along", dict(alongs))
