#!/bin/zsh
# Per-fix counters of fix3/PLAN.md for one batch: ./fix3/check.sh f4
cd "${0:A:h}/.."
D=${WOW335_DATA:-$(cd ../../../azerothcore-wotlk && pwd -P)/../../wow335-data}/investigations/${PWD:t}
b=$1; tmp=$(mktemp -d); ln -s $D/$b $tmp/$b
echo "== 1. drop-target loops (>=20 ticks): runs with one, of $(ls -d $D/$b/realm* | wc -l | tr -d ' ')"
python3 common/ground-aoe-and-cleave/droploop.py $tmp 20 | grep -c "realm"
python3 common/ground-aoe-and-cleave/droploop.py $tmp 20 | grep "realm" | cut -c1-160
echo "== per run: scenario | kept-off lines (polymorphed/fear/los) | RD zeroed by pull | pull ends: all / other-victim / teammate-hit / cap | skips"
for lane in $D/$b/realm*; do
  s=$(python3 -c "import json;print(json.load(open('$lane/terminal.json'))['scenario'].replace('heroic-','').split('-run')[0])")
  gzcat $lane/Playerbots.txt.gz | awk -v s=$s -v r=${lane:t} '
    /drop target bot=.* kept off/ {k++; if ($0 ~ /polymorphed=true/) kp++; if ($0 ~ /fear=true/) kf++; if ($0 ~ /los=false/) kl++}
    /Multiplier pull made action righteous defense on party useless/ {rd++}
    /^pull end/ {pe++; if ($0 ~ /reason=other-victim/) ov++; if ($0 ~ /reason=teammate-hit/) th++; if ($0 ~ /reason=cap/) cap++}
    /dungeon-run bot=.* skip item/ {sk++}
    END {printf "%s %s | kept_off=%d poly=%d fear=%d nolos=%d | rd_useless=%d | pulls=%d other=%d teammate=%d cap=%d | skips=%d\n", r, s, k, kp, kf, kl, rd, pe, ov, th, cap, sk}'
done
echo "== 2. tank bursts (>=12k in 2 s): saves spent in the window"
python3 common/interrupts-scripts/bursts.py $tmp | awk -F'\t' 'NR>1 {n[$3]++; if ($12+0<40) low[$3]++; if ($12+0<25) crit[$3]++; m=split($13,a,"+"); if ($13!="-" && m>=2) two[$3]++; if ($13 ~ /DP/) dp[$3]++; if ($13 ~ /PS/) ps[$3]++; if ($16=="1"||$16=="True") died[$3]++}
  END {for (k in n) printf "%s bursts=%d min<40=%d min<25=%d two_or_more_saves=%d with_DP=%d with_PS=%d tank_died=%d\n", k, n[k], low[k], crit[k], two[k], dp[k], ps[k], died[k]}'
echo "== Divine Protection / Pain Suppression / Lay on Hands casts per run"
for lane in $D/$b/realm*; do echo "${lane:t} $(gzcat $lane/events.tsv.gz | awk -F'\t' '$2=="spell" && $6==0 && ($5==498||$5==33206||$5==48788) {c[$5]++} END{printf "DP=%d PS=%d LoH=%d", c[498], c[33206], c[48788]}')"; done
echo "== 3. members meleed away from the tank (classify.py categories)"
python3 common/member-attacked/classify.py $D/$b 2>/dev/null | tail -14
rm -rf $tmp
