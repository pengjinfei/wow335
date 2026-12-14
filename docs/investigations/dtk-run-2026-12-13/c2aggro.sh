#!/bin/bash
# Cluster 1 (301-306) mobs with a non-tank as victim, first hall (along 300-316): unit-seconds and distinct mobs;
# "early" = within 12 s of cluster 1's first engage (the pack's run back to the tank).
C1="127429 127439 127607 127569 127606 127559 127571 127403 127567 "
for r in "$@"; do gzcat $r/events.tsv.gz | awk -F"\t" -v r=$r -v c1="$C1" '
BEGIN{n=split(c1,a," "); for(i=1;i<=n;i++) isc1[a[i]]=1}
function sp(s,  a,b){split(s,a,"spawn_id="); split(a[2],b," "); return b[1]}
$2=="state" && $3==1071 && $8 ~ /^route_progress/ {split($8,a,"along="); split(a[2],b," "); al=b[1]}
$2=="state" && $8 ~ /^creature_engage/ {s=sp($8); if (isc1[s]) {g[$3]=1; if (!t1) t1=$1}}
$2=="state" && ($3 in g) && $8 ~ /^unit:/ && $4>=1072 && $4<=1075 && al>=300 && al<=316 {us++; m[$3]=1; if ($1-t1<=12000) early++}
END{k=0; for (x in m) k++; printf "%s c1_on_nontank_s=%d mobs=%d early_s=%d\n", r, us, k, early}'; done
