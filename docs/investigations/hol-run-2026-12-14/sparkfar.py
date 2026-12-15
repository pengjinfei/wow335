"""Ionar's Sparks: Arcing Burn (59834) hits on non-tanks, and how many landed with the victim more than 40 yd from
the healer (out of heal range). Healer = first member whose heal_actions state is logged. usage: sparkfar.py <batch>..."""
import gzip, glob, sys, math
for b in sys.argv[1:]:
    hits = far = 0; deaths = 0
    for d in sorted(glob.glob(b + "/realm*")):
        tank = healer = None; pos = {}
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            if c[1] == "state":
                if tank is None and c[7].startswith("tank_state:"):
                    tank = c[2]
                elif healer is None and c[7].startswith("heal_actions:"):
                    healer = c[2]
                elif c[7].startswith("pos:"):
                    pos[c[2]] = tuple(map(float, c[7][4:].split(",")))
            elif c[1] == "damage" and c[4] == "59834" and c[3] != tank:
                hits += 1
                if healer and c[3] != healer and c[3] in pos and healer in pos and math.dist(pos[c[3]][:2], pos[healer][:2]) > 40:
                    far += 1
            elif c[1] == "death" and c[3] in ("28926", "31867") or (c[1] == "death" and False):
                deaths += 1
    print(f"{b}\tarcing_on_nontanks={hits}\tbeyond_heal_range={far}")
