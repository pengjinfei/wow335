"""At the first engage of pack 1160 (spawn 126937/126938): who was engaged, and each member's distance to the hold
(1072,-245) and to the pull spot (1070,-216) from the last pos sample. usage: hold1160.py <batch>..."""
import gzip, glob, sys, re, math
HOLD, SPOT = (1072.0, -245.0), (1070.0, -216.0)
for b in sys.argv[1:]:
    for d in sorted(glob.glob(b + "/realm*")):
        pos, tank, out = {}, None, None
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8 or c[1] != "state":
                continue
            x = c[7]
            if tank is None and x.startswith("tank_state:"):
                tank = c[2]
            elif x.startswith("pos:") and c[2].isdigit() and int(c[2]) > 1000:
                pos[c[2]] = tuple(map(float, x[4:].split(",")[:2]))
            elif "creature_engage:" in x and re.search(r"spawn_id=12693[78]\b", x):
                v = c[3]
                far = sorted(round(math.dist(p, HOLD)) for g, p in pos.items() if g != tank)
                spot = sorted(round(math.dist(p, SPOT)) for g, p in pos.items() if g != tank)
                out = f"t={int(c[0])//1000} victim={'tank' if v == tank else v} nontank_to_hold={far} nontank_to_spot={spot}"
                break
        print(d, out)
