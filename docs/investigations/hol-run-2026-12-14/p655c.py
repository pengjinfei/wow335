"""How pack 655 (126954/126955) first gets engaged: by whom, where, how long after pack 627 was pulled.
usage: p655c.py <batch>..."""
import gzip, glob, re, sys
for b in sys.argv[1:]:
    for d in sorted(glob.glob(b + "/realm*")):
        tank, pos, e627, ooc = None, {}, None, None
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if c[1] != "state":
                continue
            t, x = int(c[0]) / 1000, c[7]
            if tank is None and x.startswith("tank_state:"):
                tank = c[2]
            elif x.startswith("pos:"):
                pos[c[2]] = tuple(map(float, x[4:].split(",")))
            elif x.startswith("team_stage:out"):
                ooc = ooc or t
            elif x.startswith("team_stage:fighting"):
                ooc = None
            elif "creature_engage:" in x:
                if e627 is None and re.search(r"spawn_id=(126953|126963|126964)\b", x):
                    e627 = t
                if re.search(r"spawn_id=12695[45]\b", x):
                    m = re.search(r" pos=([0-9.-]+),([0-9.-]+)", x)
                    k = pos.get(tank, (0, 0, 0))
                    who = "TANK" if c[3] == tank else "member " + c[3]
                    state = f"ooc {t - ooc:.1f}s" if ooc else "in combat"
                    since = f"{t - e627:.0f}s after 627" if e627 else "before 627"
                    print(f"{d} t={t:.0f} {since} -> {who} mob@{float(m[1]):.0f},{float(m[2]):.0f} "
                          f"tank@{k[0]:.0f},{k[1]:.0f} {state}")
                    break
