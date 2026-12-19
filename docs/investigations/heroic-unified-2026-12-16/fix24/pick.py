#!/usr/bin/env python3
"""Violet Hold: whom each squad of invaders goes for first, and what it costs.
usage: pick.py <data dir> [batch glob] [--list]
A squad: invader engages on a party member 15 s or more after the previous invader engage. Per squad: the first victim
(tank or not), its distance, the distance of the nearest member; then within 6 s the damage invaders did to non-tanks,
the lowest health fraction of a non-tank, deaths."""
import bisect, collections, glob, gzip, json, sys
ADDS = {"30661", "30961", "30662", "30962", "30663", "30918", "30664", "30963", "30666", "30667", "30668", "32191"}
args = [a for a in sys.argv[1:] if not a.startswith("--")]
tot = collections.Counter(); runs = 0; dists = []
for lane in sorted(glob.glob(f"{args[0]}/{args[1] if len(args) > 1 else '*'}/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
            continue
    except (OSError, ValueError, KeyError, IndexError):
        continue
    runs += 1
    tank, eng, dmg, deaths, hp, comb = None, [], [], [], collections.defaultdict(list), []
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8:
            continue
        t = int(c[0]) / 1000
        if c[7].startswith("pos:") and tank is None:
            tank = int(c[2])
        elif c[7].startswith("resource:hp=") and tank is not None and tank <= int(c[2]) <= tank + 4:
            a, b = c[7][12:].split(" ")[0].split("/")
            hp[int(c[2]) - tank].append((t, int(a) / max(int(b), 1)))
            if int(c[2]) == tank:
                comb.append((t, "in_combat=true" in c[7]))
        elif c[5] in ADDS and c[7].startswith("creature_engage:") and "victim_member=true" in c[7]:
            f = dict(k.split("=", 1) for k in c[7][16:].split(" ") if "=" in k)
            eng.append((t, f.get("victim", ""), float(f["victim_dist"]), float(f.get("nearest_member", -1)), int(c[3])))
        elif c[1] == "damage" and c[5] in ADDS and tank is not None and c[3].isdigit() and tank < int(c[3]) <= tank + 4:
            dmg.append((t, int(c[3]) - tank, int(c[6])))
        elif c[1] == "death" and tank is not None and c[2].isdigit() and tank <= int(c[2]) <= tank + 4:
            deaths.append((t, int(c[2]) - tank))
    last = -99
    for t, victim, vd, nd, vg in eng:
        fresh = t - last >= 15
        last = t
        if not fresh:
            continue
        off = vg != tank
        i = bisect.bisect_right(comb, (t - 1, True)) - 1
        tfight = i >= 0 and comb[i][1]
        taken = sum(a for (x, r, a) in dmg if 0 <= x - t < 6)
        low = min([f for r in (1, 2, 3, 4) for (x, f) in hp[r] if 0 <= x - t < 6] or [1])
        died = [r for (x, r) in deaths if 0 <= x - t < 6 and r]
        tot["squads"] += 1
        tot["first on non-tank"] += off
        tot["first on non-tank, skipped a nearer member by 5 yd"] += off and vd - nd > 5
        tot["first on non-tank, tank fighting"] += off and tfight
        tot["non-tank under 50% within 6 s"] += low < 0.5
        tot["non-tank deaths within 6 s"] += len(died)
        if off:
            dists.append(vd)
        if "--list" in sys.argv and (off or low < 0.5 or died):
            print(f"{'/'.join(lane.split('/')[-2:])} {t:6.1f} s first on {'abcde'[vg - tank] if 0 <= vg - tank < 5 else '?'} at {vd:4.1f} yd (nearest {nd:4.1f}), "
                  f"tank {'fighting' if tfight else 'idle'}, non-tanks took {taken}, low {low:.0%}{' DIED ' + str(died) if died else ''}")
print(f"runs={runs} " + " ".join(f"[{k}]={v}" for k, v in tot.items()))
if dists:
    dists.sort(); print("first-victim distance when non-tank: min %.1f median %.1f max %.1f" % (dists[0], dists[len(dists)//2], dists[-1]))
