#!/usr/bin/env python3
"""Violet Hold, every portal: who stood how near it 2 s before a squad of invaders stepped out, and whom they went for.

usage: vhwave.py <data dir holding batch dirs> [batch glob, default *] [--list]
A squad: an invader's first engage within 14 yd of a portal, 15 s or more after the last one there. Per squad, 2 s
before: the tank in combat or not and its distance to the portal, the others' distances, the healer in combat or
not. TOTAL per (portal, tank fighting or not): squads, those with a non-tank within 23 yd, those with the healer
within 23 yd, those whose first victim was not the tank, deaths within 8 s.
"""
import bisect, collections, glob, gzip, json, math, sys
ADDS = {"30661", "30961", "30662", "30962", "30663", "30918", "30664", "30963", "30666", "30667", "30668", "32191"}
PORTALS = dict(NW=(1877.51, 850.104, 44.66), N=(1918.37, 853.437, 47.16), E=(1936.07, 803.198, 53.37),
               SE=(1927.61, 758.436, 51.45), S=(1890.64, 753.471, 48.72), floor=(1908.31, 809.657, 38.70))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
tot = collections.defaultdict(collections.Counter)
for lane in sorted(glob.glob(f"{args[0]}/{args[1] if len(args) > 1 else '*'}/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
            continue
    except (OSError, ValueError, KeyError, IndexError):
        continue
    tank, pos, comb, eng, deaths = None, collections.defaultdict(list), collections.defaultdict(list), [], []
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8:
            continue
        t = int(c[0]) / 1000
        if c[7].startswith("pos:"):
            g = int(c[2])
            if tank is None:
                tank = g
            if tank <= g <= tank + 4:
                pos[g - tank].append((t,) + tuple(float(v) for v in c[7][4:].split(",")[:3]))
        elif c[7].startswith("resource:") and tank is not None and tank <= int(c[2]) <= tank + 4:
            comb[int(c[2]) - tank].append((t, "in_combat=true" in c[7]))
        elif c[5] in ADDS and c[7].startswith("creature_engage:") and "victim_member=true" in c[7]:
            f = dict(k.split("=", 1) for k in c[7][16:].split(" ") if "=" in k)
            at = tuple(float(v) for v in f["pos"].split(",")[:3])
            name, d = min(((n, math.dist(at, p)) for n, p in PORTALS.items()), key=lambda x: x[1])
            if d < 14:
                eng.append((t, name, f.get("victim", "")))
        elif c[1] == "death" and tank is not None and c[2].isdigit() and tank <= int(c[2]) <= tank + 4:
            deaths.append(t)
    last = {}
    for t, name, victim in eng:
        fresh = t - last.get(name, -99) >= 15
        last[name] = t
        if not fresh:
            continue
        P = PORTALS[name]
        def at(r):
            p = pos[r]
            return p[max(bisect.bisect_right(p, (t - 2, 9e9, 9e9, 9e9)) - 1, 0)][1:]
        def fighting(r):
            i = bisect.bisect_right(comb[r], (t - 2, True)) - 1
            return i >= 0 and comb[r][i][1]
        td = math.dist(at(0), P)
        od = [round(math.dist(at(r), P)) for r in (1, 2, 3, 4)]
        key = (name, "tank fighting" if fighting(0) else "tank idle")
        offtank = len(victim) > 6 and victim[6] != "a"
        died = any(0 <= d - t < 8 for d in deaths)
        tot[key]["squads"] += 1
        tot[key]["other<23"] += min(od) < 23
        tot[key]["healer<23"] += od[0] < 23
        tot[key]["healer idle"] += not fighting(1)
        tot[key]["first on non-tank"] += offtank
        tot[key]["deaths"] += died
        if "--list" in sys.argv and (min(od) < 23 or offtank or died):
            print(f"{'/'.join(lane.split('/')[-2:])} {t:5.0f} s {name:5} {key[1]:13} tank {td:4.1f} yd, healer {od[0]}"
                  f"{'' if fighting(1) else ' (idle)'}, others {sorted(od[1:])}, first on {victim[6:7] or '?'}{' DIED' if died else ''}")
keys = ["squads", "other<23", "healer<23", "healer idle", "first on non-tank", "deaths"]
for key in sorted(tot):
    print(f"{key[0]:5} {key[1]:13} " + " ".join(f"{k}={tot[key][k]}" for k in keys))
allc = collections.Counter()
for c in tot.values():
    allc.update(c)
print("TOTAL " + " ".join(f"{k}={allc[k]}" for k in keys))
