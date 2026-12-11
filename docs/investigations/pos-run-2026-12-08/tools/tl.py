"""Per-second tank/healer timeline for one fight window (read-only).
usage: python3 tl.py <db> <attempt> <from_ms> <to_ms>"""
import math, re, subprocess, sys, collections

db, attempt, t0, t1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
TANK, HEAL = 1116, 1117


def q(sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


rows = q(f"SELECT rel_ms, event_type, source_guid, target_guid, spell_id, actor_entry, value, detail FROM raidtest_events "
         f"WHERE attempt_id={attempt} AND rel_ms BETWEEN {t0} AND {t1} ORDER BY rel_ms, id")
sec = collections.defaultdict(lambda: dict(thp="", dmg=0, melee=0, heal=0, hacts=[], hpos=None, tpos=None, hcast=[],
                                           tcast=[], haura=set(), hmana="", hhp=""))
for t, et, src, dst, spell, ent, val, det in rows:
    s = (int(t) - t0) // 1000
    b = sec[s]
    src, dst, val = int(src), int(dst), int(val)
    if et == "damage" and dst == TANK:
        b["dmg"] += val
        if spell == "0":
            b["melee"] += val
    elif et == "spell" and src == TANK and spell in ("498", "48788", "6940", "54428", "31884", "20925", "48952"):
        b["tcast"].append(spell)
    elif et == "spell" and src == HEAL:
        b["hcast"].append(f"{spell}>{'T' if dst == TANK else dst}")
    elif et == "state":
        if det.startswith("heal:") and dst == TANK:
            b["heal"] += val
        elif det.startswith("resource:") and src == TANK:
            b["thp"] = re.search(r"hp=(\d+)/", det).group(1)
        elif det.startswith("resource:") and src == HEAL:
            b["hmana"] = re.search(r"power=(\d+)/", det).group(1)
            b["hhp"] = re.search(r"hp=(\d+)/", det).group(1)
        elif det.startswith("pos:") and src in (TANK, HEAL):
            p = tuple(float(x) for x in det[4:].split(","))
            b["tpos" if src == TANK else "hpos"] = p
        elif det.startswith("heal_actions:") and src == HEAL:
            b["hacts"] += [a.split(" - ")[0][2:] + ("" if a.endswith("OK") else "~" + a.rsplit(" - ", 1)[1][:3])
                           for a in det.split("|") if a.startswith("A:") and " - " in a and not a.endswith(("PREREQ", "USELESS"))]
        elif det.startswith("aura:on") and dst == HEAL and "harmful=true" in det:
            b["haura"].add(spell)
print("s  tankHP  dmg(melee)  healT  dist healerHP/mana  healer casts | healer actions (non-OK marked ~) | auras")
for s in sorted(sec):
    b = sec[s]
    d = math.dist(b["tpos"], b["hpos"]) if b["tpos"] and b["hpos"] else None
    print(f"{s:3d} {b['thp']:>6} {b['dmg']:6d}({b['melee']:5d}) {b['heal']:5d} {'' if d is None else f'{d:5.1f}'} "
          f"{b['hhp']}/{b['hmana']} {','.join(b['hcast'])} {('T:' + ','.join(b['tcast'])) if b['tcast'] else ''}"
          f" | {' '.join(dict.fromkeys(b['hacts']))} | {','.join(sorted(b['haura']))}")
