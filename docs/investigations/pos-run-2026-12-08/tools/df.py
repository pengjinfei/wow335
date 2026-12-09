"""Every Deep Freeze burst (70384): victim, damage, stacks and health just before, auras (read-only).
usage: python3 df.py <batch_dir>..."""
import re, subprocess, sys
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
NAME = {1116: "tank", 1117: "priest", 1118: "rogue", 1119: "mage", 1120: "shaman"}


def q(db, sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


for b in sys.argv[1:]:
    for d in sorted(Path(b).glob("realm*/terminal.tsv")):
        n = int(d.parent.name[5:])
        db = "acore_characters" if n == 1 else f"acore_characters{n}"
        a = d.read_text().split("\t")[1]
        for t, g, v, det in q(db, f"SELECT rel_ms, target_guid, value, detail FROM raidtest_events WHERE attempt_id={a} "
                                  f"AND spell_id=70384 AND event_type='damage' ORDER BY rel_ms"):
            t = int(t)
            st = q(db, f"SELECT value FROM raidtest_events WHERE attempt_id={a} AND source_guid={g} AND spell_id=70336 "
                       f"AND detail LIKE 'aura:on%' AND rel_ms BETWEEN {t - 3000} AND {t} ORDER BY rel_ms DESC LIMIT 1")
            hp = q(db, f"SELECT detail FROM raidtest_events WHERE attempt_id={a} AND source_guid={g} AND detail LIKE 'resource:%' "
                       f"AND rel_ms<={t} ORDER BY rel_ms DESC LIMIT 1")
            m = re.search(r"hp=(\d+)/(\d+)", hp[0][0]) if hp else None
            dd = q(db, f"SELECT COUNT(*) FROM raidtest_events WHERE attempt_id={a} AND event_type='death' AND source_guid={g} "
                       f"AND rel_ms BETWEEN {t} AND {t + 200}")[0][0]
            hits = q(db, f"SELECT COUNT(*) FROM raidtest_events WHERE attempt_id={a} AND spell_id=70384 AND event_type='damage' AND rel_ms={t}")[0][0]
            print(f"{Path(b).parent.name[4:]} r{n} {NAME.get(int(g), g)} dmg={v} stacks={st[0][0] if st else 0} "
                  f"hp={m.group(1) + '/' + m.group(2) if m else '?'} same_ms_hits={hits}{' DIED' if dd != '0' else ''} {det[:60]}")
