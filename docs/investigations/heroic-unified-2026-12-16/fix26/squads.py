#!/usr/bin/env python3
"""Violet Hold: whom each squad goes for first, by where the tank was and what it was doing.

usage: squads.py <data dir> <batch glob>... [--list]
A squad: an invader's first engage 15 s or more after the last one. Kind by entry: elite (a portal without a keeper,
out once, 10 s after it opens) or keeper's (every 20 s while the keeper lives). The tank 0.3 s before: its distance to
the squad, in combat or not, moving (3 yd in the last 1.2 s) or standing. Per class: squads, first on a non-tank,
that member under 50% within 6 s, dead within 6 s; and squads whose first went for the tank from beyond 22 yd (an
opener: proximity aggro is 20-22 yd; the engage row's own distance, the 1 Hz positions lag a walking tank by 7 yd).
"""
import bisect, collections, glob, gzip, json, math, sys
ELITE = {"30666", "30667", "30668", "32191"}
ADDS = ELITE | {"30661", "30961", "30662", "30962", "30663", "30918", "30664", "30963"}
tot, ex = collections.Counter(), collections.defaultdict(list)
globs = [a for a in sys.argv[2:] if not a.startswith("--")]
for g in globs:
    for lane in sorted(glob.glob(f"{sys.argv[1]}/{g}/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
                continue
        except (OSError, ValueError, KeyError, IndexError):
            continue
        tot["runs"] += 1
        tank, pos, eng, inc, hp = None, collections.defaultdict(list), [], [], collections.defaultdict(list)
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            t = int(c[0]) / 1000
            if c[7].startswith("pos:"):
                m = int(c[2])
                if tank is None:
                    tank = m
                if tank <= m <= tank + 4:
                    pos[m - tank].append((t,) + tuple(float(v) for v in c[7][4:].split(",")[:3]))
            elif c[7].startswith("resource:hp=") and tank is not None and tank <= int(c[2]) <= tank + 4:
                r = int(c[2]) - tank
                if r == 0:
                    inc.append((t, "in_combat=true" in c[7]))
                else:
                    a, b = c[7][12:].split(" ")[0].split("/")
                    hp[r].append((t, int(a) / max(int(b), 1)))
            elif c[5] in ADDS and c[7].startswith("creature_engage:") and "victim_member=true" in c[7]:
                f = dict(k.split("=", 1) for k in c[7][16:].split(" ") if "=" in k)
                eng.append((t, tuple(float(v) for v in f["pos"].split(",")[:3]), int(c[3]), c[5],
                            float(f["victim_dist"])))

        def at(r, when):
            p = pos[r]
            return p[max(bisect.bisect_right(p, (when, 9e9, 9e9, 9e9)) - 1, 0)][1:]

        last = -99
        for t, p, v, entry, reach in eng:
            fresh, last = t - last >= 15, t
            if not fresh:
                continue
            d = math.dist(at(0, t - 0.3), p)
            fighting = inc[max(bisect.bisect_right(inc, (t - 1, True)) - 1, 0)][1] if inc else False
            moving = math.dist(at(0, t - 1.5), at(0, t - 0.3)) > 3
            k = ("elite" if entry in ELITE else "keeper's",
                 "tank on it (8 yd)" if d <= 8 else "tank fighting" if fighting else
                 "tank idle, walking" if moving else "tank idle, standing")
            tot[k + ("n",)] += 1
            r = v - tank
            tot[k + ("far",)] += r == 0 and reach > 22
            if 1 <= r <= 4:
                low = min([f for (x, f) in hp[r] if 0 <= x - t < 6] or [1])
                tot[k + ("nt",)] += 1
                tot[k + ("low",)] += low < 0.5
                tot[k + ("dead",)] += low <= 0
                ex[k].append(f"{'/'.join(lane.split('/')[-2:])} {t:.0f} s: {'TPRMS'[r]} at "
                             f"{math.dist(at(r, t - 0.3), p):.0f} yd, tank at {d:.0f} yd, low {low:.0%}")
print(f"runs={tot['runs']}")
print(f"{'squad':9} {'tank':20} {'squads':>6} {'non-tank first':>15} {'under 50%':>10} {'dead':>5} {'tank from >22 yd':>17}")
for k in sorted({x[:2] for x in tot if len(x) == 3}):
    n = tot[k + ("n",)]
    print(f"{k[0]:9} {k[1]:20} {n:6} {tot[k + ('nt',)]:8} ({100 * tot[k + ('nt',)] / n:3.0f}%) "
          f"{tot[k + ('low',)]:10} {tot[k + ('dead',)]:5} {tot[k + ('far',)]:17}")
    if "--list" in sys.argv:
        for e in ex[k]:
            print("     ", e)
