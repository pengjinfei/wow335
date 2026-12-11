"""Garfrost fight per realm: duration, deaths with Permafrost stacks / Deep Freeze at death, max stacks per member.
usage: python3 garf.py <batch_dir>..."""
import subprocess, sys, collections
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
NAME = {1116: "tank", 1117: "priest", 1118: "rogue", 1119: "mage", 1120: "shaman"}
GARF = "36494"


def q(db, sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


for b in sys.argv[1:]:
    for d in sorted(Path(b).glob("realm*/terminal.tsv")):
        n = int(d.parent.name[5:])
        db = "acore_characters" if n == 1 else f"acore_characters{n}"
        a = d.read_text().split("\t")[1]
        r = q(db, f"SELECT MIN(rel_ms), MAX(rel_ms) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' "
                  f"AND (actor_entry={GARF} OR spell_id=70336)")
        if r[0][0] == "NULL":
            continue
        t0, t1 = int(r[0][0]), int(r[0][1])
        mx = collections.Counter()
        for g, st in q(db, f"SELECT source_guid, MAX(value) FROM raidtest_events WHERE attempt_id={a} AND spell_id=70336 "
                           f"AND detail LIKE 'aura:on%' AND rel_ms BETWEEN {t0} AND {t1 + 3000} GROUP BY 1"):
            mx[NAME.get(int(g), g)] = int(st)
        dz = []
        for t, s in q(db, f"SELECT rel_ms, source_guid FROM raidtest_events WHERE attempt_id={a} AND event_type='death' "
                          f"AND source_guid IN (1116,1117,1118,1119,1120) AND rel_ms BETWEEN {t0} AND {t1 + 3000}"):
            st = q(db, f"SELECT value FROM raidtest_events WHERE attempt_id={a} AND source_guid={s} AND spell_id=70336 "
                       f"AND detail LIKE 'aura:on%' AND rel_ms<={t} ORDER BY rel_ms DESC LIMIT 1")
            df = q(db, f"SELECT COUNT(*) FROM raidtest_events WHERE attempt_id={a} AND source_guid={s} AND spell_id=72930 "
                       f"AND detail LIKE 'aura:on%' AND rel_ms BETWEEN {int(t) - 15000} AND {t}")[0][0]
            dz.append(f"{NAME[int(s)]}@{(int(t) - t0) // 1000}s stacks={st[0][0] if st else 0} deepfreeze={'y' if df != '0' else 'n'}")
        print(f"{Path(b).parent.name[4:]} r{n}: {(t1 - t0) // 1000}s maxstacks={dict(mx)} deaths: {'; '.join(dz)}")
