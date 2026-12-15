"""Slag (28585) melee hits on non-tanks, and how many land while the tank is more than 15 yd away, per batch.
usage: slagtank.py <batch>..."""
import gzip, glob, sys, math
for b in sys.argv[1:]:
    hits = far = runs_far = 0
    for d in sorted(glob.glob(b + "/realm*")):
        tank, pos, rf = None, {}, 0
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            if c[1] == "state":
                if tank is None and c[7].startswith("tank_state:"):
                    tank = c[2]
                elif c[7].startswith("pos:"):
                    pos[c[2]] = tuple(map(float, c[7][4:].split(",")))
            elif c[1] == "damage" and c[5] == "28585" and c[4] == "0" and c[3] != tank and c[3] in pos:
                hits += 1
                if tank in pos and math.dist(pos[c[3]][:2], pos[tank][:2]) > 15:
                    far += 1
                    rf += 1
        runs_far += rf >= 10
    print(f"{b}\tslag melee on non-tanks={hits}\twith tank >15 yd={far}\truns with >=10 such={runs_far}")
