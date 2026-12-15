#!/bin/zsh
# After b6 (chain2.sh) closes: apply route R1 (pack 1237 side=0 hold/from/stay), pin the playerbots diff, run b7 and b8.
cd "${0:A:h}"
until grep -qE "^(DONE b6|FAILED|PREFLIGHT FAILED|CHAIN2)" chain.log; do sleep 30; done
grep -q "^DONE b6" chain.log || { echo "CHAIN3 SKIPPED: b6 did not finish $(date +%H:%M)"; exit 1; }
PB=../../../azerothcore-wotlk/modules/mod-playerbots
R=$PB/data/dungeon-routes/602-halls-of-lightning.route
[ "$(git -C $PB diff --binary HEAD | shasum -a 256 | cut -d' ' -f1)" = 641b6afb9234096fab7d603c888fd5b9729e6bbd76c15a8929819ddf2748a397 ] || { echo "CHAIN3: playerbots tree changed $(date +%H:%M)"; exit 1; }
/opt/homebrew/bin/python3 /private/tmp/hol-ro-2XFfA64O/r1.py $R $R.r1 && mv $R.r1 $R
DIFF_SHA=$(git -C $PB diff --binary HEAD | shasum -a 256 | cut -d" " -f1)
sed -i "" "s/^PLAYERBOTS_DIFF_SHA = \"641b6afb9234096fab7d603c888fd5b9729e6bbd76c15a8929819ddf2748a397\"/PLAYERBOTS_DIFF_SHA = \"$DIFF_SHA\"/" run.py
grep -q "^PLAYERBOTS_DIFF_SHA = \"$DIFF_SHA\"" run.py || { echo "CHAIN3: run.py not updated $(date +%H:%M)"; exit 1; }
echo "R1 APPLIED diff=$DIFF_SHA $(date +%H:%M)"
P=1:hol,2:hol,3:hol,4:hol,5:hol,6:hol,7:hol,8:hol
for batch in b7 b8; do
  /opt/homebrew/bin/python3 run.py --plan $P --batch $batch > $batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  /opt/homebrew/bin/python3 -u run.py --plan $P --batch $batch --run > $batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  echo "DONE $batch $(date +%H:%M)"
done
