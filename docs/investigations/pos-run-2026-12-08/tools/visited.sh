#!/bin/bash
cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
for b in pos_open pos_hold1586 pos_hold1441 pos_reach2 pos_icyfw; do for r in 1 2 3 4 5 6 7 8; do
gzcat $b/batch/realm$r/events.tsv.gz | awk -F'\t' '$3>=1116 && $3<=1120 && $8 ~ /^pos:/ { split(substr($8,5),p,","); if (p[1]>815 && p[1]<870 && p[2]>35 && p[2]<95) print int(p[1]/3)*3, int(p[2]/3)*3, p[3] }'
done; done | awk '{k=$1" "$2; n[k]++; if(!(k in lo)||$3<lo[k]) lo[k]=$3; if(!(k in hi)||$3>hi[k]) hi[k]=$3} END{for(k in n) printf "%s n=%d z=%.1f..%.1f\n", k, n[k], lo[k], hi[k]}' | sort -k2,2n -k1,1n
