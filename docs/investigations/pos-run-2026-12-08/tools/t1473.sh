cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
for x in "pos_tankds 8" "pos_tland2 5" "pos_brand 4"; do
  set -- $x; echo "== $x"
  python3 /private/tmp/pos-ro-o5lmrdU8/p1473.py $1/batch/realm$2/events.tsv.gz | grep -v TANKCAST | grep -v " 36877 " | head -40
done
