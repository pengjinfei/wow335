#!/bin/zsh
# After b4 (chain.sh) closes: apply route S1, pin the playerbots diff, run b5 and b6 on ws-hol-t1.
cd "${0:A:h}"
until grep -qE "^(DONE b4|FAILED|PREFLIGHT FAILED)" chain.log; do sleep 30; done
grep -q "^DONE b4" chain.log || { echo "CHAIN2 SKIPPED: b4 did not finish $(date +%H:%M)"; exit 1; }
PB=../../../azerothcore-wotlk/modules/mod-playerbots
SRC_SHA=$(git -C $PB diff --binary HEAD -- src | shasum -a 256 | cut -d" " -f1)
[ "$SRC_SHA" = e679b30b5cd3ecb889cb2f8445f6dba2e7cc10ad33512c3365b66fa33da82d07 ] || { echo "CHAIN2: source differs from ws-hol-t1 $(date +%H:%M)"; exit 1; }
cp /private/tmp/hol-ro-2XFfA64O/602-s1.route $PB/data/dungeon-routes/602-halls-of-lightning.route
DIFF_SHA=$(git -C $PB diff --binary HEAD | shasum -a 256 | cut -d" " -f1)
sed -i "" "s/^PLAYERBOTS_DIFF_SHA = \"PENDING\"/PLAYERBOTS_DIFF_SHA = \"$DIFF_SHA\"/" run.py
echo "S1 APPLIED diff=$DIFF_SHA $(date +%H:%M)"
P=1:hol,2:hol,3:hol,4:hol,5:hol,6:hol,7:hol,8:hol
for batch in b5 b6; do
  /opt/homebrew/bin/python3 run.py --plan $P --batch $batch > $batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  /opt/homebrew/bin/python3 -u run.py --plan $P --batch $batch --run > $batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  echo "DONE $batch $(date +%H:%M)"
done
