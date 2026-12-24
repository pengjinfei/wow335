#!/bin/zsh
# 收一批：关闭结果、收尾、作弊项、死亡、站等、盗贼被拦、坦克漏怪、近危。用法 collect.sh <批次>
setopt null_glob; cd "$(dirname "$0")/../../../.."; F=docs/investigations/heroic-unified-2026-12-16/fix31
D=/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16; b=$D/$1
grep "^CLOSED" $D/$1.log | awk '{print $2,$6,$7,$8}'; for r in $b/realm*; do grep -oE 'heroic-[a-z0-9]+-run' $r/request.json | head -1 | sed "s/^/$(basename $r) /"; done | tr '\n' ';'; echo
python3 -c "
import json;j=json.load(open('$b/closure.json'));print({k:v for k,v in j.items() if isinstance(v,(bool,int))})"
zgrep -hao 'effective_cheats.\{0,6\}' $(find $b/realm* -type f) 2>/dev/null | sort | uniq -c
python3 tools/runlab/deathtable.py $b 2>&1 | tail -4 | cut -c1-400
echo "== 只剩被控怪站等"; python3 $F/lastcc.py $b | awk '$4!=0'
echo "== 坦克漏怪"; python3 $F/engout.py $b
echo "== 盗贼被拦"; for r in $b/realm*; do python3 $F/burst.py $r | cut -c1-170; done
echo "== 坦克站着"; python3 $F/tankidle.py $b | awk '$1>=8 && $1+0==$1' | head -8
echo "== 近危"; python3 tools/runlab/nearmiss.py $b | sed -n 5,30p | awk -F'|' '$7>0'
