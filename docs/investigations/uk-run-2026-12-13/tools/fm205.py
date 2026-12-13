"""FM 205 (guid 19) position and the tank's position each second for 8 s after FM 205 enters combat.

usage: fm205.py <realm dir>...
"""
import gzip, sys

for d in sys.argv[1:]:
    rows, tank, start = [], {}, None
    for line in gzip.open(d + "/events.tsv.gz", "rt"):
        r = line.rstrip("\n").split("\t")
        if r[1] != "state":
            continue
        t = int(r[0]) // 1000
        if r[2] == "19" and r[7].startswith("unit:"):
            f = dict(kv.split("=", 1) for kv in r[7][5:].split() if "=" in kv)
            if f.get("combat") == "true":
                if start is None:
                    start = t
                if t <= start + 8:
                    x, y = f["pos"].split(",")[:2]
                    rows.append((t, f"{float(x):.0f},{float(y):.0f}"))
        if r[2] == "1051" and r[7].startswith("pos:"):
            x, y = r[7][4:].split(",")[:2]
            tank[t] = f"{float(x):.0f},{float(y):.0f}"
    print(d.split("uk-run-2026-12-13/")[-1], " ".join(f"{t}:{p}|T{tank.get(t, '?')}" for t, p in rows))
