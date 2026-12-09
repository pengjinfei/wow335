"""First interactions between party and Fallen Warriors during Tyrannus (read-only). usage: fwfirst.py <batch> <realm>"""
import subprocess, sys
from pathlib import Path
MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"; CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
NAME = {"1116": "tank", "1117": "priest", "1118": "rogue", "1119": "mage", "1120": "shaman"}
b, n = sys.argv[1], int(sys.argv[2])
db = "acore_characters" if n == 1 else f"acore_characters{n}"
a = (Path(b) / f"realm{n}/terminal.tsv").read_text().split("\t")[1]
def q(sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql], capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]
t0 = int(q(f"SELECT MIN(rel_ms) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' AND actor_entry=36658")[0][0])
print("tyr first dmg", t0)
rows = q(f"SELECT rel_ms, event_type, source_guid, target_guid, spell_id, actor_entry, value, LEFT(detail,90) FROM raidtest_events WHERE attempt_id={a} "
         f"AND rel_ms BETWEEN {t0 - 30000} AND {t0 + 40000} AND (actor_entry=36841 OR (event_type='damage' AND target_guid IN "
         f"(SELECT DISTINCT source_guid FROM raidtest_events WHERE attempt_id={a} AND actor_entry=36841))) ORDER BY rel_ms LIMIT 60")
for r in rows:
    r[2] = NAME.get(r[2], r[2]); r[3] = NAME.get(r[3], r[3])
    print(int(r[0]) - t0, *r[1:])
