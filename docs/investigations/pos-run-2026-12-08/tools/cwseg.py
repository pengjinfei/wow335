"""Every Coldwraith fight per realm (second ambush lower / upper), read-only.
usage: python3 cwseg.py <batch_dir>"""
import subprocess, sys
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
CW, PARTY = "36842", {1116, 1117, 1118, 1119, 1120}


def q(db, sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


for d in sorted(Path(sys.argv[1]).glob("realm*/terminal.tsv")):
    n = int(d.parent.name[5:])
    db = "acore_characters" if n == 1 else f"acore_characters{n}"
    a = d.read_text().split("\t")[1]
    dmg = [(int(t), int(s), e) for t, s, e in q(db, f"SELECT rel_ms, source_guid, actor_entry FROM raidtest_events "
                                                    f"WHERE attempt_id={a} AND event_type='damage' ORDER BY rel_ms")]
    segs, cur = [], [dmg[0]]
    for x, y in zip(dmg, dmg[1:]):
        if y[0] - x[0] >= 15000:
            segs.append(cur); cur = []
        cur.append(y)
    segs.append(cur)
    out = []
    for g in segs:
        cws = sorted({s for t, s, e in g if e == CW})
        if not cws:
            continue
        t0, t1 = g[0][0], g[-1][0] + 5000
        y = q(db, f"SELECT AVG(CAST(SUBSTRING_INDEX(SUBSTRING_INDEX(detail,',',2),',',-1) AS DECIMAL(8,1))) FROM raidtest_events "
                  f"WHERE attempt_id={a} AND source_guid IN ({','.join(map(str, cws))}) AND detail LIKE 'unit:pos=%' AND rel_ms BETWEEN {t0} AND {t1}")[0][0]
        where = "upper" if y != "NULL" and float(y) < -10 else "lower"
        dead_cw = q(db, f"SELECT COUNT(DISTINCT source_guid) FROM raidtest_events WHERE attempt_id={a} AND rel_ms BETWEEN {t0} AND {t1} "
                        f"AND source_guid IN ({','.join(map(str, cws))}) AND detail LIKE 'unit:%alive=false%'")[0][0]
        deaths = q(db, f"SELECT COUNT(*) FROM raidtest_events WHERE attempt_id={a} AND event_type='death' AND rel_ms BETWEEN {t0} AND {t1} "
                       f"AND source_guid IN (1116,1117,1118,1119,1120)")[0][0]
        out.append(f"{where}@{t0 // 1000}s {(t1 - t0) // 1000}s cw_dead={dead_cw}/{len(cws)} party_deaths={deaths}")
    print(f"realm{n}: " + " | ".join(out))
