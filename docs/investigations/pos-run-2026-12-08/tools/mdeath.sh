#!/bin/bash
# usage: mdeath.sh batch realm t_s guid
cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08/$1/batch/realm$2
T=$(( $3 * 1000 )); G=$4
gzcat events.tsv.gz | awk -F'\t' -v T=$T -v G=$G '
  $1>T-25000 && $1<=T+500 && $3==1116 && $8 ~ /^route_progress/ {rp=$8}
  $1>T-25000 && $1<=T+500 && ($3==G || $3==1116 || $3==1117) && $8 ~ /^pos:/ { k=int(($1-T)/5000); p[k" "$3]=substr($8,5,18) }
  $1>T-25000 && $1<=T+500 && $4==G && $2=="damage" && $7>0 { d[$3" "$6" "$5]+=$7 }
  $1>T-25000 && $1<=T+500 && $8 ~ /^creature_engage/ && $8 ~ /victim_member=true/ { split($8,a,"victim="); split(a[2],b," "); e[$3" "$6" "b[1]]=int(($1-T)/1000) }
  END { print rp; for (k in p) print "pos", k, p[k]; for (k in d) print "dmg", k, d[k]; for (k in e) print "eng", k, e[k] }' | sort
