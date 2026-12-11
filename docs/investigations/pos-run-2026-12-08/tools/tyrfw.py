"""Tyrannus fight: who hits Fallen Warriors, who they hit, Tyrannus' damage by spell and target (read-only).
usage: python3 tyrfw.py <batch_dir>..."""
import subprocess, sys, collections
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
NAME = {"1116": "tank", "1117": "priest", "1118": "rogue", "1119": "mage", "1120": "shaman"}


def q(db, sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


for b in sys.argv[1:]:
    for d in sorted(Path(b).glob("realm*/terminal.tsv")):
        n = int(d.parent.name[5:])
        db = "acore_characters" if n == 1 else f"acore_characters{n}"
        term = d.read_text().split("\t")
        a = term[1]
        r = q(db, f"SELECT MIN(rel_ms), MAX(rel_ms) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' AND actor_entry=36658")
        if r[0][0] == "NULL":
            continue
        t0, t1 = int(r[0][0]), int(r[0][1])
        fwguids = {g for (g,) in q(db, f"SELECT DISTINCT source_guid FROM raidtest_events WHERE attempt_id={a} AND actor_entry=36841 "
                                       f"AND rel_ms BETWEEN {t0} AND {t1}")}
        hit_fw = collections.Counter()
        if fwguids:
            for s, v in q(db, f"SELECT source_guid, SUM(value) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' "
                              f"AND target_guid IN ({','.join(fwguids)}) AND source_guid IN (1116,1117,1118,1119,1120) "
                              f"AND rel_ms BETWEEN {t0} AND {t1} GROUP BY 1"):
                hit_fw[NAME[s]] = int(v) // 1000
        fw_hit = collections.Counter()
        for tg, v in q(db, f"SELECT target_guid, SUM(value) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' "
                           f"AND actor_entry=36841 AND target_guid IN (1116,1117,1118,1119,1120) AND rel_ms BETWEEN {t0} AND {t1} GROUP BY 1"):
            fw_hit[NAME[tg]] = int(v) // 1000
        ty = collections.Counter()
        for tg, sp, v in q(db, f"SELECT target_guid, spell_id, SUM(value) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' "
                               f"AND actor_entry=36658 AND target_guid IN (1116,1117,1118,1119,1120) AND rel_ms BETWEEN {t0} AND {t1} GROUP BY 1,2"):
            ty[f"{NAME[tg]}/{sp}"] = int(v) // 1000
        print(f"{Path(b).parent.name[4:]} r{n} {term[2]} tyr={(t1 - t0) // 1000}s fw_spawned={len(fwguids)} party->fw(k)={dict(hit_fw)} "
              f"fw->party(k)={dict(fw_hit)} tyr->party(k)={dict(ty)}")
