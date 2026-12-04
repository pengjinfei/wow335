#!/usr/bin/env python3
"""安卡赫特团灭的「崩盘点」几何 —— 判据时刻定死在这里。

用法: ak-cascade.py <since> [<until>] [<scenario>]

**为什么要单独定这个时刻**（2026-10-13 踩的坑）：先前用「治疗首次死亡」当采样点，
实测它 ÷ 全场时长 = 0.50，61% 的场次 < 0.5 —— 大多数场次里治疗中途先死一次，
bot 复活后队伍又撑十几分钟才真正团灭，而且往往已经换了一个房间。用它量出来的
「治疗距坦克 31.8 码 / 88% 更贴近怪堆」以及基于它的修复对照，全部量错了时刻。

定义：**崩盘点 bd = 末次死亡前 60 秒内的第一次死亡**（= 团灭检测器那个窗口的起点）。
位置取 bd 那一刻（队伍崩之前的状态），而不是崩之后。

输出：灭团位置分布、治疗/坦克各自离怪堆多远、谁先死、同时几只怪在打、
以及治疗的活跃度（对"改动把治疗饿死"这类反效果做对冲）。
"""
import collections
import re
import subprocess
import sys
from math import dist

Q = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
ROUTE = ("/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/"
         "modules/mod-playerbots/data/dungeon-routes/619-ahnkahet.route")
HERE = "/Users/nowcoder/IdeaProjects/github/wow335"
WIN = 60000  # 团灭窗口：末次死亡前 60 秒


def load_route():
    packs, names = [], {}
    for line in open(ROUTE, encoding="utf-8"):
        if not re.match(r"^(pack|boss) ", line):
            continue
        p = line.split()
        along = int(float(p[1]))
        packs.append((along, float(p[2]), float(p[3]), float(p[4])))
        names[along] = line.split("#", 1)[1].strip() if "#" in line else ""
    return packs, names


def query(db, sql):
    out = subprocess.run([Q, "-uacore", "-pacore", db, "-N", "-B", "-e", sql],
                         capture_output=True, text=True).stdout
    return [l for l in out.splitlines() if l.strip()]


