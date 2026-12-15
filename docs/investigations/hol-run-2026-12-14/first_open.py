"""Packs opening on a non-tank first: for each named pack (spawn ids), whether its first creature_engage was on a
non-tank. usage: first_open.py <name>=<spawn,spawn,...> <batch>..."""
import gzip, glob, sys, re
name, spawns = sys.argv[1].split("=")
spawns = set(spawns.split(","))
for b in sys.argv[2:]:
    runs = nontank = 0
    for d in sorted(glob.glob(b + "/realm*")):
        runs += 1; tank = None
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8 or c[1] != "state":
                continue
            if tank is None and c[7].startswith("tank_state:"):
                tank = c[2]
            elif "creature_engage:" in c[7]:
                m = re.search(r"spawn_id=(\d+)", c[7])
                if m and m.group(1) in spawns:
                    nontank += c[3] != tank
                    break
    print(f"{b}\t{name}\truns={runs}\tnontank_first={nontank}")
