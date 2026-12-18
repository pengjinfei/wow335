#!/usr/bin/env python3
"""Per dungeon, per run medians of what a farther stop could cost (fix11): pulls, crowd-control marks, packs given
up, run length. usage: collateral.py <batch dir> [<batch dir> ...]"""
import collections, glob, gzip, json, statistics as st, sys

per = collections.defaultdict(lambda: collections.defaultdict(list)); skips = collections.Counter()
for batch in sys.argv[1:]:
    for lane in sorted(glob.glob(batch + "/realm*")):
        name = json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1]
        c = collections.Counter()
        for line in gzip.open(lane + "/Playerbots.txt.gz", "rt", errors="replace"):
            if "dungeon-run" in line and " pull item=" in line:
                c["pulls"] += 1
            elif "A:trash cc mark - OK" in line:
                c["cc marks"] += 1
            elif "A:sap - OK" in line or "A:trash cc sap - OK" in line:
                c["saps"] += 1
            elif "skip item=" in line and "no closer than" in line:
                c["given up"] += 1
                skips[name + " " + line.split("along=")[1].split()[0]] += 1
        c["minutes"] = round(int(open(lane + "/terminal.tsv").read().split("\t")[4]) / 60000, 1)
        for k in ("pulls", "cc marks", "saps", "given up", "minutes"):
            per[name][k].append(c[k])
for name in sorted(per):
    p = per[name]
    print(name, "runs", len(p["pulls"]), " ".join(f"| {k}: median {st.median(v)} sum {round(sum(v), 1)}" for k, v in p.items()))
print("given up at:", dict(skips))
