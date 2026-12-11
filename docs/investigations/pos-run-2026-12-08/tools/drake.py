"""Proto-drake 193 (patrol): when it enters combat, was the party already in combat? what did party/tank target; deaths within 60 s; party damage taken from drake (36891) and skycaller (31260)."""
import gzip, sys
from pathlib import Path
for b in sys.argv[1:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        t_drake = None; party_combat = None; tank_victim = None; dmg = {}; deaths = []
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                t = int(p[0])
                if t > 700000: break
                if p[1] == "state" and p[2] == "1116" and p[7].startswith("tank_state:"):
                    tank_victim = [x for x in p[7].split() if x.startswith("entry=")]; tc = "combat=true" in p[7]
                    party_combat = tc
                if t_drake is None and p[1] == "state" and p[2] == "193" and p[5] == "36891" and "combat=true" in p[7]:
                    t_drake = t; pc = party_combat; tv = tank_victim
                if p[1] == "damage" and p[5] in ("36891", "31260") and p[3] in ("1116","1117","1118","1119","1120"):
                    dmg[p[3]] = dmg.get(p[3], 0) + int(p[6] or 0)
                if p[1] == "death" and p[2] in ("1116","1117","1118","1119","1120") and t_drake and t < t_drake + 90000: deaths.append(p[2])
        if t_drake:
            print(f"{b.split('/')[0]} {f.parent.name} drake_combat@{t_drake//1000}s tank_in_combat_before={pc} tank_entry={tv} dmg_k={ {k: v//1000 for k, v in dmg.items()} } deaths={deaths}")
