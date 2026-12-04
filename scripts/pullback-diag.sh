#!/bin/sh
# usage: pullback-diag.sh
#
# 读 ws-pbdiag 打出的 PULLBACK CHECK 行，按「六项判定里哪一项为假」分档汇总。
#
# 背景（2026-10-12）：新加的「拉完回撤到集合点」分支在 8 个 realm 上一次 trace 都没打出来，
# 而二进制里确实有这段代码。先在「条件全真」时打诊断只拿到 0-1 行，分不清「很少成立」还是
# 「从来不成立」，所以改成每 20 秒无条件打一次全部判定项。这个脚本把那些行归类。
set -eu
CORE=/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk
tmp=$(mktemp)
for n in 1 2 3 4 5 6 7 8; do
  d=$CORE/var/realm$n; [ "$n" = 1 ] && d=$CORE
  [ -f "$d/Playerbots.log" ] || continue
  grep -o "PULLBACK CHECK [^\"]*" "$d/Playerbots.log" 2>/dev/null | sed "s/^/R$n /" >> "$tmp" || true
done
total=$(wc -l < "$tmp" | tr -d ' ')
echo "PULLBACK CHECK 行数 = $total"
[ "$total" = "0" ] && { echo "  （没有诊断行 —— 说明 item->hold && !item->boss 这个前置条件本身就没成立过，"\
"即 NextItem 返回的一直是没有 hold 的 item，或者压根没走到这里）"; rm -f "$tmp"; exit 0; }

python3 - "$tmp" <<'PY'
import re, sys, collections
def field(line, key):
    m = re.search(rf'{key}=(\S+)', line)
    return m.group(1) if m else None

buckets = collections.Counter()
items = collections.Counter()
for line in open(sys.argv[1]):
    it = field(line, 'item'); items[it] += 1
    fight = field(line, 'fighting'); athold = field(line, 'atHold')
    tgt = field(line, 'target'); dist = field(line, 'dist'); held = field(line, 'held')
    fails = []
    if tgt == 'none':            fails.append('target=none')
    if fight == 'false':         fails.append('fighting=false')
    if athold == 'true':         fails.append('atHold=true(领队已在集合点)')
    try:
        if float(dist) > 15.0:   fails.append(f'dist>15(实测{dist})')
    except (TypeError, ValueError):
        fails.append('dist=NA')
    buckets[' + '.join(fails) if fails else '全部为真 -> 分支应执行'] += 1

print("\n  === 哪一项为假 ===")
for k, v in buckets.most_common():
    print(f"    {v:>5} 次   {k}")
print("\n  === item 分布（看 NextItem 返回的是哪一类） ===")
for k, v in items.most_common(8):
    print(f"    item={k:<5} {v} 次")
PY
rm -f "$tmp"