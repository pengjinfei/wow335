#!/usr/bin/env python3
"""Where the tank stood when a fight began (fix11): the centre distance from the tank to the first creature that
engaged a group member while the group was out of combat, split by whether that member was the tank.

"edge" = 19.0-21.5 yd, the leader's old stop short of a pack (25 - 5 = 20 yd), which is the aggro radius of a
same-level creature: a follower coming to rest nearer than the leader is seen first.
Rows at the hold point of Utgarde Pinnacle's packs 1158/1160 (along 1118-1160) are counted apart, as "hold1158".

usage: edge.py <batch dir> [<batch dir> ...]
"""
import collections, glob, gzip, json, math, sys

BINS = ((0, 19, "<19"), (19, 21.5, "edge"), (21.5, 24, "21.5-24"), (24, 28, "24-28"), (28, 999, ">=28"))
per = collections.defaultdict(lambda: collections.Counter()); runs = collections.Counter()
for batch in sys.argv[1:]:
    for lane in sorted(glob.glob(batch + "/realm*")):
        name = json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1]
        runs[name] += 1
        tank = None; fighting = False; pos = {}; along = 0; last = -9; pending = []
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            f = line.rstrip("\n").split("\t", 7)
            if len(f) < 8:
                continue
            t = int(f[0]) / 1000; text = f[7]
            for row in pending:
                if f[1] == "damage" and f[3] == row[0] and int(f[5] or 0) and t <= row[1] + 10:
                    per[name][row[2] + " taken"] += int(f[6])
            pending = [row for row in pending if t <= row[1] + 10]
            if text.startswith("pos:"):
                pos[f[2]] = tuple(float(x) for x in text[4:].split(",")[:3])
            elif text.startswith("tank_state:") and tank is None:
                tank = f[2]
            elif text.startswith("route_progress:along="):
                along = int(text[21:].split()[0])
            elif text.startswith("team_stage:"):
                fighting = text.startswith("team_stage:fighting")
            elif (text.startswith("creature_engage:") and "victim_member=true" in text and "spawn_id=0 " not in text
                  and not fighting and tank in pos and t - last >= 3):
                last = t
                c = tuple(float(x) for x in text.split(" pos=")[1].split()[0].split(","))
                d = math.dist(pos[tank], c)
                who = "tank" if f[3] == tank else "other"
                if name == "up" and 1118 <= along <= 1160:
                    key = "hold1158 " + who
                else:
                    key = next(b[2] for b in BINS if b[0] <= d < b[1]) + " " + who
                per[name][key] += 1
                if who == "other":
                    pending.append((f[3], t, key))
for name in sorted(per):
    print(name, "runs", runs[name])
    for label in [b[2] for b in BINS] + ["hold1158"]:
        c = per[name]
        if c[label + " tank"] or c[label + " other"]:
            print(f"   {label:8} tank first {c[label + ' tank']:4}  non-tank first {c[label + ' other']:4}"
                  f"  taken by them in 10 s {c[label + ' other taken']}")
