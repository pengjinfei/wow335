#!/bin/bash
cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
for b in pos_hold1441 pos_reach2 pos_icyfw pos_forge pos_forge2; do
  for r in 1 2 3 4 5 6 7 8; do
    f=$b/batch/realm$r/events.tsv.gz; [ -f $f ] || continue
    gzcat $f | awk -F'\t' '
      $8 ~ /^creature_engage/ && ($6==36892||$6==36840||$6==36893) { if (!t0) t0=$1; g[$3]=1; next }
      $2=="damage" && ($3 in g) { if ($1>e) e=$1; if ($7>0) { if ($4==1116) td+=$7; else if ($4>=1117 && $4<=1120) nt+=$7 } }
      END { printf "%d %d %d\n", (e-t0)/1000, td/1000, nt/1000 }'
  done | awk -v b=$b '{n++; L+=$1; T+=$2; N+=$3; if ($1>mx) mx=$1} END{printf "%-14s n=%d len=%ds(max %d) tank=%dk nontank=%dk\n", b, n, L/n, mx, T/n, N/n}'
done
