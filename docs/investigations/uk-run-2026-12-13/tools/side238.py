"""Pack 238 (side=1, two Metalworkers at 393,-1.8 east of the forge pit) engaged: first combat time and first victim.

usage: side238.py <realm dir>...      prints per run; summary = runs where pack 238 entered combat.
"""
import gzip, math, sys

hit = 0
for d in sys.argv[1:]:
    ids, first = set(), {}
    for line in gzip.open(d + "/events.tsv.gz", "rt"):
        r = line.rstrip("\n").split("\t")
        if r[1] != "state" or not r[7].startswith("unit:"):
            continue
        f = dict(kv.split("=", 1) for kv in r[7][5:].split() if "=" in kv)
        p = tuple(map(float, f["pos"].split(",")))
        if r[2] not in ids and f.get("combat") == "false" and math.dist(p[:2], (393.1, -1.8)) < 6:
            ids.add(r[2])
        if r[2] in ids and r[2] not in first and f.get("combat") == "true":
            first[r[2]] = (int(r[0]) // 1000, f.get("t1", "-").split(":")[0])
    hit += bool(first)
    print(d.split("investigations/")[-1], first)
print("runs with pack 238 engaged:", hit, "/", len(sys.argv) - 1)
