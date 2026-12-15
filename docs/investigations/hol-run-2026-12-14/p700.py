"""At the first engage of pack 700 (126947/48/59): how many non-tanks stand within 12 yd of the pull spot (1340.7,-127.6)
and how far each is from the group hold (1350.6,-158.1). Usage: p700.py <batch dir>..."""
import gzip, re, sys, glob, math
SP, H = (1340.7, -127.6), (1350.6, -158.1)
for b in sys.argv[1:]:
    tot = 0
    for f in sorted(glob.glob(f"{b}/realm*/events.tsv.gz")):
        pos, out = {}, None
        for line in gzip.open(f, "rt", errors="replace"):
            p = line.rstrip("\n").split("\t")
            if len(p) < 8: continue
            m = re.match(r"pos:([-\d.]+),([-\d.]+)", p[7])
            if m and p[1] == "state": pos[p[2]] = (float(m.group(1)), float(m.group(2)))
            if "creature_engage" in p[7] and re.search(r"spawn_id=12694[78]|spawn_id=126959", p[7]):
                near = [k for k in ("1072", "1073", "1074", "1075") if k in pos and math.dist(pos[k], SP) < 12]
                out = (round(int(p[0]) / 1000), near); break
        tot += bool(out and out[1])
        print(b, f.split("/")[-2], out)
    print(b, "runs with non-tanks at the pull spot:", tot)
