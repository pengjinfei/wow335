#!/usr/bin/env python3
"""Violet Hold: a squad steps out onto a tank holding its portal and goes for someone who was waiting off the portal
3 s earlier and walked in. usage: walkin.py <data dir> [batch glob] [--list]
A squad as in fix21/vhwave.py (first engage within 14 yd of a portal, 15 s after the last there). Counted when the tank
stood within 10 yd of that portal 3 s before, and the first victim is not the tank, was 20 yd or more from the portal
3 s before and is within 15 yd of it at the engage. Split by the victim: healer (walks in for a wounded tank, by
design) or damage dealer."""
import bisect, collections, glob, gzip, json, math, sys
ADDS = {"30661", "30961", "30662", "30962", "30663", "30918", "30664", "30963", "30666", "30667", "30668", "32191"}
PORTALS = dict(NW=(1877.51, 850.104, 44.66), N=(1918.37, 853.437, 47.16), E=(1936.07, 803.198, 53.37),
               SE=(1927.61, 758.436, 51.45), S=(1890.64, 753.471, 48.72), floor=(1908.31, 809.657, 38.70))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
tot = collections.Counter()
for lane in sorted(glob.glob(f"{args[0]}/{args[1] if len(args) > 1 else '*'}/realm*")):
    try:
        if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "vh":
            continue
    except (OSError, ValueError, KeyError, IndexError):
        continue
    tot["runs"] += 1
    tank, pos, eng, hp = None, collections.defaultdict(list), [], collections.defaultdict(list)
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
        elif c[7].startswith("resource:hp=") and tank is not None and tank < int(c[2]) <= tank + 4:
            a, b = c[7][12:].split(" ")[0].split("/")
            hp[int(c[2]) - tank].append((t, int(a) / max(int(b), 1)))
        elif c[5] in ADDS and c[7].startswith("creature_engage:") and "victim_member=true" in c[7]:
            f = dict(k.split("=", 1) for k in c[7][16:].split(" ") if "=" in k)
            at = tuple(float(v) for v in f["pos"].split(",")[:3])
            name, d = min(((n, math.dist(at, p)) for n, p in PORTALS.items()), key=lambda x: x[1])
            if d < 14:
                eng.append((t, name, int(c[3])))
    last = {}
    for t, name, vg in eng:
        fresh = t - last.get(name, -99) >= 15
        last[name] = t
        if not fresh:
            continue
        tot["squads"] += 1
        r = vg - tank
        if not 1 <= r <= 4:
            continue
        P = PORTALS[name]
        def at(role, when):
            p = pos[role]
            return p[max(bisect.bisect_right(p, (when, 9e9, 9e9, 9e9)) - 1, 0)][1:]
        if math.dist(at(0, t - 3), P) > 10 or math.dist(at(r, t - 3), P) < 20 or math.dist(at(r, t + 0.5), P) > 15:
            continue
        low = min([f for (x, f) in hp[r] if 0 <= x - t < 6] or [1])
        kind = "healer" if r == 1 else "damage dealer"
        tot[f"walked in, {kind}"] += 1
        tot[f"walked in, {kind}, under 50%"] += low < 0.5
        if "--list" in sys.argv:
            print(f"{'/'.join(lane.split('/')[-2:])} {t:6.1f} s {name:5} {kind} {'abcde'[r]} from {math.dist(at(r, t - 3), P):.0f} yd, low {low:.0%}")
print(" ".join(f"[{k}]={v}" for k, v in tot.items()))
