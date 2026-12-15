"""Pack 579 (from=1332,-229,37.8 hold=1340.7,-212.4,30): when the tank first reaches the from spot,
how many non-tank members are up there too (z>35, within 12 yd of from). Usage: ramp579.py <batch>..."""
import gzip, sys, glob, math
FROM = (1332.0, -229.0, 37.8)
TANK = None
def runs(args):
    for a in args:
        for d in sorted(glob.glob(a + "/realm*")) or [a]:
            yield d
tot = runs_up = 0
for d in runs(sys.argv[1:]):
    try:
        f = gzip.open(d + "/events.tsv.gz", "rt")
    except FileNotFoundError:
        continue
    pos = {}; tank = None; t0 = None; up = None
    for line in f:
        c = line.rstrip("\n").split("\t")
        if len(c) < 8 or c[1] != "state": continue
        t = int(c[0]); x = c[7]
        if x.startswith("tank_state:") and tank is None: tank = c[2]
        if not x.startswith("pos:"): continue
        p = tuple(map(float, x[4:].split(",")[:3])); pos[c[2]] = p
        if tank and c[2] == tank and t0 is None and math.dist(p[:2], FROM[:2]) < 2.5 and abs(p[2]-FROM[2]) < 2:
            t0 = t
        if t0 is not None and up is None and t >= t0 + 2500:
            up = [g for g, q in pos.items() if g != tank and q[2] > 35 and math.dist(q[:2], FROM[:2]) < 12]
            break
    tot += 1
    if up: runs_up += 1
    print(d, "t0=%s" % (t0 and t0 // 1000), "members_up=%s" % (len(up) if up is not None else "-"))
print("TOTAL runs=%d runs_with_members_up=%d" % (tot, runs_up))
