"""Non-tank dips under 40% at the slag pit (along 484-532) with Slag Blast Wave (22424) in the 3 s before:
who, class (unit id), hp low, how many waves hit them, distance to the tank.  usage: slagdip.py <batch>..."""
import gzip, glob, sys, math, collections
for b in sys.argv[1:]:
    for d in sorted(glob.glob(b + "/realm*")):
        tank, along, hp, pos = None, 0, {}, {}
        waves = collections.defaultdict(list)
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            t, k, x = int(c[0]) / 1000, c[1], c[7]
            if k == "state":
                if tank is None and x.startswith("tank_state:"):
                    tank = c[2]
                elif x.startswith("route_progress:along="):
                    along = int(x.split("=")[1].split()[0])
                elif x.startswith("pos:"):
                    pos[c[2]] = tuple(map(float, x[4:].split(",")))
                elif x.startswith("resource:hp=") and c[2] != tank:
                    cur, top = map(int, x[12:].split()[0].split("/"))
                    f = cur / max(top, 1)
                    if f < 0.4 and hp.get(c[2], 1) >= 0.4 and 484 <= along <= 532:
                        w = [s for s in waves[c[2]] if s > t - 3]
                        if w:
                            gap = math.dist(pos[c[2]][:2], pos[tank][:2]) if c[2] in pos and tank in pos else -1
                            print(f"{d} t={t:.0f} along={along} unit={c[2]} hp={f:.0%} waves3s={len(w)} tank_gap={gap:.1f}")
                    hp[c[2]] = f
            elif k == "damage" and c[4] == "22424":
                waves[c[3]].append(t)
