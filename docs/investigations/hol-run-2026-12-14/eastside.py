"""Along 1213-1237: side packs east of the corridor (1213: 126912,126930,126931; 1237 side=1: 126909,126910,126943)
engaged at all, and on whom. Usage: eastside.py <batch>..."""
import gzip, sys, glob
EAST = {"126912", "126930", "126931", "126909", "126910", "126943"}
runs = hit = 0
for a in sys.argv[1:]:
    for d in sorted(glob.glob(a + "/realm*")):
        try: f = gzip.open(d + "/events.tsv.gz", "rt")
        except FileNotFoundError: continue
        tank = None; eng = []
        for line in f:
            c = line.rstrip("\n").split("\t")
            if len(c) < 8 or c[1] != "state": continue
            if tank is None and c[7].startswith("tank_state:"): tank = c[2]
            if c[7].startswith("creature_engage:"):
                sp = c[7].split("spawn_id=")[-1].split()[0] if "spawn_id=" in c[7] else ""
                if sp in EAST: eng.append((int(c[0]) // 1000, sp, "tank" if c[3] == tank else "member%s" % c[3]))
        runs += 1; hit += bool(eng)
        print(d, eng)
print("TOTAL runs=%d runs_with_east=%d" % (runs, hit))
