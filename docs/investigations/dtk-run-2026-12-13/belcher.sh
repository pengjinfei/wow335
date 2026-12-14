#!/bin/bash
# T11b/T11c: seconds from cluster 1's first engage (127608) to the north Belcher 127404's; the tank's lowest HP in the
# first hall (along 300-316); c2 = cluster 2 / east mobs engaged within 10 s after a late (> 25 s) Belcher's engage.
C2="127607 127606 127559 127439 127403 127604 127605 127558"
for r in "$@"; do gzcat $r/events.tsv.gz | awk -F"\t" -v r=$r -v c2="$C2" '
BEGIN{n=split(c2,a," "); for(i=1;i<=n;i++) isc2[a[i]]=1}
function sp(s,  a,b){split(s,a,"spawn_id="); split(a[2],b," "); return b[1]}
$2=="state" && $3==1071 && $8 ~ /^route_progress/ {split($8,a,"along="); split(a[2],b," "); al=b[1]}
$2=="state" && $8 ~ /^creature_engage/ && $8 ~ /victim_member=true/ {s=sp($8); if (!(s in first)) {first[s]=$1; order[++k]=s}
  if (s==127608 && !t1) t1=$1; if (s==127404 && !tb) tb=$1}
$2=="state" && $3==1071 && $8 ~ /^resource:hp=/ && al>=300 && al<=316 {split(substr($8,13),h,"/"); split(h[2],mx," "); v=h[1]/mx[1]; if (!lo||v<lo) lo=v}
END{late=(tb-t1)>25000; c=0; if (late) for (i=1;i<=k;i++) {s=order[i]; if (isc2[s] && first[s]>=tb-2000 && first[s]<=tb+10000) c++}
  printf "%s belcher_after_c1=%.0fs hall_tank_low=%.0f%% late=%d c2_with_late_belcher=%d\n", r, (tb-t1)/1000, 100*lo, late, c}'; done
