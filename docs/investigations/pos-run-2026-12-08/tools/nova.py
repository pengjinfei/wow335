"""Every Poison Nova (70434) hit on the party: victim, damage, distance to Ick then, and 4 s before (read-only).
usage: python3 nova.py <batch_dir>..."""
import math, subprocess, sys
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
NAME = {1116: "tank", 1117: "priest", 1118: "rogue", 1119: "mage", 1120: "shaman"}


def q(db, sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


def pos(db, a, cond, t):
    r = q(db, f"SELECT detail FROM raidtest_events WHERE attempt_id={a} AND {cond} AND rel_ms<={t} ORDER BY rel_ms DESC LIMIT 1")
    if not r:
        return None
    s = r[0][0].split("pos=")[1] if "pos=" in r[0][0] else r[0][0][4:]
    return tuple(float(x) for x in s.split()[0].split(",")[:2])


for b in sys.argv[1:]:
    for d in sorted(Path(b).glob("realm*/terminal.tsv")):
        n = int(d.parent.name[5:])
        db = "acore_characters" if n == 1 else f"acore_characters{n}"
        a = d.read_text().split("\t")[1]
        for t, g, v in q(db, f"SELECT rel_ms, target_guid, value FROM raidtest_events WHERE attempt_id={a} AND spell_id=70434 "
                             f"AND event_type='damage' AND target_guid IN (1116,1117,1118,1119,1120) ORDER BY rel_ms"):
            t = int(t)
            ick = pos(db, a, "actor_entry=36476 AND detail LIKE 'unit:pos=%'", t)
            me = pos(db, a, f"source_guid={g} AND detail LIKE 'pos:%'", t)
            me4 = pos(db, a, f"source_guid={g} AND detail LIKE 'pos:%'", t - 4500)
            dd = q(db, f"SELECT COUNT(*) FROM raidtest_events WHERE attempt_id={a} AND event_type='death' AND source_guid={g} "
                       f"AND rel_ms BETWEEN {t} AND {t + 100}")[0][0]
            f = lambda p: f"{math.dist(p, ick):.1f}" if p and ick else "?"
            print(f"{Path(b).parent.name[4:]} r{n} {t // 1000}s {NAME[int(g)]} {v} dist={f(me)} 4.5s_before={f(me4)}"
                  f"{' DIED' if dd != '0' else ''}")
