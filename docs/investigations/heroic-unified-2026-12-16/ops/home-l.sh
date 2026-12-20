# Round 31 on home-mbp: sync playerbots 2df0ad67 -> heroic-r14 (Paletress Tremor Totem, Oculus 431 hold, Slad'ran Poison Nova), build ws-m38-1220, hs1-hs2.
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
rm -f $L/chain.stop
pgrep -f "chain_remote|run_m[123]" > /dev/null && { echo "BUSY: a chain is still running"; exit 1; }
[ "$(lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -c ':4500[0-7]')" = 0 ] || { echo "BUSY: realm ports in use"; exit 1; }
cd $R/azerothcore-wotlk/modules/mod-playerbots && [ "$(git rev-parse --short=8 HEAD)" = 2df0ad67 ] || { echo "playerbots is not 2df0ad67"; exit 1; }
git fetch -q /tmp/pb-l.bundle heroic-r14 && git merge -q --ff-only FETCH_HEAD; git log --oneline -1 | cut -c1-70
cd $R && git fetch -q /tmp/mgmt-l.bundle heroic-regress-2026-12-16:heroic-sync-tmp && sh /tmp/ffmerge.sh $R
cat > ~/heroic-l-go.sh <<'GO'
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
cd $R/azerothcore-wotlk
nice -n 10 cmake --build var/build/obj --target worldserver -j8 > ~/build-heroic-m38.log 2>&1; echo exit=$? >> ~/build-heroic-m38.log
grep -q "error:" ~/build-heroic-m38.log && { echo "BUILD FAILED"; exit 1; }
grep -q "exit=0" ~/build-heroic-m38.log || { echo "BUILD FAILED (exit)"; exit 1; }
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m38-1220 && shasum -a 256 var/bin/ws-m38-1220 | cut -d' ' -f1 > ~/.heroic-binary-sha-m38
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m38) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
echo "BUILT $HEROIC_BINARY_SHA $(date +%H:%M)"
cd $R/docs/investigations/heroic-unified-2026-12-16 && ./chain_remote.sh run_m38.py ops/home-l.plans
GO
(nohup zsh -l ~/heroic-l-go.sh > $L/chain_hl.log 2>&1 &)
sleep 20; tail -2 ~/build-heroic-m38.log | cut -c1-120; date +%H:%M
