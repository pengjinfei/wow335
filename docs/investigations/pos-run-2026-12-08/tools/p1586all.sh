#!/bin/bash
cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
for b in pos_hold1586 pos_hold1441 pos_reach2 pos_icyfw pos_forge pos_forge2; do for r in 1 2 3 4 5 6 7 8; do
gzcat $b/batch/realm$r/events.tsv.gz | awk -F'\t' -v k=$b/$r '
  $3==1116 && $8 ~ /^pos:/ { tp=substr($8,5,16) }
  $8 ~ /^creature_engage/ && $8 ~ /pos=10[4-7][0-9]\.[0-9]+,(8[5-9]|9[0-9]|10[0-5])\./ && $8 ~ /victim=Eumddfanfive/ && !d { match($8,/victim_dist=[0-9.]+/); d=substr($8,RSTART+12,RLENGTH-12); match($8,/ pos=[0-9.,]+/); mp=substr($8,RSTART+5,RLENGTH-5); t=$1 }
  END { if (d) printf "%s t=%d tank=%s dist=%s mob=%s\n", k, t/1000, tp, d, mp }'
done; done
