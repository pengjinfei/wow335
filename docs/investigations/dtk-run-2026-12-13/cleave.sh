#!/bin/bash
# T9 counts per batch dir list: cleave splash (51917/40504) on non-tanks, members taken under 35% by it, rogue damage done,
# "set behind" executions; then rogue exposure in the first hall (exposure.py 300).
for r in "$@"; do
  gzcat $r/events.tsv.gz | awk -F'\t' -v r=$r '
  $2=="damage" && $4>=1072 && $4<=1075 && ($5==51917||$5==40504) {hits++; if ($4==1073) rh++; last[$4]=$1}
  $2=="damage" && $3==1073 && $4+0<1000 {rd+=$7}
  $2=="state" && $3>=1072 && $3<=1075 && $8 ~ /^resource:hp=/ {split(substr($8,13),h,"/"); split(h[2],mx," "); p=h[1]/mx[1]; if (p<0.35 && p>0 && last[$3]>0 && $1-last[$3]<3000 && !(seen[$3])) {seen[$3]=1; low++}}
  $2=="death" && $3>=1072 && $3<=1075 {d++}
  END{printf "%s cleave_hits=%d rogue_hits=%d low35=%d deaths=%d rogue_dmg=%d", r, hits, rh, low, d, rd}'
  echo " setbehind_ok=$(gzcat $r/Playerbots.txt.gz | grep -a -c 'A:set behind - OK')"
done
