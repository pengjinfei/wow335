#!/bin/bash
# First hall: cluster 1 (packs 301-306) first engage, who/what, and whether cluster 2 (307-315) joined within 20 s.
for r in "$@"; do gzcat $r/events.tsv.gz | awk -F"\t" -v r=$r '
function sp(s,  a,b){split(s,a,"spawn_id="); split(a[2],b," "); return b[1]}
$2=="state" && $8 ~ /^creature_engage/ && $8 ~ /victim_member=true/ {
  s=sp($8)
  if (s ~ /^(127608|127568|127560|127609|127583|127404)$/ && !t1) {t1=$1; f=s; v=$4}
  if (s ~ /^(127439|127607|127569|127606|127559|127571|127403)$/ && t1 && !t2) {t2=$1; f2=s}
}
$2=="state" && $3>=1071 && $3<=1075 && $8 ~ /^pos:/ && !t1 {split(substr($8,5),q,","); dh[$3]=sqrt((q[1]+357.5)^2+(q[2]+619.7)^2)}
$2=="death" && $3>=1071 && $3<=1075 {d++}
END{j=(t2 && t1 && t2-t1<20000)?"merged":"separate"; m=0; for (i=1072;i<=1075;i++) if (dh[i]>m) m=dh[i]; printf "%s c1_first=%s victim=%s t=%d %s c2_first=%s dt=%.1f deaths=%d members_max_from_new_hold=%.0f\n", r, f, v, t1/1000, j, f2, (t2-t1)/1000, d, m}'; done
