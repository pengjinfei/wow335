"""Woe Strike backlash (42739/59736 on the healer) per run.  usage: woe.py <realm dir>..."""
import gzip, sys
tot = []
for d in sys.argv[1:]:
    s = sum(int(f[6] or 0) for f in (l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"))
            if len(f) > 6 and f[1] == "damage" and f[4] in ("42739", "59736"))
    tot.append(s)
print("woe backlash per run mean %.0f max %d runs %d" % (sum(tot) / max(len(tot), 1), max(tot or [0]), len(tot)))
