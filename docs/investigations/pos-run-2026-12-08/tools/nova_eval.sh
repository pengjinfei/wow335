cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
grep CLOSED pos_nova/run.log
python3 /private/tmp/pos-ro-o5lmrdU8/deaths.py pos_nova/batch 2>&1 | grep -v "^$" | cut -c1-170
echo "-- mount casts total / near 1240"
for r in 1 2 3 4 5 6 7 8; do gzcat pos_nova/batch/realm$r/events.tsv.gz | awk -F"\t" -v r=$r '$2=="spell" && $3==1116 && $5==23214 {n++} $2=="spell" && $3==1116 && $5==31726 {split($8,a,"dst="); split(a[2],p,","); if (p[1]>930 && p[1]<970 && p[2]<-60 && p[2]>-110) m++} END {printf "r%d %d/%d  ", r, n, m}'; done; echo
echo "-- DP casts (t, tank hp before)"
for r in 1 2 3 4 5 6 7 8; do gzcat pos_nova/batch/realm$r/events.tsv.gz | awk -F"\t" -v r=$r '$3==1116 && $2=="state" && $8 ~ /^resource:hp=/ {split($8,a,"hp="); split(a[2],b," "); hp=b[1]} $2=="spell" && $3==1116 && $5==498 {printf "r%d %ds hp=%s  ", r, $1/1000, hp} END {print ""}'; done
echo "-- shackle on FW(28) and FW damage on non-tanks near 1473"
for b in pos_tankds pos_drake pos_ghoul pos_head3 pos_nova; do tot=0; for r in 1 2 3 4 5 6 7 8; do v=$(gzcat $b/batch/realm$r/events.tsv.gz 2>/dev/null | awk -F"\t" '$2=="damage" && ($3==28||$3==217) && $6==36841 && $4!=1116 {s+=$7} $2=="spell" && $5==10955 && $4==28 {sh++} END {printf "%dk/sh%d", s/1000, sh}'); printf "%s " "$v"; done; echo " <- $b"; done
echo "-- poison nova hits (count/total) per run"
for r in 1 2 3 4 5 6 7 8; do gzcat pos_nova/batch/realm$r/events.tsv.gz | awk -F"\t" -v r=$r '$2=="damage" && ($5==70434||$5==68989) && $7>0 {n++; s+=$7} END {printf "r%d %d/%dk  ", r, n, s/1000}'; done; echo
for r in 1 2 3 4 5 6 7 8; do gzcat pos_amb/batch/realm$r/events.tsv.gz | awk -F"\t" -v r=$r '$2=="damage" && ($5==70434||$5==68989) && $7>0 {n++; s+=$7} END {printf "r%d %d/%dk  ", r, n, s/1000}'; done; echo " <- pos_amb"
