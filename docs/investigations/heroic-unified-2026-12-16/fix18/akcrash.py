#!/usr/bin/env python3
"""Ahn'kahet, Forgotten One's Shadow Crash (60848 -> 60849, 10 yd): who was hit, and what they did between launch and landing.

usage: akcrash.py <batch dir>... [--list]
Per crash (launch = the cast event with its dst, landing = the 60849 damage or launch + the median flight): each
non-tank's distance to the landing point at launch and at landing, in combat or not at launch, the number of "ak-dodge"
lines the bot logged for that centre, and the damage taken. A member is "in" within 11.5 yd (10 yd + 1.5 yd reach).
Classes of a hit: "no dodge, out of combat at launch", "no dodge, in combat", "dodged and came back" (was out at some
sample in between), "dodged, never out".
"""
import bisect, collections, glob, gzip, json, math, re, sys
IN = 11.5
show = "--list" in sys.argv
tot = collections.Counter()
for batch in [a for a in sys.argv[1:] if not a.startswith("--")]:
    for lane in sorted(glob.glob(batch + "/realm*")):
        try:
            if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "ak":
                continue
        except (OSError, ValueError, KeyError, IndexError):
            continue
        tank, pos, comb, casts, dmg, names = None, collections.defaultdict(list), collections.defaultdict(list), [], [], {}
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            f = line.rstrip("\n").split("\t")
            if len(f) < 8:
                continue
            t = int(f[0]) / 1000
            if f[7].startswith("pos:") and f[5] in ("0", ""):
                g = int(f[2])
                if tank is None:
                    tank = g
                if tank <= g <= tank + 4:
                    pos[g - tank].append((t,) + tuple(float(v) for v in f[7][4:].split(",")[:2]))
            elif f[7].startswith("resource:") and tank is not None and f[2].isdigit() and tank <= int(f[2]) <= tank + 4:
                comb[int(f[2]) - tank].append((t, "in_combat=true" in f[7]))
            elif f[4] == "60848" and f[1] == "spell":
                m = re.search(r"dst=([-\d.]+),([-\d.]+)", f[7])
                if m:
                    casts.append([t, float(m[1]), float(m[2]), f[2], None, {}])
            elif f[4] == "60849" and f[1] == "damage" and tank is not None and f[3].isdigit():
                for c in reversed(casts):
                    if c[3] == f[2] and 0 < t - c[0] < 12:
                        c[4] = t
                        if tank < int(f[3]) <= tank + 4:
                            c[5][int(f[3]) - tank] = int(f[6])
                        break
        dodge = collections.Counter()
        for line in gzip.open(lane + "/Playerbots.txt.gz", "rt", errors="replace"):
            if "ak-dodge" in line:
                m = re.search(r"bot=\w{6}(\w)\w* .*centre=\(([-\d.]+),([-\d.]+)\)", line)
                if m:
                    dodge["abcde".index(m[1]), round(float(m[2])), round(float(m[3]))] += 1
        def at(r, t):
            p = pos[r]
            i = bisect.bisect_right(p, (t, 9e9, 9e9)) - 1
            if i < 0:
                return p[0][1:]
            if i + 1 < len(p) and p[i + 1][0] - p[i][0] < 3:
                k = (t - p[i][0]) / (p[i + 1][0] - p[i][0])
                return (p[i][1] + k * (p[i + 1][1] - p[i][1]), p[i][2] + k * (p[i + 1][2] - p[i][2]))
            return p[i][1:]
        tot["runs"] += 1
        for t0, x, y, _, t1, hits in casts:
            land = t1 or t0 + 5.1
            tot["crashes"] += 1
            tot["crashes that hit a non-tank"] += bool(hits)
            for r in (1, 2, 3, 4):
                d0, d1 = math.dist(at(r, t0), (x, y)), math.dist(at(r, land), (x, y))
                i = bisect.bisect_right(comb[r], (t0, True)) - 1
                fought = i >= 0 and comb[r][i][1]
                lines = sum(n for (b, cx, cy), n in dodge.items() if b == r and abs(cx - x) <= 1 and abs(cy - y) <= 1)
                out = max(math.dist(at(r, t0 + k * (land - t0) / 8), (x, y)) for k in range(9)) > IN
                if d0 > IN and r not in hits:
                    continue
                tot["members in at launch or hit"] += 1
                if r in hits:
                    kind = ("dodged and came back" if out else "dodged, never out") if lines else \
                           ("no dodge, in combat" if fought else "no dodge, out of combat at launch")
                    if d0 > IN and not lines:
                        kind = "walked in"
                    tot["hit: " + kind] += 1
                else:
                    tot["safe: " + ("dodged" if lines else "left without a dodge")] += 1
                if show and r in hits:
                    print(f"{lane.split('/')[-2]}/{lane.split('/')[-1]} {t0:6.0f} s flight {land - t0:4.1f} centre ({x:.0f},{y:.0f}) "
                          f"{'TPRMS'[r]} at launch {d0:4.1f} yd {'C' if fought else '-'} at landing {d1:4.1f} yd dodge lines {lines} hit {hits[r]}")
print("TOTAL " + " | ".join(f"{k}={v}" for k, v in sorted(tot.items())))
