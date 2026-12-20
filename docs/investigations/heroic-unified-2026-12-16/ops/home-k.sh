# Round 30 on home-mbp: sync playerbots 42a16ba0 -> heroic-r14 (pull end waits for a mob beyond 40 yd; Deep Freeze diagnostic), build ws-m37-1220, hr1-hr3 (all-dungeon regression, 8 lanes each).
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
rm -f $L/chain.stop
pgrep -f "chain_remote|run_m[123]" > /dev/null && { echo "BUSY: a chain is still running"; exit 1; }
[ "$(lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -c ':4500[0-7]')" = 0 ] || { echo "BUSY: realm ports in use"; exit 1; }
cd $R/azerothcore-wotlk/modules/mod-playerbots && [ "$(git rev-parse --short=8 HEAD)" = 42a16ba0 ] || { echo "playerbots is not 42a16ba0"; exit 1; }
git fetch -q /tmp/pb-k.bundle heroic-r14 && git merge -q --ff-only FETCH_HEAD; git log --oneline -1 | cut -c1-70
cd $R && git fetch -q /tmp/mgmt-k.bundle heroic-regress-2026-12-16:heroic-sync-tmp && sh /tmp/ffmerge.sh $R
cat > ~/heroic-k-go.sh <<'GO'
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
cd $R/azerothcore-wotlk
nice -n 10 cmake --build var/build/obj --target worldserver -j8 > ~/build-heroic-m37.log 2>&1; echo exit=$? >> ~/build-heroic-m37.log
grep -q "error:" ~/build-heroic-m37.log && { echo "BUILD FAILED"; exit 1; }
grep -q "exit=0" ~/build-heroic-m37.log || { echo "BUILD FAILED (exit)"; exit 1; }
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m37-1220 && shasum -a 256 var/bin/ws-m37-1220 | cut -d' ' -f1 > ~/.heroic-binary-sha-m37
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m37) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
echo "BUILT $HEROIC_BINARY_SHA $(date +%H:%M)"
cd $R/docs/investigations/heroic-unified-2026-12-16 && ./chain_remote.sh run_m37.py ops/home-k.plans
GO
(nohup zsh -l ~/heroic-k-go.sh > $L/chain_hk.log 2>&1 &)
sleep 20; tail -2 ~/build-heroic-m37.log | cut -c1-120; date +%H:%M
