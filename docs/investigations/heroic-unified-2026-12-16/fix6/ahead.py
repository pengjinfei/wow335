#!/usr/bin/env python3
"""Members left ahead of the tank as it walks a pull back (fix6 item 1).

usage: [SCEN=uk,dtk] ahead.py <data dir> <batch> [<batch> ...] [-v]

A pull: a creature engages on the tank from RANGED yd or more (creature_engage, victim = the tank), no other such
engagement in the 10 s before. The tank walked it back when it stands BACK yd or more from where it stood, AFTER
seconds later. A member is "ahead" when it is then nearer the creature's spot than the tank by AHEAD yd or more:
between the pack and the tank, or still at the firing point. Counted per pull and per member; -v lists each.
Also: members hit in melee within 10 s of such a pull while ahead.
"""
import collections, glob, gzip, json, math, os, re, sys

RANGED, BACK, AFTER, AHEAD = 20.0, 10.0, 3, 8.0
args = [a for a in sys.argv[1:] if a != "-v"]
verbose = "-v" in sys.argv
root, batches = args[0], args[1:]
tot = collections.Counter(); per = collections.defaultdict(collections.Counter)
for b in batches:
    for lane in sorted(glob.glob(f"{root}/{b}/realm*")):
        term = json.load(open(lane + "/terminal.json")); scen = term["scenario"].replace("heroic-", "").split("-run")[0]
        if os.environ.get("SCEN") and scen not in os.environ["SCEN"].split(","):
            continue
        tot["runs"] += 1
        pos = collections.defaultdict(dict)  # guid -> second -> (x, y, z)
        tank, engages, melee = None, [], []
        for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
            f = line.rstrip("\n").split("\t")
            if len(f) < 8:
                continue
            t = int(f[0])
            if f[1] == "state":
                if f[7].startswith("pos:"):
                    pos[f[2]][t // 1000] = tuple(map(float, f[7][4:].split(",")))
                elif f[7].startswith("tank_state:") and "tank=true" in f[7]:
                    tank = f[2]
                elif f[7].startswith("creature_engage:"):
                    m = re.search(r"victim_dist=([\d.]+) pos=([-\d.]+),([-\d.]+),([-\d.]+)", f[7])
                    if m:
                        engages.append((t, f[3], float(m.group(1)), tuple(map(float, m.groups()[1:]))))
            elif f[1] == "damage" and f[4] == "0" and int(f[6] or 0) > 0:
                melee.append((t, f[3]))
        last = -1e9
        for t, victim, vdist, cpos in engages:
            if victim != tank or vdist < RANGED:
                continue
            if t - last < 10000:
                continue
            last = t
            s = t // 1000
            p0, p1 = pos[tank].get(s), pos[tank].get(s + AFTER)
            if not p0 or not p1:
                continue
            tot["ranged pulls"] += 1; per[scen]["ranged pulls"] += 1
            if math.dist(p0, p1) < BACK:
                continue
            tot["walked back"] += 1; per[scen]["walked back"] += 1
            ahead = [g for g in pos if g != tank and pos[g].get(s + AFTER) and
                     math.dist(pos[g][s + AFTER], cpos) + AHEAD <= math.dist(p1, cpos)]
            if ahead:
                tot["pulls with a member ahead"] += 1; per[scen]["pulls with a member ahead"] += 1
                tot["members ahead"] += len(ahead); per[scen]["members ahead"] += len(ahead)
                hit = {g for mt, g in melee if g in ahead and t <= mt <= t + 10000}
                tot["ahead and hit in melee"] += len(hit); per[scen]["ahead and hit in melee"] += len(hit)
                if verbose:
                    print(f"  {lane[len(root) + 1:]} {scen} t={s}s ahead={len(ahead)} hit={len(hit)} "
                          f"tank back {math.dist(p0, p1):.0f} yd")
print(" ".join(batches), dict(tot))
for scen in sorted(per):
    print(f"  {scen:8s}", dict(per[scen]))
