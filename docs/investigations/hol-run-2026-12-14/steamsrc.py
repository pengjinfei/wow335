"""Steam Blast (59141) hits on non-tanks by source spawn id and route along. Usage: steamsrc.py <batch dir>..."""
import gzip, re, sys, glob, collections
TANK = "1071"
for b in sys.argv[1:]:
    c = collections.Counter(); runs = collections.defaultdict(set)
    for f in sorted(glob.glob(f"{b}/realm*/events.tsv.gz")):
        spawn, along = {}, 0
        for line in gzip.open(f, "rt", errors="replace"):
            p = line.rstrip("\n").split("\t")
            if len(p) < 8: continue
            m = re.search(r"origin:spawn_id=(\d+)", p[7])
            if m and p[1] == "state": spawn[p[2]] = m.group(1)
            m = re.match(r"route_progress:along=(\d+)", p[7])
            if m: along = int(m.group(1))
            if p[1] == "damage" and p[4] == "59141" and p[3] in ("1072", "1073", "1074", "1075"):
                k = (along, spawn.get(p[2], "?" + p[2])); c[k] += 1; runs[k].add(f)
    print(b, " ".join(f"{a}/{s}:{n}({len(runs[(a, s)])})" for (a, s), n in sorted(c.items())))
