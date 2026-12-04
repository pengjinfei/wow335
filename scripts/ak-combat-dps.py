#!/usr/bin/env python3
"""队伍在「真正战斗中」的输出与承受 —— 只取 5 人全活、且有怪在打的秒。

用法: ak-combat-dps.py <since> [<until>] [<scenario>]

为什么要只取「5 人全活」的秒（2026-10-13 踩的坑）：先前用「崩盘点前 60 秒」算 DPS，
那 60 秒里已经在死人，输出被压低；用「整场累计 / 时长」又混进了跑路和重置。
两个口径都不可比。这里只统计 `team_stage` 报 alive=5/5 且 in_combat>0 的秒。

同时给出：按灭团地点分组的 DPS（看是不是某一片特别吃力）、承受/输出比，
以及作为对照的 kill 场次（同样的口径）——kill 场才是「打得动」的样子。

三个流都按「run + 秒」聚合后再对齐：damage（收/发两路）、team_stage（活着几个/在不在战斗）、
坦克每秒位置（用来把该秒归到最近的路线条目）。
"""
import collections
import re
import subprocess
import sys
from math import dist

Q = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
ROUTE = ("/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/"
         "modules/mod-playerbots/data/dungeon-routes/619-ahnkahet.route")


def load_route():
    packs, names = [], {}
    for line in open(ROUTE, encoding="utf-8"):
        if not re.match(r"^(pack|boss) ", line):
            continue
        p = line.split()
        a = int(float(p[1]))
        packs.append((a, float(p[2]), float(p[3]), float(p[4])))
        names[a] = line.split("#", 1)[1].strip() if "#" in line else ""
    return packs, names


def query(db, sql):
    return [l for l in subprocess.run([Q, "-uacore", "-pacore", db, "-N", "-B", "-e", sql],
                                      capture_output=True, text=True).stdout.splitlines() if l.strip()]


def main():
    since = sys.argv[1]
    until = sys.argv[2] if len(sys.argv) > 2 else "2100-01-01"
    sc = sys.argv[3] if len(sys.argv) > 3 else "heroic-ak-run-h5g"
    packs, names = load_route()
    WHERE = (f"r.started_at >= '{since}' AND r.started_at < '{until}' "
             f"AND r.scenario_key='{sc}' AND a.duration_ms > 0")

    secs = collections.defaultdict(dict)   # (realm, run, sec) -> dict
    result = {}
    for rn in range(1, 9):
        db = "acore_characters" if rn == 1 else f"acore_characters{rn}"
        base = (f"FROM raidtest_events e JOIN raidtest_attempts a ON a.id=e.attempt_id "
                f"JOIN raidtest_runs r ON r.id=a.run_id WHERE {WHERE} ")
        for l in query(db, f"""SELECT CONCAT_WS('|', r.id, MIN(e.rel_ms) DIV 1000,
                SUM(CASE WHEN e.actor_entry=0 THEN e.value ELSE 0 END),
                SUM(CASE WHEN e.actor_entry>0 THEN e.value ELSE 0 END)) {base}
                AND e.event_type='damage' GROUP BY r.id, e.rel_ms DIV 1000;"""):
            f = l.split("|")
            if len(f) == 4:
                secs[(rn, int(f[0]), int(f[1]))]["out"] = int(f[2])
                secs[(rn, int(f[0]), int(f[1]))]["in"] = int(f[3])
        for l in query(db, f"""SELECT CONCAT_WS('|', r.id, MIN(e.rel_ms) DIV 1000, MIN(e.detail)) {base}
                AND e.detail LIKE 'team_stage:%' GROUP BY r.id, e.rel_ms DIV 1000;"""):
            f = l.split("|")
            if len(f) == 3:
                m = re.search(r"alive=(\d+)/5 in_combat=(\d+)", f[2])
                if m:
                    secs[(rn, int(f[0]), int(f[1]))]["alive"] = int(m.group(1))
                    secs[(rn, int(f[0]), int(f[1]))]["ic"] = int(m.group(2))
        for l in query(db, f"""SELECT CONCAT_WS('|', r.id, MIN(e.rel_ms) DIV 1000,
                SUBSTRING_INDEX(MIN(e.detail),'pos:',-1)) {base}
                AND e.source_guid=1091 AND e.detail LIKE 'pos:%' GROUP BY r.id, e.rel_ms DIV 1000;"""):
            f = l.split("|")
            if len(f) == 3:
                try:
                    secs[(rn, int(f[0]), int(f[1]))]["pos"] = [float(v) for v in f[2].split(",")[:3]]
                except ValueError:
                    pass
        for l in query(db, f"""SELECT CONCAT_WS('|', r.id, a.result) {base} GROUP BY r.id, a.result;"""):
            f = l.split("|")
            if len(f) == 2:
                result[(rn, int(f[0]))] = f[1]

    stat = collections.defaultdict(lambda: [0, 0, 0])   # group -> [秒数, 输出, 承受]
    for (rn, run, sec), v in secs.items():
        if v.get("alive") != 5 or v.get("ic", 0) <= 0:
            continue
        res = result.get((rn, run), "?")
        g = res
        if "pos" in v:
            b = min(packs, key=lambda p: dist(v["pos"], p[1:]))
            g = f"{res} @ along {b[0]}"
        s = stat[g]
        s[0] += 1; s[1] += v.get("out", 0); s[2] += v.get("in", 0)
        s2 = stat[res]
        s2[0] += 1; s2[1] += v.get("out", 0); s2[2] += v.get("in", 0)

    print(f"窗口 {since} ~ {until}   只统计「5 人全活 且 有怪在打」的秒")
    tot = stat.get("wipe"); kil = stat.get("kill")
    for name, s in (("wipe", tot), ("kill", kil)):
        if s and s[0]:
            print(f"\n【{name}】n={s[0]} 秒   队伍输出 {s[1]//s[0]:>5} DPS   承受 {s[2]//s[0]:>5} DPS"
                  f"   输出/承受 {s[1]/max(s[2],1):.2f}")
    print("\n按地点（wipe 场，只看 ≥30 秒的地点）:")
    rows = [(g, s) for g, s in stat.items() if g.startswith("wipe @") and s[0] >= 30]
    for g, s in sorted(rows, key=lambda kv: -kv[1][0]):
        print(f"  {g:<28} {s[0]:>5} 秒  输出 {s[1]//s[0]:>5} DPS  承受 {s[2]//s[0]:>5} DPS  比 {s[1]/max(s[2],1):.2f}")


if __name__ == "__main__":
    main()