# Round 36 on home-mbp: sync playerbots a89454e6 -> heroic-r14 (68af7efe), build ws-m42-1220, the all-dungeon regression hm1-hm3.
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
pgrep -f "chain_remote|run_m[1234]" > /dev/null && { echo "BUSY: a chain is still running"; exit 1; }
[ "$(lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -c ':4500[0-7]')" = 0 ] || { echo "BUSY: realm ports in use"; exit 1; }
cd $R/azerothcore-wotlk/modules/mod-playerbots && [ "$(git rev-parse --short=8 HEAD)" = a89454e6 ] || { echo "playerbots is not a89454e6"; exit 1; }
[ ! -e $R/azerothcore-wotlk/var/bin/ws-m42-1220 ] && [ ! -e $L/chain.stop ] || exit 1
git fetch -q /tmp/pb-r.bundle heroic-r14 && git merge -q --ff-only FETCH_HEAD || exit 1
git log --oneline -1 | cut -c1-70
cd $R && git fetch -q /tmp/mgmt-r.bundle heroic-regress-2026-12-16:heroic-sync-tmp && sh /tmp/ffmerge.sh $R || exit 1
[ -f $R/docs/investigations/heroic-unified-2026-12-16/run_m42.py ] || exit 1
cat > ~/heroic-q-go.sh <<'GO'
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
cd $R/azerothcore-wotlk
nice -n 10 cmake --build var/build/obj --target worldserver -j4 > ~/build-heroic-m42.log 2>&1; echo exit=$? >> ~/build-heroic-m42.log
grep -q "error:" ~/build-heroic-m42.log && { echo "BUILD FAILED"; exit 1; }
grep -q "exit=0" ~/build-heroic-m42.log || { echo "BUILD FAILED (exit)"; exit 1; }
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m42-1220 && shasum -a 256 var/bin/ws-m42-1220 | cut -d' ' -f1 > ~/.heroic-binary-sha-m42
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m42) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
echo "BUILT $HEROIC_BINARY_SHA $(date +%H:%M)"
cd $R/docs/investigations/heroic-unified-2026-12-16 && ./chain_remote.sh run_m42.py ops/home-q.plans
GO
(nohup zsh -l ~/heroic-q-go.sh > $L/chain_hq.log 2>&1 &)
sleep 20; tail -2 ~/build-heroic-m42.log | cut -c1-120; date +%H:%M