def main():
    since = sys.argv[1]
    until = sys.argv[2] if len(sys.argv) > 2 else "2100-01-01"
    sc = sys.argv[3] if len(sys.argv) > 3 else "heroic-ak-run-h5g"
    packs, names = load_route()

    rows = []
    for rn in range(1, 9):
        db = "acore_characters" if rn == 1 else f"acore_characters{rn}"
        # 崩盘点 + 崩盘点那一刻的队伍状态。bd 由派生表 d 给出（只扫窗口内的场次）。
        sql = f"""
        SELECT CONCAT_WS('|', r.id, a.duration_ms,
          IFNULL((SELECT e.detail FROM raidtest_events e
                  WHERE e.attempt_id=a.id AND e.source_guid=1091 AND e.detail LIKE 'pos:%'
                    AND e.rel_ms <= d.bd ORDER BY e.rel_ms DESC LIMIT 1), '?'),
          IFNULL((SELECT e.detail FROM raidtest_events e
                  WHERE e.attempt_id=a.id AND e.source_guid=1092 AND e.detail LIKE 'pos:%'
                    AND e.rel_ms <= d.bd ORDER BY e.rel_ms DESC LIMIT 1), '?'),
          IFNULL((SELECT e.source_guid FROM raidtest_events e
                  WHERE e.attempt_id=a.id AND e.event_type='death'
                    AND e.source_guid BETWEEN 1091 AND 1095 AND e.rel_ms = d.bd LIMIT 1), -1),
          IFNULL((SELECT COUNT(DISTINCT e.source_guid) FROM raidtest_events e
                  WHERE e.attempt_id=a.id AND e.event_type='damage' AND e.actor_entry > 0
                    AND e.rel_ms BETWEEN d.bd-5000 AND d.bd+5000), 0),
          IFNULL((SELECT COUNT(*) FROM raidtest_events e
                  WHERE e.attempt_id=a.id AND e.source_guid=1092 AND e.detail LIKE 'heal:%'), 0))
        FROM raidtest_attempts a
        JOIN raidtest_runs r ON r.id = a.run_id
        JOIN (SELECT dd.attempt_id AS aid,
                (SELECT MIN(x.rel_ms) FROM raidtest_events x
                 WHERE x.attempt_id = dd.attempt_id AND x.event_type='death'
                   AND x.source_guid BETWEEN 1091 AND 1095
                   AND x.rel_ms >= dd.mx - {WIN}) AS bd
              FROM (SELECT e.attempt_id, MAX(e.rel_ms) AS mx
                      FROM raidtest_events e
                      JOIN raidtest_attempts aa ON aa.id = e.attempt_id
                      JOIN raidtest_runs rr ON rr.id = aa.run_id
                     WHERE e.event_type='death' AND e.source_guid BETWEEN 1091 AND 1095
                       AND rr.started_at >= '{since}' AND rr.started_at < '{until}'
                       AND rr.scenario_key = '{sc}'
                     GROUP BY e.attempt_id) dd) d ON d.aid = a.id
        WHERE r.started_at >= '{since}' AND r.started_at < '{until}'
          AND r.scenario_key = '{sc}' AND a.result = 'wipe' AND a.duration_ms > 0
          AND d.bd IS NOT NULL;"""
        for line in query(db, sql):
            f = line.split("|")
            # 字段: id | 时长 | 坦克位置 | 治疗位置 | 首死者guid | 同时在打的怪数 | 治疗判定次数
            if len(f) < 7 or f[2] == "?" or f[3] == "?":
                continue
            rows.append({"realm": rn, "run": int(f[0]), "dur": int(f[1]),
                         "tank": [float(v) for v in f[2].split("pos:")[-1].split(",")],
                         "heal": [float(v) for v in f[3].split("pos:")[-1].split(",")],
                         "victim": int(f[4]), "mobs": int(f[5]), "heals": int(f[6])})

    n = len(rows)
    if not n:
        print("无数据"); return
    print(f"窗口 {since} ~ {until}  scenario={sc}   崩盘点 = 末次死亡前 {WIN//1000} 秒内的第一次死亡")
    print(f"n = {n} 场\n")

    loc = collections.Counter()
    closer = 0; gapt = []; dheal = []; dtank = []; mobs = []; vic = collections.Counter()
    for r in rows:
        if r["tank"][0] > 3000 or r["heal"][0] > 3000:
            continue
        bt = min(packs, key=lambda p: dist(r["tank"], p[1:]))
        bh = min(packs, key=lambda p: dist(r["heal"], p[1:]))
        loc[bt[0]] += 1
        dt, dh = dist(r["tank"], bt[1:]), dist(r["heal"], bh[1:])
        dtank.append(dist(r["tank"], bt[1:])); dheal.append(dist(r["heal"], bt[1:]))
        if dh < dt:
            closer += 1
        gapt.append(dist(r["tank"], r["heal"]))
        mobs.append(r["mobs"])
        vic[{1091: "坦克", 1092: "治疗"}.get(r["victim"], "DPS")] += 1
    m = len(gapt)
    srt = sorted
    print(f"  脱节 治疗↔坦克: 中位 {srt(gapt)[m//2]:5.1f} 码   >25码 {sum(1 for d in gapt if d>25)} ({100*sum(1 for d in gapt if d>25)//m}%)   >40码 {sum(1 for d in gapt if d>40)} ({100*sum(1 for d in gapt if d>40)//m}%)")
    print(f"  到最近怪堆: 坦克中位 {srt(dtank)[m//2]:5.1f} 码   治疗中位 {srt(dheal)[m//2]:5.1f} 码")
    print(f"  治疗比坦克更贴近怪堆: {closer}/{m} ({100*closer//m}%)")
    print(f"  崩盘窗口内同时在打队伍的怪: 中位 {srt(mobs)[m//2]:.0f} 只   7只以上 {sum(1 for x in mobs if x>=7)} 场 ({100*sum(1 for x in mobs if x>=7)//m}%)")
    print(f"  崩盘第一死者: " + "  ".join(f"{k} {v} ({100*v//m}%)" for k, v in vic.most_common()))
    print(f"  治疗判定治疗目标次数/场: {sum(r['heals'] for r in rows)//n}")
    print("  团灭位置（最近路线条目）:")
    for a, v in loc.most_common():
        print(f"    along {a:<5} {v:>2} 场   {names.get(a,'')[:50]}")


if __name__ == "__main__":
    main()