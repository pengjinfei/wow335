#!/bin/sh
# usage: peak-crawlers.sh "<since>" [<until>] [<entry>]
#   例: sh peak-crawlers.sh '2026-10-12 17:29'          # 默认 entry 30279 = Deep Crawler
#       sh peak-crawlers.sh '2026-10-12 00:00' '2026-10-12 17:29'
#
# 出「前 300 秒里同时在场（滑动 10 秒窗口）的某 entry 怪数峰值」，按结果分档。
#
# 为什么是这个指标（2026-10-12）：安卡赫特第一大厅三组 Deep Crawler 相距 24/47/66 码，拉一组会带起邻组。
#
# ⚠️ **2026-10-13 更正**：早先写的「通关场次峰值从不超过 3、基线 55%」**是错的**，来自一个用 `r.id` 单独做 key
# 的分析脚本 —— **不同 realm 的 run id 会重复**，不带 realm 前缀会把不同 realm 的同号 run 合并、把峰值抬高。
# 本脚本一直是带 `R$n` 前缀的（是对的），但当时的对照数字来自那个坏脚本。
# 正确口径（realm+run 唯一 key，10-09 起 206 场原版，第一大厅 rel_ms<200s）：
#   kill 38 场：2只:2  3只:34  **4只:1  5只:1（最大 5）**
#   wipe 97 场：2只:4  3只:68  **4只:23  5只:2**
#   aborted 71：2只:4  3只:58  **4只:7  5只:2**
# 即「≥4 占 wipe 的 26% / kill 的 5%」——**方向成立但不是干净分界**；基线是 22%，不是 55%。
# 所以这个指标可以用来看方向，**但不能拿它当「通关/不通关」的判据**。
#
# entry 靠 `damage` 事件的 actor_entry 认（怪打人时带 entry）；同时性用 source_guid 区分个体。
#
# **不要加 `a.duration_ms > 0`**（2026-10-12 踩过）：那只统计已结束的场次，而**早灭的先结束**，
# 等于把「撑得久、后来才拉更多组」的场次全排除 —— 典型的存活者偏差，会把「43%→14%」这种假结果算出来。
# 在飞场次的前 300 秒同样是有效数据。
#
# 另外：第一大厅的峰值不只是 3/4，还有 6/7/8 —— 三组 Deep Crawler 是 1+3+4=8 只，有些场次全拉了。
# 要看「是不是第一大厅」就限 rel_ms < 200000；限 < 300000 会把后面的组也算进来。
set -eu
SINCE=${1:?usage: peak-crawlers.sh "<since>" [<until>] [<entry>]}
UNTIL=${2:-2100-01-01}
ENTRY=${3:-30279}
Q=/opt/homebrew/opt/mysql@8.4/bin/mysql
LANES=${LANES:-1 2 3 4 5 6 7 8}

tmp=$(mktemp)
for n in $LANES; do
  db=acore_characters; [ "$n" != 1 ] && db=acore_characters$n
  "$Q" -uacore -pacore "$db" -N -B -e "
  SELECT CONCAT('R$n','|',r.id,'|',a.result,'|',e.rel_ms,'|',e.source_guid)
  FROM raidtest_events e JOIN raidtest_attempts a ON a.id=e.attempt_id JOIN raidtest_runs r ON r.id=a.run_id
  WHERE r.started_at >= '$SINCE' AND r.started_at < '$UNTIL'
    AND e.event_type='damage' AND e.actor_entry=$ENTRY AND e.rel_ms < 300000;" 2>/dev/null >> "$tmp"
done

ENTRY=$ENTRY python3 - "$tmp" <<'PY'
import collections, os, sys
entry=os.environ['ENTRY']
runs=collections.defaultdict(list); res={}
for line in open(sys.argv[1]):
    p=line.rstrip('\n').split('|')
    if len(p)!=5: continue
    rn,run,r,ms,guid=p
    runs[(rn,run)].append((int(ms),guid)); res[(rn,run)]=r
print(f"entry={entry}  场次={len(runs)}")
print(f"  {'场次':<16}{'结果':<7}{'峰值同时数':<12}{'峰值时刻'}")
tab=collections.Counter()
for k in sorted(runs, key=lambda x:(x[0], int(x[1]))):
    ev=sorted(runs[k]); best=(0,0); l=0; c=collections.Counter()
    for r,(t,g) in enumerate(ev):
        c[g]+=1
        while t-ev[l][0] > 10000:
            c[ev[l][1]]-=1
            if c[ev[l][1]]==0: del c[ev[l][1]]
            l+=1
        if len(c)>best[0]: best=(len(c),t)
    print(f"  {k[0]+'-'+k[1]:<16}{res[k]:<7}{best[0]:<12}{round(best[1]/1000)}s")
    tab[(res[k],best[0])]+=1
print("\n  === 结果 × 峰值同时数 ===")
for r in ('kill','wipe','aborted','timeout'):
    ns=sorted(n for rr,n in tab if rr==r)
    if ns: print(f"    {r:<9}" + "  ".join(f"{n}只:{tab[(r,n)]}" for n in ns))
PY
rm -f "$tmp"