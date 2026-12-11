"""Icy Blast (69628) ticks per bot per run and longest streak of consecutive ticks (<=1.3 s apart). usage: icy.py <batch>..."""
import subprocess, sys, collections
from pathlib import Path
MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"; CNF = "/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf"
NAME = {"1116": "T", "1117": "P", "1118": "R", "1119": "M", "1120": "S"}
for b in sys.argv[1:]:
    tot = collections.Counter(); streaks = []; dmg = 0
    for d in sorted(Path(b).glob("realm*/terminal.tsv")):
        n = int(d.parent.name[5:]); db = "acore_characters" if n == 1 else f"acore_characters{n}"
        a = d.read_text().split("\t")[1]
        out = subprocess.run([MYSQL, f"--defaults-file={CNF}", "-N", "-B", db, "-e",
            f"SELECT target_guid, rel_ms, value FROM raidtest_events WHERE attempt_id={a} AND event_type='damage' AND spell_id=69628 "
            f"AND target_guid IN (1116,1117,1118,1119,1120) ORDER BY target_guid, rel_ms"], capture_output=True, text=True, check=True).stdout
        last = {}; cur = {}; per = collections.Counter()
        for l in out.splitlines():
            g, t, v = l.split("\t"); t = int(t); per[NAME[g]] += 1; dmg += int(v)
            if g in last and t - last[g] <= 1300: cur[g] += 1
            else:
                if g in cur: streaks.append(cur[g])
                cur[g] = 1
            last[g] = t
        streaks += cur.values(); tot += per
        print(f"  r{n} ticks={dict(per)}")
    s = sorted(streaks)
    print(f"{b}: ticks={sum(tot.values())} dmg={dmg//1000}k streaks n={len(s)} max={s[-1] if s else 0} >=4: {sum(x >= 4 for x in s)} by={dict(tot)}")
