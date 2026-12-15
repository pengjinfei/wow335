"""Steam Blast (59141) hits on non-tanks by the 655 patrol (spawns 126954/126955): hits, damage, runs.
usage: steam655.py <batch>..."""
import gzip, glob, sys, re
for b in sys.argv[1:]:
    hits = dmg = 0; runs = set()
    for d in sorted(glob.glob(b + "/realm*")):
        tank = None
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            if c[1] == "state" and tank is None and c[7].startswith("tank_state:"):
                tank = c[3] if False else c[2]
            if c[1] == "damage" and c[4] == "59141" and c[3] != tank and re.search(r"spawn_id=12695[45]\b", c[7]):
                hits += 1; dmg += int(c[6] or 0); runs.add(d)
    print(f"{b}\tnontank_hits={hits}\tdamage={dmg}\truns={len(runs)}")
