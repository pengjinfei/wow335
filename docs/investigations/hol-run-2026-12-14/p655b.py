"""For each pack 655 opening on a non-tank: victim and tank positions, seconds since the group left combat.
usage: p655b.py <batch>..."""
import gzip, glob, sys, math
for b in sys.argv[1:]:
    for d in sorted(glob.glob(f"{b}/realm*")):
        tank, pos, ooc_since = None, {}, None
        for line in gzip.open(f"{d}/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if c[1] != "state":
                continue
            t, txt = int(c[0]) / 1000, c[7]
            if tank is None and txt.startswith("tank_state:"):
                tank = c[2]
            elif txt.startswith("pos:"):
                pos[c[2]] = tuple(map(float, txt[4:].split(",")))
            elif txt.startswith("team_stage:"):
                if txt.startswith("team_stage:out_of_combat"):
                    ooc_since = ooc_since if ooc_since is not None else t
                else:
                    ooc_since = None
            elif "creature_engage:" in txt and any(f"spawn_id={s}" in txt for s in ("126954", "126955")):
                if c[3] != tank:
                    v, k = pos.get(c[3]), pos.get(tank)
                    gap = math.dist(v[:2], k[:2]) if v and k else -1
                    since = f"{t - ooc_since:.1f}" if ooc_since is not None else "in_combat"
                    print(f"{d} t={t:.0f} victim={c[3]} at {v[0]:.1f},{v[1]:.1f},{v[2]:.1f} tank_gap={gap:.1f} ooc_for={since}")
                break
