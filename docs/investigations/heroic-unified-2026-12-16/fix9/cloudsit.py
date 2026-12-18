#!/usr/bin/env python3
"""Freezing Cloud (60020) on players in Utgarde Pinnacle runs: bursts of hits, and how many found the victim sitting
out a drink - its AI asleep - so that it never moved (fix9).

usage: cloudsit.py <data dir> <batch> [<batch> ...]
A burst = hits on one player no more than 1.5 s apart. "asleep" = out of combat when it began, at least two seconds
of hits, and the victim less than 1 yd from where the first hit found it when the last one landed.
"""
import collections, glob, gzip, json, sys

root, batches = sys.argv[1], sys.argv[2:]
runs = 0; tot = collections.Counter(); rows = []
for b in batches:
    for lane in sorted(glob.glob(f"{root}/{b}/realm*")):
        try:
            if "up-run" not in json.load(open(lane + "/terminal.json"))["scenario"]:
                continue
        except FileNotFoundError:
            continue
        runs += 1
        hits = collections.defaultdict(list); pos = collections.defaultdict(dict); combat = collections.defaultdict(dict)
        deaths = []
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            f = line.rstrip("\n").split("\t")
            if len(f) < 8:
                continue
            t = int(f[0])
            if f[1] == "damage" and f[4] == "60020" and f[5] == "28351":
                hits[f[3]].append((t, int(f[6] or 0)))
            elif f[1] == "state" and f[7].startswith("pos:"):
                pos[f[2]][t // 1000] = tuple(float(x) for x in f[7][4:].split(",")[:2])
            elif f[1] == "state" and f[7].startswith("resource:"):
                combat[f[2]][t // 1000] = "in_combat=true" in f[7]
            elif f[1] == "death":
                deaths.append((t, f[2]))
        for v, hs in hits.items():
            if v not in combat:      # not a player
                continue
            burst = [hs[0]]
            for h in hs[1:] + [(10**12, 0)]:
                if h[0] - burst[-1][0] <= 1500:
                    burst.append(h); continue
                t0, t1 = burst[0][0], burst[-1][0]; secs = len({(x[0] - t0 + 250) // 1000 for x in burst})
                p0 = pos[v].get(t0 // 1000) or pos[v].get(t0 // 1000 - 1); p1 = pos[v].get(t1 // 1000 + 1) or p0
                still = p0 and p1 and ((p0[0] - p1[0]) ** 2 + (p0[1] - p1[1]) ** 2) ** 0.5 < 1.0
                ooc = not (combat[v].get(t0 // 1000) or combat[v].get(t0 // 1000 - 1))
                died = any(g == v and t0 <= tt <= t1 + 1500 for tt, g in deaths)
                tot["bursts"] += 1; tot["2 s or more"] += secs >= 2; tot["died"] += died
                if secs >= 2 and still and ooc:
                    tot["asleep"] += 1; rows.append((b, lane.rsplit("/", 1)[1], t0 // 1000, v, secs,
                                                     sum(x[1] for x in burst), "died" if died else ""))
                burst = [h]
print(" ".join(batches), "Utgarde Pinnacle runs:", runs, dict(tot))
for r in rows:
    print("   asleep:", *r)
