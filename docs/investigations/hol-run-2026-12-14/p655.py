"""Pack 655 (spawns 126954/126955, the patrolling Steamrager pair) first engaging a non-tank, per batch.
usage: p655.py <batch>..."""
import gzip, glob, sys
for b in sys.argv[1:]:
    runs = hits = 0
    for d in sorted(glob.glob(f"{b}/realm*")):
        runs += 1
        tank = None
        for line in gzip.open(f"{d}/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if tank is None and c[1] == "state" and c[7].startswith("tank_state:"):
                tank = c[2]
            if c[1] == "state" and "creature_engage:" in c[7] and ("spawn_id=126954 " in c[7] + " " or "spawn_id=126955 " in c[7] + " "):
                if c[3] != tank:
                    hits += 1
                    print(f"  {d} t={int(c[0])//1000} victim={c[3]} {c[7].split(' pos=')[0][-40:]}")
                break
    print(b, "runs", runs, "pack655 opened on non-tank", hits)
