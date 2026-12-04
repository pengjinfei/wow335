#!/usr/bin/env python3
"""每次拉怪实际带进来几只 / 几组 —— 崩盘点前一段时间内 engage 过的怪。

用法: ak-pull-size.py <since> [<until>] [<scenario>]

背景（2026-10-13 更正后的基线）：团灭的 68% 集中在两处 —— 暮光信徒群
（路线条目 1180/1182/1185/1280，**四个包共用同一个集合点 497.3,-806.1,-23.5**，
相邻包只隔 23–29 码）和第一大厅 pack 245。崩盘瞬间中位 7 只怪同时在打、一半的场次 ≥7 只。
这个脚本回答的是「拉一组是不是必带邻组」：把崩盘前 engage 过的怪按最近的路线条目归类，
看一场里被带进来的是几个包。

怪靠 `creature_engage` 事件认（每只怪第一次和队员交战时落一条，带 entry 与坐标）。
"""
import collections
import re
import subprocess
import sys
from math import dist

Q = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
ROUTE = ("/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/"
         "modules/mod-playerbots/data/dungeon-routes/619-ahnkahet.route")
WIN = 60000      # 崩盘点定义（同 ak-cascade.py）：末次死亡前 60 秒内的第一次死亡
LOOKBACK = 150000  # 往回看多久的 engage（覆盖崩盘前那次拉怪）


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
    out = subprocess.run([Q, "-uacore", "-pacore", db, "-N", "-B", "-e", sql],
                         capture_output=True, text=True).stdout
    return [l for l in out.splitlines() if l.strip()]


