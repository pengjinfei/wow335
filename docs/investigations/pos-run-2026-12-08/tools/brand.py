"""Overlord's Brand: who is branded (69172 aura on), 69189 damage to victim and 69190 heal to Tyrannus during each brand window."""
import gzip, sys, collections
from pathlib import Path
R = {"1116": "T", "1117": "P", "1118": "R", "1119": "M", "1120": "S"}
for b in sys.argv[1:]:
    dmg = collections.Counter(); heal = collections.Counter(); n = collections.Counter()
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        on = {}
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                t = int(p[0])
                if p[1] == "state" and p[4] in ("69172", "69173") and p[2] in R:
                    if p[7].startswith("aura:on") and p[2] not in on: on[p[2]] = t; n[R[p[2]]] += 1
                    elif p[7].startswith("aura:off"): on.pop(p[2], None)
                if p[1] == "damage" and p[4] == "69189":
                    for k in on: dmg[R[k]] += int(p[6] or 0)
                if p[1] == "heal" and p[4] == "69190" or (p[1] == "state" and p[4] == "69190" and p[7].startswith("heal")):
                    for k in on: heal[R[k]] += int(p[6] or 0)
    print(b, "brands", dict(n), "redirected dmg(k)", {k: v // 1000 for k, v in dmg.items()}, "heal(k)", {k: v // 1000 for k, v in heal.items()})
