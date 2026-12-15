"""Seconds non-tanks spent under Frightening Shout (19134): aura:on -> aura:off per unit. Usage: fearsec.py <batch>..."""
import gzip, sys, glob
for a in sys.argv[1:]:
    n = tot = 0
    for d in sorted(glob.glob(a + "/realm*")):
        tank = None; on = {}
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8 or c[1] != "state": continue
            if tank is None and c[7].startswith("tank_state:"): tank = c[2]
            if c[4] != "19134" or c[2] == tank: continue
            t = int(c[0]) / 1000
            if "aura:on" in c[7]: on[c[2]] = t
            elif "aura:off" in c[7] and c[2] in on: tot += t - on.pop(c[2]); n += 1
    print(a, "fears=%d seconds=%.0f mean=%.1f" % (n, tot, tot / n if n else 0))