def main():
    since = sys.argv[1]
    until = sys.argv[2] if len(sys.argv) > 2 else "2100-01-01"
    sc = sys.argv[3] if len(sys.argv) > 3 else "heroic-ak-run-h5g"
    packs, names = load_route()

    per_run = []
    for rn in range(1, 9):
        db = "acore_characters" if rn == 1 else f"acore_characters{rn}"
        # 崩盘点 bd（同 ak-cascade.py 的定义）
        sql = f"""
        SELECT CONCAT_WS('|', r.id, d.bd)
        FROM raidtest_attempts a JOIN raidtest_runs r ON r.id = a.run_id
        JOIN (SELECT dd.attempt_id AS aid,
                (SELECT MIN(x.rel_ms) FROM raidtest_events x
                 WHERE x.attempt_id = dd.attempt_id AND x.event_type='death'
                   AND x.source_guid BETWEEN 1091 AND 1095
                   AND x.rel_ms >= dd.mx - {WIN}) AS bd
              FROM (SELECT e.attempt_id, MAX(e.rel_ms) AS mx FROM raidtest_events e
                      JOIN raidtest_attempts aa ON aa.id = e.attempt_id
                      JOIN raidtest_runs rr ON rr.id = aa.run_id
                     WHERE e.event_type='death' AND e.source_guid BETWEEN 1091 AND 1095
                       AND rr.started_at >= '{since}' AND rr.started_at < '{until}'
                       AND rr.scenario_key = '{sc}'
                     GROUP BY e.attempt_id) dd) d ON d.aid = a.id
        WHERE r.started_at >= '{since}' AND r.started_at < '{until}'
          AND r.scenario_key = '{sc}' AND a.result='wipe' AND a.duration_ms > 0
          AND d.bd IS NOT NULL;"""
        for line in query(db, sql):
            f = line.split("|")
            if len(f) < 2 or f[1] in ("NULL", ""):
                continue
            run, bd = int(f[0]), int(f[1])
            sql2 = f"""SELECT CONCAT_WS('|', e.rel_ms, e.source_guid, e.actor_entry,
                         SUBSTRING_INDEX(e.detail,'pos=',-1))
                       FROM raidtest_events e JOIN raidtest_attempts a ON a.id=e.attempt_id
                       JOIN raidtest_runs r ON r.id=a.run_id
                       WHERE r.started_at >= '{since}' AND r.started_at < '{until}'
                         AND r.scenario_key='{sc}' AND a.id = (SELECT id FROM raidtest_attempts
                           WHERE run_id={run} AND result='wipe' LIMIT 1)
                         AND e.detail LIKE 'creature_engage:%'
                         AND e.rel_ms BETWEEN {bd-LOOKBACK} AND {bd};"""
            eng = {}
            for l2 in query(db, sql2):
                g = l2.split("|")
                if len(g) < 4:
                    continue
                try:
                    # pos= 后面是 "x,y,z nearest_member=..." —— z 之后没有逗号，
                    # 必须先按空格切出坐标段再按逗号切（2026-10-13 踩过：直接 split(',')[:3]
                    # 会把 "30.36 nearest_member=..." 当数字，每行抛异常被吞掉，结果全空）
                    pos = [float(v) for v in g[3].split()[0].split(",")[:3]]
                except (ValueError, IndexError):
                    continue
                eng[g[1]] = (int(g[2]), pos, int(g[0]))
            per_run.append((rn, run, eng))

    n = len(per_run)
    if not n:
        print("无数据"); return
    print(f"窗口 {since} ~ {until}   崩盘点前 {LOOKBACK//1000} 秒内 engage 过的怪")
    print(f"n = {n} 场 wipe\n")

    sizes, npacks, packset = [], [], collections.Counter()
    bursts, bpack = [], []
    for rn, run, eng in per_run:
        bypack = collections.defaultdict(set)
        for g, (entry, pos, t0) in eng.items():
            b = min(packs, key=lambda p: dist(pos, p[1:]))
            bypack[b[0]].add(g)
        sizes.append(len(eng))
        npacks.append(len(bypack))
        for a in bypack:
            packset[a] += 1
        # 「一次拉怪」：以窗口内最早的一次 engage 为起点，20 秒内进来的怪算同一波
        if eng:
            first = min(v[2] for v in eng.values())
            wave = {g: v for g, v in eng.items() if v[2] <= first + 20000}
            bursts.append(len(wave))
            wp = set()
            for g, (entry, pos, t0) in wave.items():
                wp.add(min(packs, key=lambda p: dist(pos, p[1:]))[0])
            bpack.append(len(wp))
    s = sorted(sizes)
    print("一次交战中 engage 过的怪只数:")
    for lo, hi in [(1, 3), (4, 6), (7, 9), (10, 12), (13, 99)]:
        c = sum(1 for x in sizes if lo <= x <= hi)
        print(f"  {lo:>2}-{hi if hi<99 else '+':<3} 只 : {c:>2} 场 ({100*c//n}%)   ")
    print(f"  中位 {s[n//2]} 只   最大 {s[-1]} 只")
    s2 = sorted(npacks)
    print("\n一场里被带进来几个「包」（按最近路线条目归类）:")
    for k in sorted(set(npacks)):
        print(f"  {k} 个包 : {npacks.count(k):>2} 场 ({100*npacks.count(k)//n}%)")
    print(f"  中位 {s2[n//2]} 个包   最大 {s2[-1]} 个")
    bs = sorted(bursts)
    print(f"\n【一次拉怪】最早 engage 之后 20 秒内进来的: 中位 {bs[n//2]} 只, 最大 {bs[-1]} 只")
    for lo, hi in [(1, 3), (4, 6), (7, 9), (10, 99)]:
        c = sum(1 for x in bursts if lo <= x <= hi)
        print(f"  {lo:>2}-{hi if hi<99 else '+':<3} 只 : {c:>2} 场 ({100*c//n}%)")
    bp = sorted(bpack)
    print(f"  这一波里几个包: 中位 {bp[n//2]} 个   分布 {dict(sorted(collections.Counter(bpack).items()))}")
    print("\n出现频次最高的包:")
    for a, c in packset.most_common(10):
        print(f"  along {a:<5} {c:>2} 场   {names.get(a,'')[:52]}")


if __name__ == "__main__":
    main()