#!/bin/sh
# usage: batch-summary.sh "<since>" [<scenario>]
#   例: sh batch-summary.sh '2026-10-12 14:45' heroic-ak-run-h5g-cc
#
# 出一个批次的账：每场的最远 route_progress along + 结果 + 时长，再给分档汇总。
#
# 为什么单独写：这个会话里我手搓了七八次同类 SQL，每次都因为 ONLY_FULL_GROUP_BY、
# 保留字、realm/run id 撞车（不同 realm 的 run id 会重复！）而出错或误读。
# 这里一律按 (realm, run) 配对，不按 run id 单独索引。
set -eu
SINCE=${1:?usage: batch-summary.sh "<since>" [<scenario>]}
SC=${2:-}
Q=/opt/homebrew/opt/mysql@8.4/bin/mysql
LANES=${LANES:-1 2 3 4 5 6 7 8}

where="r.started_at >= '$SINCE'"
[ -n "$SC" ] && where="$where AND r.scenario_key='$SC'"

tmp=$(mktemp)
for n in $LANES; do
  db=acore_characters; [ "$n" != 1 ] && db=acore_characters$n
  # 只取 finished 的（未结的 duration_ms 还是 0，容易被误读成「0 秒就结束」）
  "$Q" -uacore -pacore "$db" -N -B -e "
  SELECT CONCAT_WS('|', $n, r.id,
    IFNULL((SELECT MAX(CAST(SUBSTRING_INDEX(SUBSTRING_INDEX(ev.detail,'along=',-1),' ',1) AS UNSIGNED))
            FROM raidtest_events ev WHERE ev.attempt_id=a.id AND ev.detail LIKE 'route_progress%'), -1),
    ROUND(a.duration_ms/1000), a.result, IFNULL(a.deaths,0), IFNULL(a.notes,''))
  FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id
  WHERE $where AND a.duration_ms > 0;" 2>/dev/null >> "$tmp"
done

echo "批次: since=$SINCE ${SC:+scenario=$SC}"
printf "  %-6s %-7s %-9s %-8s %-5s %s\n" realm run 最远along 时长 死亡 结果/备注
sort -t'|' -k1,1n -k2,2n "$tmp" | while IFS='|' read -r n run al dur res de notes; do
  [ "$al" = "-1" ] && al="?"
  printf "  %-6s %-7s %-9s %-8s %-5s %s%s\n" "$n" "$run" "$al" "${dur}s" "$de" "$res" "${notes:+  ($notes)}"
done

echo
echo "  分档:"
awk -F'|' '{k=$5; c[k]++; if($3>m)k2="max"&&(m=$3)} END{for(x in c) printf "    %-8s %s\n", x, c[x]}' "$tmp" | sort
echo "  最远 along 中位数 / 最大:"
# macOS 的 awk 是 BWK awk，没有 gawk 的 asort()，排序交给 sort
sort -t'|' -k3,3n "$tmp" | awk -F'|' '{v[NR]=$3} END{n=NR; if(n) printf "    中位=%s  最大=%s  (n=%d)\n", v[int((n+1)/2)], v[n], n}' "$tmp" >/dev/null 2>&1
sort -t'|' -k3,3n "$tmp" | awk -F'|' '{v[NR]=$3} END{n=NR; if(n) printf "    中位=%s  最大=%s  (n=%d)\n", v[int((n+1)/2)], v[n], n}'

echo "  最远 along 分布:"
awk -F'|' '{a=$3+0; if(a<0)a=0; b=int(a/500)*500; c[b]++} END{for(x in c) printf "    along %5d-%5d : %s\n", x, x+499, c[x]}' "$tmp" | sort -k2 -n
rm -f "$tmp"