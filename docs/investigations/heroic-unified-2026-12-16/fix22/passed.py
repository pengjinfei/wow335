#!/usr/bin/env python3
"""Violet Hold: squads that got past an idle tank on its way to their portal.

usage: passed.py <data dir holding batch dirs> [batch glob, default *]
A squad: an invader's first engage 15 s or more after the last one. Counted when its victim is not the tank, the tank
was out of combat 1 s before, and the tank stood at least 5 yd nearer the squad's portal than the squad was: it had
walked by them. Prints each, then runs / squads on an idle tank / passed / deaths within 8 s.
"""
import bisect, glob, gzip, json, math, sys
ADDS = {"30661", "30961", "30662", "30962", "30663", "30918", "30664", "30963", "30666", "30667", "30668", "32191"}
PORTALS = dict(NW=(1877.51, 850.104, 44.66), N=(1918.37, 853.437, 47.16), E=(1936.07, 803.198, 53.37),
               SE=(1927.61, 758.436, 51.45), S=(1890.64, 753.471, 48.72), floor=(1908.31, 809.657, 38.70))
runs = idle = passed = dead = 0
for lane in sorted(glob.glob(f"{sys.argv[1]}/{sys.argv[2] if len(sys.argv) > 2 else '*'}/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
            continue
    except (OSError, ValueError, KeyError, IndexError):
        continue
    runs += 1
    tank, pos, comb, eng, deaths = None, [], [], [], []
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8:
            continue
        t = int(c[0]) / 1000
        if c[7].startswith("pos:"):
            if tank is None:
                tank = int(c[2])
            if int(c[2]) == tank:
                pos.append((t,) + tuple(float(v) for v in c[7][4:].split(",")[:3]))
        elif c[7].startswith("resource:") and tank == int(c[2]):
            comb.append((t, "in_combat=true" in c[7]))
        elif c[5] in ADDS and c[7].startswith("creature_engage:") and "victim_member=true" in c[7]:
            f = dict(k.split("=", 1) for k in c[7][16:].split(" ") if "=" in k)
            eng.append((t, tuple(float(v) for v in f["pos"].split(",")[:3]), f.get("victim", "")))
        elif c[1] == "death" and tank is not None and c[2].isdigit() and tank <= int(c[2]) <= tank + 4:
            deaths.append(t)
    last = -99
    for t, at, victim in eng:
        fresh, last = t - last >= 15, t
        i = bisect.bisect_right(comb, (t - 1, True)) - 1
        if not fresh or (i >= 0 and comb[i][1]):
            continue
        idle += 1
        name, d = min(((n, math.dist(at, p)) for n, p in PORTALS.items()), key=lambda x: x[1])
        tp = pos[max(bisect.bisect_right(pos, (t, 9e9, 9e9, 9e9)) - 1, 0)][1:]
        td = math.dist(tp, PORTALS[name])
        if len(victim) > 6 and victim[6] != "a" and td < d - 5:
            died = any(0 <= x - t < 8 for x in deaths)
            passed += 1
            dead += died
            print(f"{'/'.join(lane.split('/')[-2:])} {t:5.0f} s {name:5} squad {d:4.1f} yd from it, tank {td:4.1f} yd, "
                  f"first on {victim[6:7]}{' DIED' if died else ''}")
print(f"runs={runs} squads on an idle tank={idle} passed={passed} deaths={dead}")
