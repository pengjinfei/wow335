"""Every Pain Suppression (33206) cast per realm: when, on whom, the target's health then (read-only).
usage: python3 ps.py <batch_dir>"""
import re, subprocess, sys
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
NAME = {1116: "tank", 1117: "priest", 1118: "rogue", 1119: "mage", 1120: "shaman"}


def q(db, sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


for d in sorted(Path(sys.argv[1]).glob("realm*/terminal.tsv")):
    n = int(d.parent.name[5:])
    db = "acore_characters" if n == 1 else f"acore_characters{n}"
    a = d.read_text().split("\t")[1]
    out = []
    for t, dst in q(db, f"SELECT rel_ms, target_guid FROM raidtest_events WHERE attempt_id={a} AND event_type='spell' "
                        f"AND spell_id=33206 ORDER BY rel_ms"):
        hp = q(db, f"SELECT detail FROM raidtest_events WHERE attempt_id={a} AND source_guid={dst} AND detail LIKE 'resource:%' "
                   f"AND rel_ms<={t} ORDER BY rel_ms DESC LIMIT 1")
        m = re.search(r"hp=(\d+)/(\d+)", hp[0][0]) if hp else None
        pct = f"{100 * int(m.group(1)) // int(m.group(2))}%" if m else "?"
        out.append(f"{int(t) // 1000}s>{NAME.get(int(dst), dst)}@{pct}")
    print(f"realm{n}: {len(out)} casts " + " ".join(out))
