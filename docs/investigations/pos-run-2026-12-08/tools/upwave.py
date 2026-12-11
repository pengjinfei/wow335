"""Upper second-ambush wave (after the tank reaches 930.5,-18): per 5 s, tank pos, distinct melee attackers on tank, coldwraith alive count, tank hp."""
import gzip, sys, math, collections
f = sys.argv[1]
at_up = t0 = None; rows = collections.OrderedDict(); pos = None; hp = None
cw = {}
with gzip.open(f, "rt") as fh:
    for l in fh:
        p = l.rstrip("\n").split("\t")
        if len(p) < 8: continue
        t = int(p[0])
        if p[1] == "state" and p[2] == "1116":
            if p[7].startswith("pos:"):
                pos = p[7][4:]
                if at_up is None:
                    x, y = map(float, pos.split(",")[:2])
                    if math.dist((x, y), (930.5, -18.0)) < 3: at_up = t
            elif p[7].startswith("resource:"):
                hp = p[7].split()[0][len("resource:hp="):]
        if p[1] == "state" and p[6] == "36842" if len(p) > 6 else False: pass
        if at_up and t0 is None and p[1] == "damage" and p[5] in ("36841", "36842") and t > at_up: t0 = t
        if not t0 or t > t0 + 60000: continue
        k = (t - t0) // 5000
        r = rows.setdefault(k, {"att": set(), "pos": None, "hp": None, "dmg": 0, "cwdmg": 0})
        if p[1] == "damage" and p[3] == "1116":
            r["dmg"] += int(p[6] or 0)
            if p[5] in ("36841", "36842"): r["att"].add(p[5] + ":" + p[2])
        if p[1] == "damage" and p[4] == "36842" and p[2] in ("1117","1118","1119","1120","1116"): r["cwdmg"] += int(p[6] or 0)
        r["pos"] = pos; r["hp"] = hp
for k, r in rows.items():
    print(f"+{k*5:3d}s pos={r['pos']} hp={r['hp']} att={len(r['att'])} {sorted(a.split(':')[0] for a in r['att'])} tankdmg={r['dmg']//1000}k dmg_on_cw={r['cwdmg']//1000}k")
