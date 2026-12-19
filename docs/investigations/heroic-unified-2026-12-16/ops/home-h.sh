# Round 28 on home-mbp: sync playerbots 5236820b -> c2e6220e (opener: members first, no foot wait with a keeper up; Ahnkahet Forgotten Ones), build ws-m34-1219, hj0-hj1 (Violet Hold, 8 lanes each).
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
until grep -q "CHAIN FINISHED\|FAILED\|STOPPED" $L/chain_hg.log; do sleep 60; done
grep -q "CHAIN FINISHED\|STOPPED" $L/chain_hg.log || { echo "regression chain failed"; exit 1; }
sleep 30; rm -f $L/chain.stop
pgrep -f "chain_remote|run_m[123]" > /dev/null && { echo "BUSY: a chain is still running"; exit 1; }
[ "$(lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -c ':4500[0-7]')" = 0 ] || { echo "BUSY: realm ports in use"; exit 1; }
cd $R/azerothcore-wotlk/modules/mod-playerbots && [ "$(git rev-parse --short=8 HEAD)" = 5236820b ] || { echo "playerbots is not 5236820b"; exit 1; }
git fetch -q /tmp/pb-h.bundle heroic-r14 && git merge -q --ff-only FETCH_HEAD; git log --oneline -1 | cut -c1-70
cd $R && git fetch -q /tmp/mgmt-h.bundle heroic-regress-2026-12-16:heroic-sync-tmp && sh /tmp/ffmerge.sh $R
cat > ~/heroic-h-go.sh <<'GO'
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
cd $R/azerothcore-wotlk
nice -n 10 cmake --build var/build/obj --target worldserver -j8 > ~/build-heroic-m34.log 2>&1; echo exit=$? >> ~/build-heroic-m34.log
grep -q "error:" ~/build-heroic-m34.log && { echo "BUILD FAILED"; exit 1; }
grep -q "exit=0" ~/build-heroic-m34.log || { echo "BUILD FAILED (exit)"; exit 1; }
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m34-1219 && shasum -a 256 var/bin/ws-m34-1219 | cut -d' ' -f1 > ~/.heroic-binary-sha-m34
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m34) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
echo "BUILT $HEROIC_BINARY_SHA $(date +%H:%M)"
cd $R/docs/investigations/heroic-unified-2026-12-16 && ./chain_remote.sh run_m34.py ops/home-h.plans
GO
(nohup zsh -l ~/heroic-h-go.sh > $L/chain_hh.log 2>&1 &)
sleep 20; tail -2 ~/build-heroic-m34.log | cut -c1-120; date +%H:%M
