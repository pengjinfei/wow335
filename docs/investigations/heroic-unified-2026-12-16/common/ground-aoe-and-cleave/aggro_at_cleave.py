"""For every chain-cleave splash on a non-tank: did some creature have that member as its current target at the time
(unit: rows, dst = the creature's target, sampled each second)?  usage: aggro_at_cleave.py <data root>"""
import collections, gzip, json, sys
from pathlib import Path
import dbc
S = dbc.spells()
CH = {str(i) for i, sp in S.items() if sp["dmgclass"] == 2 and any(e in (17, 31, 58, 121, 2) and c >= 2 for e, c in zip(sp["effect"], sp["chain"]))}
root = Path(sys.argv[1]); out = collections.Counter()
for b in sorted(p for p in root.iterdir() if p.is_dir() and p.name[0] in "rfv" and p.name[1:].isdigit()):
    if b.name == "f1": continue
    for lane in sorted(b.glob("realm*")):
        scen = json.loads((lane / "terminal.json").read_text())["scenario"].replace("heroic-", "").split("-run")[0]
        roles = {}
        for f in (lane / "rosters").glob("*.tsv"):
            t = f.read_text(); roles[t.split("Low: ")[1].split("\n")[0].strip()] = t.split("spec\t")[1].split("\n")[0]
        tank = None; tgt = {}
        for line in gzip.open(lane / "events.tsv.gz", "rt"):
            p = line.rstrip("\n").split("\t", 7)
            if len(p) < 8: continue
            t = int(p[0]) / 1000
            if p[7].startswith("tank_state:") and tank is None: tank = p[2]
            elif p[7].startswith("unit:"): tgt[p[2]] = (t, p[3], "combat=true" in p[7])
            elif p[1] == "damage" and p[4] in CH and p[5] not in ("", "0") and p[3] in roles and p[3] != tank and int(p[6] or 0) > 0:
                if tgt.get(p[2], (0, None))[1] == p[3]: continue      # primary target, not a splash
                held = any(t - tt <= 1.6 and who == p[3] and c for g, (tt, who, c) in tgt.items() if g != p[2])
                kind = "rogue" if roles[p[3]].startswith("rogue") else "ranged"
                out[(kind, "has_aggro" if held else "no_aggro")] += 1
                out[(scen, kind, "has_aggro" if held else "no_aggro")] += 1
for k in sorted(out, key=lambda k: (len(k), k)): print(k, out[k])
