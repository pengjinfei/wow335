#!/bin/bash
# T5: pack 1207 (127432/127433/127578/127579): first victim (tank or not), its distance, and member deaths within 30 s.
# T6: Tharon'ja's 55% threat wipe: from the first sample at <= 55% health to the first sample with the tank on top of
#     his threat list again; Hand of Reckoning casts by the tank in that window, non-tank damage taken from him.
cd "$(dirname "$0")"
for r in "$@"; do gzcat $r/events.tsv.gz | awk -F'\t' -v r=$r '
$2=="state" && $8 ~ /^creature_engage/ && $8 ~ /spawn_id=(127432|127433|127578|127579) / && !e5 {e5=$1; match($8,/victim=[^ ]+/); v5=substr($8,RSTART+7,RLENGTH-7); match($8,/victim_dist=[0-9.]+/); d5=substr($8,RSTART+12,RLENGTH-12)}
$2=="death" && $3>=1071 && $3<=1075 && e5 && $1>=e5 && $1<=e5+30000 {k5++}
$2=="state" && $6==26632 && $8 ~ /^unit:pos/ {match($8,/hp=[0-9]+\/[0-9]+/); split(substr($8,RSTART+3,RLENGTH-3),h,"/"); match($8,/t1=[0-9]+/); t1=substr($8,RSTART+3,RLENGTH-3)
  if (!w && h[2]>0 && h[1] <= 0.55*h[2]) w=$1; else if (w && !back && t1=="1071" && $1>w+500) back=$1}
$2=="spell" && $3==1071 && $5==62124 && w && $1>=w && (!back || $1<=back) {hor++}
$2=="damage" && $6==26632 && $4>=1072 && $4<=1075 && w && $1>=w && (!back || $1<=back) {nd+=$7}
END{printf "%s T5 first=%s %s dist=%s deaths30s=%d | T6 window=%.1fs hor=%d nontank_dmg=%d\n", r, (v5=="Txjokwanfive")?"tank":"OTHER", v5, d5, k5, w ? ((back?back:w)-w)/1000 : -1, hor, nd}'; done
