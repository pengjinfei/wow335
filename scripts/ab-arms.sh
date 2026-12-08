#!/bin/sh
# usage: ab-arms.sh "<since>" [<scenario>]
#   例: sh ab-arms.sh '2026-10-13 10:37' heroic-ak-run-h5g
#
# 同日交替 A/B 的对照账。臂映射来自 run-harness/AB-ARMS-2026-10-13.txt：
#   臂 A（对照）  = realm 1 3 5 7   有「领队拉完回撤到集合点」
#   臂 B（单变量）= realm 2 4 6 8   无
#
# 出三类数：① 结果分档与通关率 ② 队伍脱节（治疗死时距坦克多远）③ 治疗是否更贴近怪堆
#
# 为什么单独写：这个会话里手搓同类 SQL 反复栽在三处 —— ONLY_FULL_GROUP_BY（要用派生表）、
# 保留字、以及**跨 realm 聚合必须带 realm**（run id 在不同 realm 之间会重复，只用 run id 会把
# 不同 realm 的同号 run 合并、把计数和峰值抬高，制造假改善）。这里一律 R$n 前缀。
#
# ⚠️ 每天 12:00（UTC 04:00）副本重置会把在飞的队伍传出副本并记 wipe。2026-12-08 起 restart_realm.sh 启动前
#    关掉了它；但 2026-12-08 之前、或没用脚本重启过的 realm，跨 12:00 的场次仍要人工剔除（since 是开始时间，看不出来）。
set -eu
SINCE=${1:?usage: ab-arms.sh "<since>" [<scenario>]}
SC=${2:-heroic-ak-run-h5g}
Q=/opt/homebrew/opt/mysql@8.4/bin/mysql
HERE=$(cd "$(dirname "$0")" && pwd)
PACKS=$HERE/../azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/619-ahnkahet.route
ARM_A="1 3 5 7"
ARM_B="2 4 6 8"

tmp=$(mktemp); geo=$(mktemp)

collect() {   # $1 = arm label, $2 = realm list
    for n in $2; do
        db=acore_characters; [ "$n" != 1 ] && db=acore_characters$n
        # ① 场次结果（第一列写臂名，report 按臂过滤 —— 两臂的场次混在同一个临时文件里）
        "$Q" -uacore -pacore "$db" -N -B -e "
        SELECT CONCAT_WS('|','$1',t.res,t.c) FROM (
          SELECT a.result AS res, COUNT(*) AS c
          FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id = r.id
          WHERE r.started_at >= '$SINCE' AND r.scenario_key = '$SC' AND a.duration_ms > 0
          GROUP BY a.result) t;" 2>/dev/null >> "$tmp"
        # ②③ 治疗首次死亡瞬间，坦克与治疗各自的位置
        "$Q" -uacore -pacore "$db" -N -B -e "
        SELECT CONCAT_WS('|','$1','R$n',w.runid,
          IFNULL((SELECT SUBSTRING_INDEX(e.detail,'pos:',-1) FROM raidtest_events e
                  WHERE e.attempt_id = w.aid AND e.source_guid = 1091 AND e.detail LIKE 'pos:%'
                    AND e.rel_ms <= w.hd ORDER BY e.rel_ms DESC LIMIT 1),'?'),
          IFNULL((SELECT SUBSTRING_INDEX(e.detail,'pos:',-1) FROM raidtest_events e
                  WHERE e.attempt_id = w.aid AND e.source_guid = 1092 AND e.detail LIKE 'pos:%'
                    AND e.rel_ms <= w.hd ORDER BY e.rel_ms DESC LIMIT 1),'?'))
        FROM (SELECT a.id AS aid, a.run_id AS runid,
                (SELECT MIN(x.rel_ms) FROM raidtest_events x
                 WHERE x.attempt_id = a.id AND x.source_guid = 1092 AND x.event_type = 'death') AS hd
              FROM raidtest_attempts a JOIN raidtest_runs r ON r.id = a.run_id
              WHERE r.started_at >= '$SINCE' AND r.scenario_key = '$SC'
                AND a.result = 'wipe' AND a.duration_ms > 0) w
        WHERE w.hd IS NOT NULL;" 2>/dev/null >> "$geo"
    done
}

collect A "$ARM_A"; collect B "$ARM_B"

report() {    # $1 = arm label, $2 = description, $3 = realm list
    echo "【$1 $2】realm $3"
    awk -F'|' -v a="$1" '$1 == a { c[$2] += $3; n += $3 } END{
        if (n == 0) { print "  （没有场次）"; exit }
        printf "  场次 %d   kill=%d  wipe=%d  aborted=%d  timeout=%d\n", n, c["kill"]+0, c["wipe"]+0, c["aborted"]+0, c["timeout"]+0;
        printf "  通关率（全场次）      %.1f%%\n", 100*(c["kill"]+0)/n;
        printf "  通关率（只算有胜负）  %.1f%%\n", (c["kill"]+c["wipe"]) ? 100*c["kill"]/(c["kill"]+c["wipe"]) : 0;
    }' "$tmp"
    python3 "$HERE/ab-arms-geo.py" "$geo" "$PACKS" "$1"
    echo
}

echo "窗口: started_at >= $SINCE   scenario=$SC"
echo
report A "有回撤 ws-pbdiag   " "$ARM_A"
report B "无回撤 ws-nopullback" "$ARM_B"
rm -f "$tmp" "$geo"