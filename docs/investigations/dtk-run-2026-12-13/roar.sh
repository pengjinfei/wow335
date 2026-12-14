#!/bin/bash
# T12: King Dred Bellowing Roar (22686) fear seconds on each member (aura on -> off), tremor totem casts (8143) by the
# shaman, and the tank lowest HP in the King Dred room (along 890-960).
for r in "$@"; do gzcat $r/events.tsv.gz | awk -F"\t" -v r=$r '
$2=="state" && $3==1071 && $8 ~ /^route_progress/ {split($8,a,"along="); split(a[2],b," "); al=b[1]}
$2=="state" && $3>=1071 && $3<=1075 && $5==22686 && $8 ~ /^aura:on/ {on[$3]=$1; n[$3]++}
$2=="state" && $3>=1071 && $3<=1075 && $5==22686 && $8 ~ /^aura:off/ && on[$3] {s[$3]+=$1-on[$3]; on[$3]=0}
$2=="spell" && $3==1075 && $5==8143 {tt++}
$2=="state" && $3==1071 && $8 ~ /^resource:hp=/ && al>=890 && al<=960 {split(substr($8,13),h,"/"); split(h[2],mx," "); v=h[1]/mx[1]; if (!lo||v<lo) lo=v}
END{printf "%s tremor=%d priest_fears=%d priest_fear_s=%.1f all_fear_s=%.1f dred_tank_low=%.0f%%\n", r, tt, n[1072], s[1072]/1000, (s[1071]+s[1072]+s[1073]+s[1074]+s[1075])/1000, 100*lo}'; done
