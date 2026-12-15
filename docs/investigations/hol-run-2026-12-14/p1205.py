"""Pack 1205 (Vanguard 126944): first engage victim; packs 1221/1230 (126932/126935/126936) engaged within 40 s of it
(chain); deaths in that window. usage: p1205.py <batch>..."""
import gzip, glob, sys, re
tot = {}
for b in sys.argv[1:]:
    for d in sorted(glob.glob(b + "/realm*")):
        tank, t0, v0, chain, deaths = None, None, None, [], 0
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            t = int(c[0]) / 1000
            if c[1] == "state" and tank is None and c[7].startswith("tank_state:"):
                tank = c[2]
            if c[1] == "state" and "creature_engage:" in c[7]:
                m = re.search(r"spawn_id=(\d+)", c[7])
                s = m and m.group(1)
                if s == "126944" and t0 is None:
                    t0, v0 = t, ("tank" if c[3] == tank else "NONTANK")
                elif s in ("126932", "126935", "126936") and t0 is not None and t - t0 < 40:
                    chain.append(f"{s}->{'tank' if c[3] == tank else 'nontank'}@{t - t0:.0f}s")
            elif c[1] == "death" and t0 is not None and 0 <= t - t0 < 40 and c[2] != "0" and int(c[2]) > 1000:
                deaths += 1
        print(d, f"t0={t0} first={v0} chain={chain[:4]} deaths={deaths}")
