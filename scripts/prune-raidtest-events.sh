#!/bin/sh
# usage: prune-raidtest-events.sh <charactersDb> <keepRunIdFrom> [--yes]
#
# 清 <charactersDb>.raidtest_events 的历史，保留 run_id >= <keepRunIdFrom> 的事件。
#
# 为什么用「复制 + 换表」而不是 DELETE：binlog 已关（skip-log-bin）、表动辄上千万行，
# DELETE 会长时间持锁并且不会把磁盘还给系统。换表是原子的，删旧表直接回收文件
# （innodb_file_per_table=1）。
#
# **只在对应 realm 空闲时跑**：换表瞬间在飞的 run 会丢事件（写进旧表的那几行随旧表一起 drop）。
# SQL 用的是 event id 主键范围 —— 前提是 event id 随 attempt 递增（新事件 id 更大）。
# 脚本先验证这个前提（保留段的最小 id 必须大于丢弃段的最大 id），不成立就拒绝运行。
set -eu
DB=${1:?usage: prune-raidtest-events.sh <charactersDb> <keepRunIdFrom> [--yes]}
KEEP_FROM=${2:?usage: prune-raidtest-events.sh <charactersDb> <keepRunIdFrom> [--yes]}
YES=${3:-}
Q=/opt/homebrew/opt/mysql@8.4/bin/mysql
qq() { "$Q" -uacore -pacore "$DB" -N -B -e "$1" 2>/dev/null; }

echo "目标: ${DB}.raidtest_events  保留 run_id >= ${KEEP_FROM}"

thr=$(qq "SELECT MIN(id) FROM raidtest_attempts WHERE run_id >= $KEEP_FROM")
[ -n "$thr" ] || { echo "没有 run_id >= $KEEP_FROM 的 attempt - 中止"; exit 1; }

max_drop=$(qq "SELECT IFNULL(MAX(id),0) FROM raidtest_events WHERE attempt_id < $thr")
min_keep=$(qq "SELECT IFNULL(MIN(id),0) FROM raidtest_events WHERE attempt_id >= $thr")
total=$(qq "SELECT COUNT(*) FROM raidtest_events")
keep=$(qq "SELECT COUNT(*) FROM raidtest_events WHERE id > $max_drop")

echo "  attempt_id 阈值 = $thr"
echo "  当前 ${total} 行；保留 ${keep} 行（event id > ${max_drop}），丢弃 $((total - keep)) 行"
if [ "$total" -gt 0 ] && [ "$keep" -gt 0 ] && [ "$max_drop" -ge "$min_keep" ]; then
  echo "  拒绝：丢弃段与保留段的 event id 重叠（max_drop=${max_drop} >= min_keep=${min_keep}），主键范围法不成立"
  exit 1
fi
[ "$YES" = "--yes" ] || { echo "  加 --yes 才真正执行"; exit 0; }

# 外键会让 RENAME 失败，先查。
fk=$(qq "SELECT COUNT(*) FROM information_schema.key_column_usage
         WHERE table_schema='$DB' AND referenced_table_name='raidtest_events'")
[ "$fk" = "0" ] || { echo "  有外键引用 raidtest_events (${fk}) - 中止"; exit 1; }

echo "  [1/4] 建新表"
qq "DROP TABLE IF EXISTS raidtest_events_new;
    CREATE TABLE raidtest_events_new LIKE raidtest_events;"
echo "  [2/4] 拷贝保留段（按主键范围）"
qq "INSERT INTO raidtest_events_new SELECT * FROM raidtest_events WHERE id > $max_drop;"
echo "  [3/4] 原子换表"
qq "RENAME TABLE raidtest_events TO raidtest_events_pruned, raidtest_events_new TO raidtest_events;"
echo "  [4/4] 删旧表（这一步把磁盘还回来）"
qq "DROP TABLE raidtest_events_pruned;"
qq "OPTIMIZE TABLE raidtest_events;"

echo "  完成："
qq "SELECT CONCAT('    现在 ', COUNT(*), ' 行  event id ', MIN(id), '..', MAX(id)) FROM raidtest_events;" | sed 's/^/  /'
"$Q" -uacore -pacore -N -B -e "
SELECT CONCAT('    (information_schema 只是统计，可能是缓存值)')" 2>/dev/null | sed 's/^/  /'
# information_schema 有 information_schema_stats_expiry（默认 24h）缓存，删完表它还会报旧值 ——
# 2026-10-12 第一次跑完它报「库大小 11323 MB」纹丝不动，看着像没生效，其实 .ibd 已经从 11G 掉到 3.0G。
# 要拿真值就 ANALYZE TABLE，或者干脆直接读文件大小：
dd=$(dirname "$(qq "SELECT @@datadir")")
ls -la "$dd/$DB/" 2>/dev/null | awk '$NF ~ /\.ibd$/ {printf "  %-30s %8.1f MB\n", $NF, $5/1024/1024}'