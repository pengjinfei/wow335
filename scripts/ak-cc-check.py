#!/usr/bin/env python3
"""控制施法者「走过去开怪」的检查 —— 一个时间窗内 heroic-ak-run-h5g 场次的中间量。

用法: ak-cc-check.py <since> [<until>]

为什么（2026-10-13）：10-11 起 TrashCcCastAction 让法师/萨满先走到怪 18 码内再放羊/妖术，
18 码在 81 级精英的仇恨半径（~21 码）里 —— 等于替坦克开怪。退化的指纹是「崩盘窗口里被法师/萨满拉到的怪」：
控制前 10%，控制后 46%。这个脚本给出同样的几项，用来判断修法是否把它压回去。

输出：场次 / 击杀 / 第一大厅（along<300）没出去 / 羊·妖术·闷棍施放次数 /
团灭场崩盘窗口（崩盘点前 120 秒）里每只怪第一次进战时的 victim 分布。
只算已结束的场次（duration_ms>0）——注意早灭的先结束，要等整批跑完再看。
崩盘点 bd = 末次死亡前 60 秒内的第一次死亡（与 ak-cascade.py 一致）。key 带 realm。
"""
import collections
import subprocess
import sys

Q = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
ROLE = {1091: "坦克", 1092: "治疗", 1093: "贼", 1094: "法师", 1095: "萨满"}


def query(db, sql):
    out = subprocess.run([Q, "-uacore", "-pacore", db, "-N", "-B", "-e", sql],
                         capture_output=True, text=True).stdout
    return [l.split("\t") for l in out.splitlines() if l.strip()]


def main():
    since = sys.argv[1]
    until = sys.argv[2] if len(sys.argv) > 2 else "2100-01-01"
    runs, vic, cc_casts = [], collections.Counter(), 0
    for rn in range(1, 9):
        db = "acore_characters" if rn == 1 else f"acore_characters{rn}"
        att = (f"SELECT a.id FROM raidtest_attempts a JOIN raidtest_runs r ON r.id=a.run_id "
               f"WHERE r.scenario_key='heroic-ak-run-h5g' AND r.started_at>='{since}' "
               f"AND r.started_at<'{until}' AND a.duration_ms>0")
        for aid, res, mx, cc in query(db, f"""
            SELECT a.id, a.result,
              IFNULL((SELECT MAX(CAST(SUBSTRING_INDEX(SUBSTRING_INDEX(detail,'along=',-1),' ',1) AS UNSIGNED))
                      FROM raidtest_events WHERE attempt_id=a.id AND detail LIKE 'route_progress%'),0),
              (SELECT COUNT(*) FROM raidtest_events WHERE attempt_id=a.id AND event_type='spell'
                 AND spell_id IN (12826,51514,51724) AND source_guid BETWEEN 1091 AND 1095)
            FROM raidtest_attempts a WHERE a.id IN ({att})"""):
            runs.append((rn, res, int(mx), int(cc)))
        seen = set()
        for aid, mob, v in query(db, f"""
            SELECT w.aid, e.source_guid, e.target_guid FROM
              (SELECT a.id aid,
                 (SELECT MIN(x.rel_ms) FROM raidtest_events x WHERE x.attempt_id=a.id AND x.event_type='death'
                    AND x.source_guid BETWEEN 1091 AND 1095
                    AND x.rel_ms >= (SELECT MAX(y.rel_ms) FROM raidtest_events y WHERE y.attempt_id=a.id
                                       AND y.event_type='death' AND y.source_guid BETWEEN 1091 AND 1095)-60000) bd
               FROM raidtest_attempts a WHERE a.id IN ({att}) AND a.result='wipe') w
            JOIN raidtest_events e ON e.attempt_id=w.aid AND e.detail LIKE 'creature_engage%'
              AND e.rel_ms BETWEEN w.bd-120000 AND w.bd
            ORDER BY e.rel_ms"""):
            if (aid, mob) in seen:
                continue
            seen.add((aid, mob))
            vic[ROLE.get(int(v), "其他")] += 1
    n = len(runs)
    if not n:
        print("无已结束场次"); return
    kills = sum(r[1] == "kill" for r in runs)
    hall = sum(r[2] < 300 for r in runs)
    print(f"{since} ~ {until}: {n} 场  击杀 {kills} ({100*kills/n:.0f}%)  第一大厅没出去 {hall} ({100*hall/n:.0f}%)  "
          f"放出羊/妖术/闷棍 {sum(r[3] for r in runs)} 次（{sum(r[3]>0 for r in runs)} 场有）")
    tot = sum(vic.values())
    if tot:
        print(f"  崩盘窗口开怪 {tot} 次，被谁拉到: " +
              ", ".join(f"{k} {c}({100*c/tot:.0f}%)" for k, c in vic.most_common()) +
              f"   法师+萨满 {100*(vic['法师']+vic['萨满'])/tot:.0f}%")


if __name__ == "__main__":
    main()
