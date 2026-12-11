cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
grep CLOSED pos_drk2/run.log
python3 /private/tmp/pos-ro-o5lmrdU8/deaths.py pos_drk2/batch 2>&1 | grep -v "^$" | cut -c1-170
echo "-- drake 201991: first damage t, first position engaged; damage on non-tanks"
for r in 1 2 3 4 5 6 7 8; do gzcat pos_drk2/batch/realm$r/events.tsv.gz | awk -F"\t" -v r=$r '$2=="damage" && $0 ~ /spawn_id=201991/ { if (!f) {f=$1}; if ($4!=1116 && $3!=1116) s+=$7 } END {printf "r%d first=%ds nontank=%dk  ", r, f/1000, s/1000}'; done; echo
echo "-- FW(28/217) dmg on non-tanks"
for b in pos_nova pos_nova2 pos_drk2; do for r in 1 2 3 4 5 6 7 8; do gzcat $b/batch/realm$r/events.tsv.gz | awk -F"\t" '$2=="damage" && ($3==28||$3==217) && $6==36841 && $4!=1116 {s+=$7} END {printf "%dk ", s/1000}'; done; echo " <- $b"; done
