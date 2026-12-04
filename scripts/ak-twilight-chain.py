#!/usr/bin/env python3
"""暮光厅（along 1180/1182/1185/1280 + 游荡 Apostle 1957）的「连带开怪」统计。

用法: ak-twilight-chain.py [<since>] [<until>]

1) 把同一场里挨打时间重叠（间隔 ≤5 秒）的暮光怪归成一场战斗，按同时几只分组，
   看「没杀完」占比 —— 没杀完 = 有怪累计伤害 < 0.9×最大血量（团灭或复位）。
2) 每包首次挨打相对开打的秒数 —— 看第二包是开怪时一起来的，还是打到一半被带进来的。
3) pack 1280 的 creature_engage：开怪前 5 秒内是否已有暮光怪在打队伍（=被连带），
   被谁、在多远处拉到。

只看 heroic-ak-run-h5g（队伍 guid 1091–1095；-cc 场景用的是 1166–1170，不要混用）。
key 一律带 realm。
"""
import collections
import re
import statistics as st
import subprocess
import sys

Q = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
ROUTE = ("/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/"
         "modules/mod-playerbots/data/dungeon-routes/619-ahnkahet.route")
MAXHP = 65165
TW = "30111,30179,30319"
P1280 = (131940, 131990, 131991, 132053)


def query(db, sql):
    out = subprocess.run([Q, "-uacore", "-pacore", db, "-N", "-B", "-e", sql],
                         capture_output=True, text=True).stdout
    return [l.split("\t") for l in out.splitlines() if l.strip()]


def main():
    since = sys.argv[1] if len(sys.argv) > 1 else "2000-01-01"
    until = sys.argv[2] if len(sys.argv) > 2 else "2100-01-01"
    att = (f"SELECT a.id FROM raidtest_attempts a JOIN raidtest_runs r ON r.id=a.run_id "
           f"WHERE r.scenario_key='heroic-ak-run-h5g' AND r.started_at>='{since}' "
           f"AND r.started_at<'{until}' AND a.duration_ms>0")
    pack_of = {}
    for m in re.finditer(r"^(?:pack|boss) (\d+)\S* .*?spawns=([\d,]+)", open(ROUTE).read(), re.M):
        for s in m.group(2).split(","):
            pack_of[int(s)] = int(m.group(1))

    mobs = collections.defaultdict(list)   # (realm, attempt) -> [(t0, t1, dmg, pack)]
    eng = []
    for rn in range(1, 9):
        db = "acore_characters" if rn == 1 else f"acore_characters{rn}"
        spawn = {(a, g): int(s) for a, g, s in query(db, f"""
            SELECT e.attempt_id, e.source_guid,
                   MAX(CAST(SUBSTRING_INDEX(SUBSTRING_INDEX(e.detail,'spawn_id=',-1),' ',1) AS UNSIGNED))
            FROM raidtest_events e WHERE e.attempt_id IN ({att}) AND e.actor_entry IN ({TW})
              AND e.detail LIKE '%spawn_id=%' GROUP BY 1,2""")}
        for a, g, t0, t1, d in query(db, f"""
            SELECT e.attempt_id, e.target_guid, MIN(e.rel_ms), MAX(e.rel_ms), SUM(e.value)
            FROM raidtest_events e WHERE e.attempt_id IN ({att}) AND e.event_type='damage'
              AND e.target_guid NOT BETWEEN 1091 AND 1095 GROUP BY 1,2"""):
            if (a, g) in spawn:
                mobs[(rn, a)].append((int(t0), int(t1), int(d), pack_of.get(spawn[(a, g)], "?")))
        like = " OR ".join(f"e.detail LIKE '%spawn_id={s} %'" for s in P1280)
        for a, ms, tg, vd, busy in query(db, f"""
            SELECT e.attempt_id, e.rel_ms, e.target_guid,
                   SUBSTRING_INDEX(SUBSTRING_INDEX(e.detail,'victim_dist=',-1),' ',1),
                   (SELECT COUNT(*) FROM raidtest_events x WHERE x.attempt_id=e.attempt_id
                      AND x.event_type='damage' AND x.target_guid BETWEEN 1091 AND 1095
                      AND x.actor_entry IN ({TW}) AND x.rel_ms BETWEEN e.rel_ms-5000 AND e.rel_ms-1)
            FROM raidtest_events e WHERE e.attempt_id IN ({att})
              AND e.detail LIKE 'creature_engage%' AND e.detail LIKE '%spawn_id=131940 %'"""):
            eng.append((int(tg), float(vd), int(busy) > 0))

    size = collections.defaultdict(collections.Counter)
    joins = collections.Counter()
    for ms in mobs.values():
        ms.sort()
        fights = []
        for m in ms:
            if fights and m[0] <= max(x[1] for x in fights[-1]) + 5000:
                fights[-1].append(m)
            else:
                fights.append([m])
        for f in fights:
            n = len(f)
            b = "1-3" if n <= 3 else "4-5" if n <= 5 else "6+"
            size[b][all(x[2] >= 0.9 * MAXHP for x in f)] += 1
            first = {}
            for t0, _, _, p in f:
                first[p] = min(first.get(p, 1 << 40), t0)
            s = min(first.values())
            for p, t in first.items():
                if t - s > 5000:
                    joins[p] += 1

    print("暮光战斗按同时只数：")
    for b in ("1-3", "4-5", "6+"):
        c = size[b]
        tot = c[True] + c[False]
        print(f"  {b:>4} 只  {tot:>4} 场   没杀完 {c[False]:>3} ({100*c[False]/max(tot,1):.0f}%)")
    print("开打 5 秒后才加入的包（=打到一半被带进来）:", dict(joins.most_common()))
    chained = [e for e in eng if e[2]]
    print(f"pack 1280 Darkcaster 开怪 {len(eng)} 次，其中开怪前 5 秒已在打别的暮光怪: "
          f"{len(chained)} ({100*len(chained)//max(len(eng),1)}%)")
    if chained:
        who = collections.Counter({1091: "坦克", 1092: "治疗", 1093: "贼", 1094: "法师", 1095: "萨满"}
                                  .get(t, "其他") for t, _, _ in chained)
        print("  被连带时拉到它的人:", dict(who.most_common()),
              f" 距离中位 {st.median(d for _, d, _ in chained):.1f} 码")


if __name__ == "__main__":
    main()
