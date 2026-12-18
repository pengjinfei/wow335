#!/usr/bin/env python3
"""Out-of-combat seconds per stretch of the route (fix11), two sets of runs side by side.

usage: idlebyalong.py <dungeon key> <band yd> <batch dirs of set A> -- <batch dirs of set B>
"""
import collections, glob, gzip, json, statistics, sys

key, band = sys.argv[1], int(sys.argv[2]); cut = sys.argv.index("--")
def load(batches):
    runs = []
    for batch in batches:
        for lane in sorted(glob.glob(batch + "/realm*")):
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != key:
                continue
            idle = collections.Counter(); last = None
            for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
                f = line.split("\t", 8)
                if len(f) < 8 or not f[7].startswith("route_progress:"):
                    continue
                t = int(f[0]); kv = dict(p.split("=", 1) for p in f[7][15:].split())
                if last is not None and kv["combat"] == "false" and t - last < 20000:
                    idle[int(float(kv["along"])) // band * band] += (t - last) / 1000
                last = t
            runs.append(idle)
    return runs
a, b = load(sys.argv[3:cut]), load(sys.argv[cut + 1:])
rows = []
for k in sorted(set().union(*a, *b)):
    ma, mb = statistics.median(r[k] for r in a), statistics.median(r[k] for r in b)
    rows.append((mb - ma, k, ma, mb))
print("runs", len(a), len(b), "sum of medians", round(sum(r[2] for r in rows)), round(sum(r[3] for r in rows)))
for d, k, ma, mb in sorted(rows, reverse=True)[:12] + sorted(rows)[:4]:
    print(f"along {k:5}-{k + band:<5} A {ma:6.0f} s  B {mb:6.0f} s  {d:+6.0f}")
