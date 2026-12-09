"""Every party death per realm: time, who, route along, last damage source (read-only).
usage: python3 deaths.py <batch_dir>"""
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
    term = d.read_text().strip().split("\t")
    a = term[1]
    out = []
    for t, s in q(db, f"SELECT rel_ms, source_guid FROM raidtest_events WHERE attempt_id={a} AND event_type='death' "
                      f"AND source_guid IN (1116,1117,1118,1119,1120) ORDER BY rel_ms"):
        rp = q(db, f"SELECT detail FROM raidtest_events WHERE attempt_id={a} AND detail LIKE 'route_progress:%' "
                   f"AND rel_ms<={t} ORDER BY rel_ms DESC LIMIT 1")
        along = re.search(r"along=(\d+)", rp[0][0]).group(1) if rp else "?"
        hits = q(db, f"SELECT e.actor_entry, COALESCE(c.name,'?'), e.spell_id, SUM(e.value) FROM raidtest_events e "
                     f"LEFT JOIN acore_world.creature_template c ON c.entry=e.actor_entry WHERE e.attempt_id={a} "
                     f"AND e.event_type='damage' AND e.target_guid={s} AND e.rel_ms BETWEEN {int(t) - 6000} AND {t} "
                     f"GROUP BY 1,2,3 ORDER BY 4 DESC LIMIT 3")
        out.append(f"  {int(t) // 1000}s {NAME[int(s)]} along={along} last6s: " +
                   ", ".join(f"{nm}/{sp}={v}" for e, nm, sp, v in hits))
    print(f"realm{n} {term[2] if len(term) > 2 else ''} deaths={len(out)}")
    print("\n".join(out))
