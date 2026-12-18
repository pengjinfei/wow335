#!/usr/bin/env python3
"""Bloodthirsty Tundra Wolf fixates (49026) on non-tanks in Utgarde Pinnacle runs, by the victim's class: how low the
victim fell in the 10 s, deaths, and what answered it (fix7).

usage: fixate.py <data dir> <batch> [<batch> ...]        slots: tank +1 priest, +2 rogue, +3 mage, +4 shaman
"""
import collections, glob, gzip, json, statistics, sys

SLOT = {1: "priest", 2: "rogue", 3: "mage", 4: "shaman"}
ANSWER = {"10308": "hammer of justice on the wolf", "10278": "hand of protection", "33206": "pain suppression",
          "48066": "power word: shield", "45438": "ice block", "26669": "evasion"}
root, batches = sys.argv[1], sys.argv[2:]
st = collections.defaultdict(collections.Counter); used = collections.Counter(); dmg = collections.defaultdict(list)
runs = 0
for b in batches:
    for lane in sorted(glob.glob(f"{root}/{b}/realm*")):
        if "up-run" not in json.load(open(lane + "/terminal.json"))["scenario"]:
            continue
        runs += 1
        tank = None; hp = collections.defaultdict(dict); casts = []; deaths = []; sp = []
        dm = collections.defaultdict(list)
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            f = line.rstrip("\n").split("\t")
            if len(f) < 8:
                continue
            t = int(f[0])
            if f[1] == "spell" and f[4] == "49026":
                casts.append((t, f[3], f[2]))
            elif f[1] == "spell" and f[4] in ANSWER:
                sp.append((t, f[2], f[3], f[4]))
            elif f[1] == "state" and f[7].startswith("resource:hp="):
                a, m = f[7][12:].split(" ")[0].split("/"); hp[f[2]][t // 1000] = 100 * int(a) / max(int(m), 1)
            elif f[1] == "state" and f[7].startswith("tank_state:") and "tank=true" in f[7]:
                tank = f[2]
            elif f[1] == "death":
                deaths.append((t, f[2]))
            elif f[1] == "damage":
                dm[f[3]].append((t, int(f[6] or 0), f[2]))
        for t, v, w in casts:
            if v == tank:
                continue
            k = SLOT.get(int(v) - int(tank), "?"); s = t // 1000
            lo = min([hp[v].get(x, 100) for x in range(s, s + 12)] or [100])
            st[k]["n"] += 1; st[k]["<60%"] += lo < 60; st[k]["<40%"] += lo < 40; st[k]["<25%"] += lo < 25
            st[k]["died"] += any(g == v and t <= tt <= t + 12000 for tt, g in deaths)
            dmg[k].append(sum(a for tt, a, src in dm[v] if t <= tt <= t + 10000 and src == w))
            for tt, src, dst, sid in sp:
                if t - 500 <= tt <= t + 10000 and (dst == v or (src == v and sid in ("45438", "26669")) or
                                                   (dst == w and sid == "10308")):
                    used[(k, ANSWER[sid])] += 1
print(" ".join(batches), "Utgarde Pinnacle runs:", runs)
for k in ("priest", "mage", "shaman", "rogue"):
    if dmg[k]:
        print(f"  {k:7s}", dict(st[k]), "wolf damage in the 10 s: median", int(statistics.median(dmg[k])), "max",
              max(dmg[k]))
print("  answers during a fixate:", sorted(used.items()))
