cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
for b in ${BATCHES:-pos_glac}; do
  for r in 1 2 3 4 5 6 7 8; do
    gzcat $b/batch/realm$r/events.tsv.gz | awk -F'\t' -v b=$b -v r=$r '$2=="damage" && $3==0 && $5==0 && $4>=1116 && $4<=1120 {n[$4]++; s[$4]+=$7; if (!f[$4]) f[$4]=$1} END {for (k in n) printf "%s r%s guid%s hits=%d dmg=%d first=%ds\n", b, r, k, n[k], s[k], f[k]/1000}'
  done
done
