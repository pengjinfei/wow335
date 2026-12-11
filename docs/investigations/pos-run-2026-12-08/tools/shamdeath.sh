#!/bin/bash
# usage: shamdeath.sh batch realm t_death_s
cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08/$1/batch/realm$2
T=$(( $3 * 1000 ))
gzcat events.tsv.gz | awk -F'\t' -v T=$T '
  $1>T-40000 && $1<=T+500 && $2=="damage" && $4==1120 && $7>0 { s=int(($1-T)/5000); d[s" "$6" "$5]+=$7 }
  $1>T-40000 && $1<=T+500 && $8 ~ /^heal:/ && $4==1120 { s=int(($1-T)/5000); h[s]+=$7 }
  $1>T-40000 && $1<=T+500 && $3==1120 && $8 ~ /^resource/ { split($8,a,"[=/ ]"); hp[int(($1-T)/2000)]=a[2] }
  $1>T-40000 && $1<=T+500 && $3==1120 && $8 ~ /^pos:/ { p[int(($1-T)/4000)]=substr($8,5,20) }
  END { for (k in d) print "dmg", k, d[k]; for (k in h) print "heal", k, h[k]; for (k in hp) print "hp", k*2, hp[k]; for (k in p) print "pos", k*4, p[k] }' | sort -k1,1 -k2,2n
