"""Last unit: state per hostile creature (entries given) for an attempt. usage: lastunits.py <db> <attempt> <entry,...>"""
import subprocess, sys
db, a, ents = sys.argv[1:4]
out = subprocess.run(["/opt/homebrew/opt/mysql@8.4/bin/mysql", "--defaults-file=/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf", "-N", "-B", db, "-e",
    f"SELECT e.source_guid, e.actor_entry, e.rel_ms, LEFT(e.detail,200) FROM raidtest_events e JOIN (SELECT source_guid, MAX(id) mid FROM raidtest_events "
    f"WHERE attempt_id={a} AND event_type='state' AND detail LIKE 'unit:%' AND actor_entry IN ({ents}) GROUP BY source_guid) m ON e.id=m.mid"],
    capture_output=True, text=True, check=True).stdout
print(out)
