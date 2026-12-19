# Round 25 on home-mbp: once the regression chain has stopped (after hf4), sync playerbots 3874f040 -> 397df1f5, build ws-m31-1219, hg0-hg1 (Violet Hold, 8 lanes each).
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
until grep -q "CHAIN FINISHED\|FAILED\|STOPPED" $L/chain_he.log; do sleep 60; done
grep -q "CHAIN FINISHED\|STOPPED" $L/chain_he.log || { echo "regression chain failed"; exit 1; }
sleep 30; rm -f $L/chain.stop
pgrep -f "chain_remote|run_m[123]" > /dev/null && { echo "BUSY: a chain is still running"; exit 1; }
[ "$(lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -c ':4500[0-7]')" = 0 ] || { echo "BUSY: realm ports in use"; exit 1; }
cd $R/azerothcore-wotlk/modules/mod-playerbots && [ "$(git rev-parse --short=8 HEAD)" = 3874f040 ] || { echo "playerbots is not 3874f040"; exit 1; }
git fetch -q /tmp/pb-f.bundle heroic-r14 && git merge -q --ff-only FETCH_HEAD; git log --oneline -1 | cut -c1-70
cd $R && git fetch -q /tmp/mgmt-f.bundle heroic-regress-2026-12-16:heroic-sync-tmp && sh /tmp/ffmerge.sh $R
cat > ~/heroic-f-go.sh <<'GO'
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
cd $R/azerothcore-wotlk
nice -n 10 cmake --build var/build/obj --target worldserver -j8 > ~/build-heroic-m31.log 2>&1; echo exit=$? >> ~/build-heroic-m31.log
grep -q "error:" ~/build-heroic-m31.log && { echo "BUILD FAILED"; exit 1; }
grep -q "exit=0" ~/build-heroic-m31.log || { echo "BUILD FAILED (exit)"; exit 1; }
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m31-1219 && shasum -a 256 var/bin/ws-m31-1219 | cut -d' ' -f1 > ~/.heroic-binary-sha-m31
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m31) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
echo "BUILT $HEROIC_BINARY_SHA $(date +%H:%M)"
cd $R/docs/investigations/heroic-unified-2026-12-16 && ./chain_remote.sh run_m31.py ops/home-f.plans
GO
(nohup zsh -l ~/heroic-f-go.sh > $L/chain_hf.log 2>&1 &)
sleep 20; tail -2 ~/build-heroic-m31.log | cut -c1-120; date +%H:%M
