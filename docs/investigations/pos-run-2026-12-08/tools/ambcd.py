"""Second-ambush halves: tank/priest defensive and CC casts, first-20s tank damage, mana at start, outcome (read-only).
usage: python3 ambcd.py <batch_dir>..."""
import re, subprocess, sys, collections
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
CW = "36842"
WATCH = {"498": "DivProt", "642": "DivShield", "48788": "LoH", "633": "LoH", "6940": "HoSac", "33206": "PS",
         "10955": "Shackle", "9484": "Shackle", "9485": "Shackle", "48066": "PWS", "64205": "DivSac", "31821": "AuraM",
         "20925": "HShield", "48952": "HShield", "54428": "Plea", "31884": "AW", "1044": "HoF", "53601": "SacShield"}


def q(db, sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


for b in sys.argv[1:]:
    for d in sorted(Path(b).glob("realm*/terminal.tsv")):
        n = int(d.parent.name[5:])
        db = "acore_characters" if n == 1 else f"acore_characters{n}"
        a = d.read_text().split("\t")[1]
        dmg = [(int(t), e) for t, e in q(db, f"SELECT rel_ms, actor_entry FROM raidtest_events WHERE attempt_id={a} "
                                              f"AND event_type='damage' ORDER BY rel_ms")]
        segs, cur = [], [dmg[0]]
        for x, y in zip(dmg, dmg[1:]):
            if y[0] - x[0] >= 15000:
                segs.append(cur); cur = []
            cur.append(y)
        segs.append(cur)
        for g in segs:
            if not any(e == CW for _, e in g):
                continue
            t0, t1 = g[0][0], g[-1][0] + 5000
            casts = collections.Counter()
            for src, sp, dst in q(db, f"SELECT source_guid, spell_id, target_guid FROM raidtest_events WHERE attempt_id={a} "
                                      f"AND event_type='spell' AND source_guid IN (1116,1117) AND rel_ms BETWEEN {t0} AND {t1}"):
                if sp in WATCH:
                    casts[("T" if src == "1116" else "P") + ":" + WATCH[sp] + (">T" if dst == "1116" and src == "1117" else "")] += 1
            td = q(db, f"SELECT COALESCE(SUM(value),0) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' "
                       f"AND target_guid=1116 AND rel_ms BETWEEN {t0} AND {t0 + 20000}")[0][0]
            mana = q(db, f"SELECT detail FROM raidtest_events WHERE attempt_id={a} AND source_guid=1117 AND detail LIKE 'resource:%' "
                         f"AND rel_ms<={t0} ORDER BY rel_ms DESC LIMIT 1")
            m = re.search(r"power=(\d+)/(\d+)", mana[0][0]) if mana else None
            dead = q(db, f"SELECT MIN(rel_ms) FROM raidtest_events WHERE attempt_id={a} AND event_type='death' AND source_guid=1116 "
                         f"AND rel_ms BETWEEN {t0} AND {t1}")[0][0]
            fw = q(db, f"SELECT COUNT(DISTINCT source_guid) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' "
                       f"AND target_guid=1116 AND actor_entry=36841 AND rel_ms BETWEEN {t0} AND {t0 + 20000}")[0][0]
            print(f"{Path(b).parent.name[4:]:9} r{n} @{t0 // 1000}s tank20s={int(td) // 1000}k fw_on_tank={fw} "
                  f"mana={100 * int(m.group(1)) // int(m.group(2)) if m else '?'}% "
                  f"tank_dead={'-' if dead == 'NULL' else str((int(dead) - t0) // 1000) + 's'} {dict(casts)}")
