"""Coldwraith kill timing per second-ambush half (read-only): seconds from the half's first damage to each Coldwraith's
death (first unit: row with alive=false). usage: python3 cwkill.py <batch_dir>..."""
import subprocess, sys, statistics
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
CW = "36842"


def q(db, sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


for batch in sys.argv[1:]:
    firsts, seconds, rows = [], [], []
    for d in sorted(Path(batch).glob("realm*/terminal.tsv")):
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
        for g in segs:
            cws = sorted({s for t, s, e in g if e == CW})
            if not cws:
                continue
            t0, t1 = g[0][0], g[-1][0] + 5000
            deaths = q(db, f"SELECT source_guid, MIN(rel_ms) FROM raidtest_events WHERE attempt_id={a} AND rel_ms BETWEEN {t0} AND {t1} "
                           f"AND source_guid IN ({','.join(map(str, cws))}) AND detail LIKE 'unit:%alive=false%' GROUP BY 1 ORDER BY 2")
            ts = [(int(t) - t0) / 1000 for _, t in deaths]
            if len(cws) == 2:
                if ts:
                    firsts.append(ts[0])
                if len(ts) == 2:
                    seconds.append(ts[1])
            rows.append(f"r{n}@{t0 // 1000}:{len(cws)}cw:" + "/".join(f"{x:.0f}" for x in ts))
    med = lambda v: f"{statistics.median(v):.0f}s" if v else "-"
    print(f"## {Path(batch).parent.name}: halves with 2 CW: first dead median {med(firsts)} (n={len(firsts)}), "
          f"second dead median {med(seconds)} (n={len(seconds)})")
    print("   " + "  ".join(rows))
