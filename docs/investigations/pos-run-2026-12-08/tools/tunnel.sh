cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
while read b r v t; do
  echo "== $b r$r vic=$v t=$t"
  python3 /private/tmp/pos-ro-o5lmrdU8/fightunits.py $b/batch/realm$r/events.tsv.gz $((t-8)) $t | cut -c1-175
done <<L
pos_ghoul 5 1119 2193
pos_tankds 8 1120 2535
pos_head2 5 1120 2168
pos_tland2 5 1120 2316
pos_brand 4 1120 2534
L
