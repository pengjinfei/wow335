#!/bin/sh
# usage: ak-wipe-geo.sh "<since>" [<until>] [<scenario>]
#   例: sh ak-wipe-geo.sh '2026-10-12 18:17' '2026-10-13 11:00'      # 基线（ws-pbdiag）
#       sh ak-wipe-geo.sh '2026-10-13 11:03'                          # 修复版
#
# 出「安卡赫特每次灭团时队伍的位置几何」——这是判断站位类改动有没有生效的判据，
# 不需要 A/B：基线已经落在库里，比同一批指标就行。
#
# 输出：
#   · 治疗首次死亡瞬间，治疗/坦克各自到最近怪堆中心的距离
#   · 治疗比坦克更贴近怪堆的比例（站位类改动的核心中间量）
#   · 治疗↔坦克的脱节距离（队伍有没有被劈开）
#   · 谁先死（治疗先死 = 崩盘起点）
#
# 坑：跨 realm 聚合必须带 realm（run id 在不同 realm 会重复）。
#     每天 12:00（UTC 04:00）副本重置会把在飞的队伍传出副本并记 wipe —— 2026-12-08 起重启脚本已关掉，更早的窗口别跨 12:00。
set -eu
SINCE=${1:?usage: ak-wipe-geo.sh "<since>" [<until>] [<scenario>]}
UNTIL=${2:-2100-01-01}
SC=${3:-heroic-ak-run-h5g}
Q=/opt/homebrew/opt/mysql@8.4/bin/mysql
HERE=$(cd "$(dirname "$0")" && pwd)
ROUTE=$HERE/../azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/619-ahnkahet.route

geo=$(mktemp); first=$(mktemp)
for n in 1 2 3 4 5 6 7 8; do
    db=acore_characters; [ "$n" != 1 ] && db=acore_characters$n
    # 臂名固定写 W，ab-arms-geo.py 按它过滤（复用同一套几何计算）
    "$Q" -uacore -pacore "$db" -N -B -e "
    SELECT CONCAT_WS('|','W','R$n',w.runid,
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
          WHERE r.started_at >= '$SINCE' AND r.started_at < '$UNTIL' AND r.scenario_key = '$SC'
            AND a.result = 'wipe' AND a.duration_ms > 0) w
    WHERE w.hd IS NOT NULL;" 2>/dev/null >> "$geo"
    # 谁先死：第一次阵亡的是谁（1091 坦 / 1092 治疗 / 其余 DPS）
    "$Q" -uacore -pacore "$db" -N -B -e "
    SELECT CONCAT_WS('|','R$n',
      (SELECT e.source_guid FROM raidtest_events e
       WHERE e.attempt_id = a.id AND e.event_type = 'death' AND e.source_guid BETWEEN 1091 AND 1095
       ORDER BY e.rel_ms ASC LIMIT 1))
    FROM raidtest_attempts a JOIN raidtest_runs r ON r.id = a.run_id
    WHERE r.started_at >= '$SINCE' AND r.started_at < '$UNTIL' AND r.scenario_key = '$SC'
      AND a.result = 'wipe' AND a.duration_ms > 0;" 2>/dev/null >> "$first"
done

echo "窗口: $SINCE ~ $UNTIL   scenario=$SC"
python3 "$HERE/ab-arms-geo.py" "$geo" "$ROUTE" W
awk -F'|' '{ if ($2=="1091") t++; else if ($2=="1092") h++; else if ($2!="") d++ }
    END{ n=t+h+d; if(n) printf "  先死者: 治疗 %d (%d%%)  坦克 %d (%d%%)  DPS %d (%d%%)   n=%d\n",
         h, 100*h/n, t, 100*t/n, d, 100*d/n, n }' "$first"
rm -f "$geo" "$first"