"""Bot positions every 5 s from 60 s before to 15 s after Tyrannus' first hit (read-only). usage: prepos.py <batch> <realm>"""
import subprocess, sys
from pathlib import Path
MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"; CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
NAME = {"1116": "T", "1117": "P", "1118": "R", "1119": "M", "1120": "S"}
b, n = sys.argv[1], int(sys.argv[2]); db = "acore_characters" if n == 1 else f"acore_characters{n}"
a = (Path(b) / f"realm{n}/terminal.tsv").read_text().split("\t")[1]
def q(sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql], capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]
t0 = int(q(f"SELECT MIN(rel_ms) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' AND actor_entry=36658")[0][0])
rows = {}
for t, src, ent, det in q(f"SELECT rel_ms, source_guid, actor_entry, detail FROM raidtest_events WHERE attempt_id={a} AND event_type='state' "
                          f"AND rel_ms BETWEEN {t0-60000} AND {t0+15000} AND ((source_guid IN (1116,1117,1118,1119,1120) AND detail LIKE 'pos:%') "
                          f"OR (actor_entry=36658 AND detail LIKE 'unit:pos=%'))"):
    k = "Ty" if ent == "36658" else NAME[src]
    s = det.split("=", 1)[1] if k == "Ty" else det[4:]
    x, y = (float(v) for v in s.split()[0].split(",")[:2])
    rows.setdefault((int(t) - t0) // 5000 * 5, {})[k] = f"{x:.0f},{y:.0f}"
for s in sorted(rows):
    print(f"{s:4d}", " ".join(f"{k}={v}" for k, v in sorted(rows[s].items())))
