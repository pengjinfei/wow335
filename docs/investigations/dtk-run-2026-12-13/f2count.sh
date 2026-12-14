#!/bin/bash
# F2 count per run: Righteous Defense casts (31789), its 100 yd trigger spell (31980, should be 0 after F2), taunts
# from it (31790), and Trollgore joining early (first group member on his threat list while the route cursor is still
# at the first-hall packs, along <= 352; his item is along 401, the approach cursor 369/386).
cd "$(dirname "$0")"
for r in "$@"; do gzcat $r/events.tsv.gz | awk -F'\t' -v r=$r '
$2=="state" && $8 ~ /^route_progress:along=/ {split($8,a,"[= ]"); along=a[2]+0}
$2=="spell" && $3==1071 && $5==31789 {rd++}
$2=="spell" && $3==1071 && $5==31980 {trig++}
$2=="spell" && $3==1071 && $5==31790 {taunt++}
$2=="state" && $3==26 && $8 ~ /^unit:pos/ && $8 ~ /t1=107[1-5]/ && !seen {seen=1; t=int($1/1000); a0=along}
END{printf "%s rd=%d trigger31980=%d taunt31790=%d trollgore_first_threat=%ss along=%s %s\n", r, rd, trig, taunt, t, a0, (seen && a0<=352) ? "EARLY" : ""}'; done
