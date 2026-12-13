"""First victim of named spawns per run: who each mob attacked first and how far the tank stood then.

usage: firsthit.py <spawn set> <realm dir>...      spawn sets: forge2 (packs 206/214/222), room1 (packs 114/118)
Prints per run: spawn, t, first victim guid (1051 = tank), tank distance to the mob. Summary: non-tank first victims
with the tank > 25 yd away (the forge-room wander deaths), and tank-to-mob distance at the first 114/118 engage
(< 6 yd = body pull, no ranged pull).
"""
import gzip, math, sys

SETS = dict(
    forge2={"206 Metalworker": (331.6, 0.8), "214 Forge Master": (347.6, 4.6), "222 Metalworker": (334.3, 18.6)},
    room1={"114 Metalworker": (264.4, -59.7), "114 Weaponsmith a": (258.0, -66.9), "114 Weaponsmith b": (267.3, -61.2),
           "118 Metalworker": (256.1, -40.8), "118 Metalworker b": (254.0, -27.7)},
)
spawns = SETS[sys.argv[1]]
far_nontank = runs = 0
for d in sys.argv[2:]:
    runs += 1
    ids, first, tank = {}, {}, {}
    for line in gzip.open(d + "/events.tsv.gz", "rt"):
        r = line.rstrip("\n").split("\t")
        if r[1] != "state":
            continue
        if r[2] == "1051" and r[7].startswith("pos:"):
            tank[int(r[0]) // 1000] = tuple(map(float, r[7][4:].split(",")))[:2]
        if not r[7].startswith("unit:"):
            continue
        f = dict(kv.split("=", 1) for kv in r[7][5:].split() if "=" in kv)
        pos = tuple(map(float, f["pos"].split(",")))[:2]
        if r[2] not in ids and f.get("combat") == "false":
            for name, p in spawns.items():
                if math.dist(pos, p) < 1.5:
                    ids[r[2]] = name
        name = ids.get(r[2])
        if name and name not in first and "t1" in f:
            t = int(r[0]) // 1000
            victim = f["t1"].split(":")[0]
            tp = tank.get(t) or tank.get(t - 1)
            first[name] = (t, victim, round(math.dist(tp, pos), 1) if tp else None)
    out = []
    for name, (t, v, dist) in sorted(first.items(), key=lambda x: x[1][0]):
        out.append(f"{name}@{t}s->{'TANK' if v == '1051' else v} tank {dist}yd")
        if v != "1051" and dist is not None and dist > 25:
            far_nontank += 1
    print(d.split("investigations/")[-1], "|", "; ".join(out))
print(f"runs {runs}: non-tank first victim with tank > 25 yd: {far_nontank}")
