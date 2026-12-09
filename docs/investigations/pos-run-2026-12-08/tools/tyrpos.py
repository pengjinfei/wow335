"""Median positions of bots and Tyrannus during first 40 s of the Tyrannus fight (read-only). usage: tyrpos.py <batch>..."""
import subprocess, sys, statistics
from pathlib import Path
MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"; CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
NAME = {"1116": "T", "1117": "P", "1118": "R", "1119": "M", "1120": "S"}
for b in sys.argv[1:]:
    for d in sorted(Path(b).glob("realm*/terminal.tsv")):
        n = int(d.parent.name[5:]); db = "acore_characters" if n == 1 else f"acore_characters{n}"
        term = d.read_text().split("\t"); a = term[1]
        def q(sql):
            out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql], capture_output=True, text=True, check=True).stdout
            return [l.split("\t") for l in out.splitlines() if l]
        r = q(f"SELECT MIN(rel_ms) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' AND actor_entry=36658")
        if r[0][0] == "NULL": continue
        t0 = int(r[0][0])
        pts = {}
        for src, ent, det in q(f"SELECT source_guid, actor_entry, detail FROM raidtest_events WHERE attempt_id={a} AND event_type='state' "
                              f"AND rel_ms BETWEEN {t0} AND {t0 + 40000} AND ((source_guid IN (1116,1117,1118,1119,1120) AND detail LIKE 'pos:%') "
                              f"OR (actor_entry=36658 AND detail LIKE 'unit:pos=%'))"):
            k = "Ty" if ent == "36658" else NAME[src]
            s = det.split("=", 1)[1] if k == "Ty" else det[4:]
            x, y = (float(v) for v in s.split()[0].split(",")[:2])
            pts.setdefault(k, []).append((x, y))
        fw = q(f"SELECT COUNT(DISTINCT source_guid) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' AND actor_entry=36841 AND rel_ms BETWEEN {t0} AND {t0+40000}")[0][0]
        print(f"{Path(b).parent.name[4:]} r{n} {term[2]:6} fw_hitting={fw} " + " ".join(
            f"{k}=({statistics.median(p[0] for p in v):.0f},{statistics.median(p[1] for p in v):.0f})" for k, v in sorted(pts.items())))
