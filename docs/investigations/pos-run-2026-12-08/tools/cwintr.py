"""Per second-ambush half: Frostbolt (70277) on the tank and interrupts landed per Coldwraith, tank death time (read-only).
usage: python3 cwintr.py <batch_dir>..."""
import subprocess, sys, collections
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
CW = "36842"
INTR = "1766,57994,2139"


def q(db, sql):
    out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e", sql],
                         capture_output=True, text=True, check=True).stdout
    return [l.split("\t") for l in out.splitlines() if l]


for batch in sys.argv[1:]:
    agg = collections.defaultdict(list)
    lines = []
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
            if len(cws) != 2:
                continue
            t0, t1 = g[0][0], g[-1][0] + 5000
            y = float(q(db, f"SELECT AVG(CAST(SUBSTRING_INDEX(SUBSTRING_INDEX(detail,',',2),',',-1) AS DECIMAL(8,1))) FROM raidtest_events "
                            f"WHERE attempt_id={a} AND source_guid IN ({','.join(map(str, cws))}) AND detail LIKE 'unit:pos=%' AND rel_ms BETWEEN {t0} AND {t1}")[0][0])
            half = "upper" if y < -10 else "lower"
            td = q(db, f"SELECT MIN(rel_ms) FROM raidtest_events WHERE attempt_id={a} AND event_type='death' AND source_guid=1116 AND rel_ms BETWEEN {t0} AND {t1}")[0][0]
            # first 20 s: the window in which the failed halves lost the tank
            w = t0 + 20000
            fb = {c: int(q(db, f"SELECT COUNT(*) FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' AND target_guid=1116 "
                               f"AND source_guid={c} AND spell_id=70277 AND rel_ms BETWEEN {t0} AND {w}")[0][0]) for c in cws}
            it = {c: int(q(db, f"SELECT COUNT(*) FROM raidtest_events WHERE attempt_id={a} AND event_type='spell' AND target_guid={c} "
                               f"AND spell_id IN ({INTR}) AND rel_ms BETWEEN {t0} AND {w}")[0][0]) for c in cws}
            fbs = sorted(fb.values(), reverse=True)
            its = [it[c] for c in sorted(cws, key=lambda c: -fb[c])]
            tdead = f"{(int(td) - t0) / 1000:.0f}s" if td != "NULL" else "alive"
            agg[half].append((sum(fbs), max(fbs), min(its)))
            lines.append(f"r{n} {half} fb20s={fbs[0]}+{fbs[1]} intr={its[0]}+{its[1]} tank={tdead}")
    print(f"## {Path(batch).parent.name}")
    for half, v in agg.items():
        print(f"   {half}: n={len(v)} frostbolts on tank in first 20 s mean {sum(x[0] for x in v) / len(v):.1f}, "
              f"halves where one Coldwraith got 0 interrupts: {sum(1 for x in v if x[2] == 0)}")
    print("   " + " | ".join(lines))
