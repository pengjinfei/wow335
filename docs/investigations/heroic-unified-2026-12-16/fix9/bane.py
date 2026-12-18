#!/usr/bin/env python3
"""King Ymiron's Bane (59301, reflect 59302: 10 yd around him on every hit he takes) in Utgarde Pinnacle runs: where
the non-tanks stand when it goes up, and who the reflect reaches (fix9).

usage: bane.py <data dir> <batch> [<batch> ...]        slots: tank +1 priest, +2 rogue, +3 mage, +4 shaman
"""
import collections, glob, gzip, json, sys

SLOT = {1: "priest", 2: "rogue", 3: "mage", 4: "shaman"}
root, batches = sys.argv[1], sys.argv[2:]
runs = 0; n = collections.Counter(); near = collections.Counter(); hit = collections.Counter(); worst = []
for b in batches:
    for lane in sorted(glob.glob(f"{root}/{b}/realm*")):
        try:
            if "up-run" not in json.load(open(lane + "/terminal.json"))["scenario"]:
                continue
        except FileNotFoundError:
            continue
        runs += 1
        tank = None; pos = collections.defaultdict(dict); ym = {}; up = []; splash = collections.defaultdict(list)
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            f = line.rstrip("\n").split("\t")
            if len(f) < 8:
                continue
            t = int(f[0])
            if f[1] == "state" and f[7].startswith("pos:"):
                pos[f[2]][t // 1000] = tuple(float(x) for x in f[7][4:].split(",")[:2])
            elif f[1] == "state" and f[5] == "26861" and f[7].startswith("unit:pos="):
                ym[t // 1000] = tuple(float(x) for x in f[7][9:].split(" ")[0].split(",")[:2])
            elif f[1] == "state" and f[4] == "59301" and f[7].startswith("aura:on"):
                left = int(f[7].split("left=")[1].split(" ")[0])
                if not up or t - (5000 - left) - up[-1] > 3000:
                    up.append(t - (5000 - left))
            elif f[1] == "state" and f[7].startswith("tank_state:") and "tank=true" in f[7]:
                tank = f[2]
            elif f[1] == "damage" and f[4] == "59302":
                splash[f[3]].append((t, int(f[6] or 0)))
        if not tank:
            continue
        for t in up:
            n["banes"] += 1; s = t // 1000
            for k, name in SLOT.items():
                v = str(int(tank) + k); p = pos[v].get(s) or pos[v].get(s - 1); y = ym.get(s) or ym.get(s - 1)
                if p and y and ((p[0] - y[0]) ** 2 + (p[1] - y[1]) ** 2) ** 0.5 < 11.0:
                    near[name] += 1
                got = sum(a for tt, a in splash[v] if t - 1500 <= tt <= t + 5500)
                if got:
                    hit[name] += 1; worst.append((got, b, lane.rsplit("/", 1)[1], s, name))
print(" ".join(batches), "Utgarde Pinnacle runs:", runs, dict(n))
print("  within 11 yd of Ymiron when Bane goes up:", dict(near))
print("  reached by the reflect during that Bane:  ", dict(hit))
for w in sorted(worst, reverse=True)[:8]:
    print("   ", *w)
