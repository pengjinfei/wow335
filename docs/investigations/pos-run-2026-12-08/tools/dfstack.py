"""Deep Freeze burst (70384) damage vs the victim's Permafrost (70336) stacks; peak non-tank stacks per Garfrost fight."""
import gzip, sys
from pathlib import Path
NAME = {"1116": "T", "1117": "P", "1118": "R", "1119": "M", "1120": "S"}
for b in sys.argv[1:]:
    for f in sorted(Path(b).glob("realm*/events.tsv.gz")):
        st = {}; peak = {}
        with gzip.open(f, "rt") as fh:
            for l in fh:
                p = l.rstrip("\n").split("\t")
                if len(p) < 8: continue
                if p[1] == "state" and p[4] == "70336" and p[2] in NAME:
                    n = int(p[6]) if p[7].startswith("aura:on") else 0
                    st[p[2]] = n; peak[p[2]] = max(peak.get(p[2], 0), n)
                elif p[1] == "damage" and p[4] == "70384" and p[3] in NAME:
                    print(f"{b} {f.parent.name} burst {NAME[p[3]]} dmg={p[6]} stacks={st.get(p[3], 0)}")
        print(f"{b} {f.parent.name} peak", {NAME[k]: v for k, v in peak.items()})
