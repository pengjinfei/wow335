"""Chain-cleave splashes on the rogue: was the cleaving creature the one the rogue was hitting (its last melee/spell
damage target within 3 s) or another one?  usage: rogue_own_target.py <data root>"""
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
        rogue = None
        for f in (lane / "rosters").glob("*.tsv"):
            t = f.read_text()
            if "spec\trogue" in t: rogue = t.split("Low: ")[1].split("\n")[0].strip()
        last = (0, None); tgt = {}
        for line in gzip.open(lane / "events.tsv.gz", "rt"):
            p = line.rstrip("\n").split("\t", 7)
            if len(p) < 8: continue
            t = int(p[0]) / 1000
            if p[7].startswith("unit:"): tgt[p[2]] = p[3]
            elif p[1] == "damage" and p[2] == rogue and p[5] in ("", "0"): last = (t, p[3])
            elif p[1] == "damage" and p[4] in CH and p[3] == rogue and p[5] not in ("", "0") and int(p[6] or 0) > 0 and tgt.get(p[2]) != rogue:
                k = "own_target" if (t - last[0] <= 3 and last[1] == p[2]) else ("other_mob" if t - last[0] <= 3 else "not_attacking")
                out[k] += 1; out[(scen, k)] += 1
for k in sorted(out, key=lambda k: (not isinstance(k, str), k)): print(k, out[k])
