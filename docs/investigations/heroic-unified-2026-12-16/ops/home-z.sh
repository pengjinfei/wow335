# Round 16 on home-mbp: sync to playerbots 249bbff0, build ws-m21-1219, chain hz1/hz2.
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
pgrep -f "chain_remote|run_m[12]" > /dev/null && { echo "BUSY: a chain is still running"; exit 1; }
[ "$(lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -c ':4500[0-7]')" = 0 ] || { echo "BUSY: realm ports in use"; exit 1; }
cd $R/azerothcore-wotlk/modules/mod-playerbots && git fetch -q /tmp/pb-r16.bundle heroic-r14 && git merge -q --ff-only FETCH_HEAD; git log --oneline -1 | cut -c1-70
cd $R && git fetch -q /tmp/mgmt-r16.bundle heroic-regress-2026-12-16:heroic-sync-tmp && sh /tmp/ffmerge.sh $R
cat > ~/heroic-z-go.sh <<'GO'
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
cd $R/azerothcore-wotlk
nice -n 10 cmake --build var/build/obj --target worldserver -j8 > ~/build-heroic-m21.log 2>&1; echo exit=$? >> ~/build-heroic-m21.log
grep -q "error:" ~/build-heroic-m21.log && { echo "BUILD FAILED"; exit 1; }
grep -q "exit=0" ~/build-heroic-m21.log || { echo "BUILD FAILED (exit)"; exit 1; }
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m21-1219 && shasum -a 256 var/bin/ws-m21-1219 | cut -d' ' -f1 > ~/.heroic-binary-sha-m21
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m21) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
echo "BUILT $HEROIC_BINARY_SHA $(date +%H:%M)"
cd $R/docs/investigations/heroic-unified-2026-12-16 && ./chain_remote.sh run_m21.py ops/home-z.plans
GO
(nohup zsh -l ~/heroic-z-go.sh > $L/chain_hz.log 2>&1 &)
sleep 20; tail -2 ~/build-heroic-m21.log | cut -c1-120; date +%H:%M
