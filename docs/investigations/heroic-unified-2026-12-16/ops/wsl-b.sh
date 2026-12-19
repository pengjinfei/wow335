# Round 18 on WSL: sync to playerbots 33dba496, build ws-m23-1219, wait for the round-17 chain, then chain wb0/wb1.
W=$(wslpath 'C:\Users\pengjinfei')
R=~/IdeaProjects/github/wow335
L=~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
until grep -q "CHAIN FINISHED\|FAILED\|STOPPED" $L/chain_wa.log; do sleep 60; done
grep -q "CHAIN FINISHED" $L/chain_wa.log || { echo "round-17 chain did not finish"; exit 1; }
sleep 30
pgrep -f "chain_remote|run_m[12]" > /dev/null && { echo "BUSY: a chain is still running"; exit 1; }
[ "$(lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -c ':4500[0-5]')" = 0 ] || { echo "BUSY: realm ports in use"; exit 1; }
cd $R/azerothcore-wotlk/modules/mod-playerbots && git fetch -q $W/pb-r18.bundle heroic-r14 && git merge -q --ff-only FETCH_HEAD; git log --oneline -1 | cut -c1-70
cd $R && git fetch -q $W/mgmt-r18.bundle heroic-regress-2026-12-16:heroic-sync-tmp && sh $W/ffmerge.sh $R
cat > ~/heroic-b-go.sh <<'GO'
R=~/IdeaProjects/github/wow335
L=~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
cd $R/azerothcore-wotlk
nice -n 10 cmake --build var/build/obj --target worldserver -j8 > ~/build-heroic-m23.log 2>&1; echo exit=$? >> ~/build-heroic-m23.log
grep -q "error:" ~/build-heroic-m23.log && { echo "BUILD FAILED"; exit 1; }
grep -q "exit=0" ~/build-heroic-m23.log || { echo "BUILD FAILED (exit)"; exit 1; }
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m23-1219 && sha256sum var/bin/ws-m23-1219 | cut -d' ' -f1 > ~/.heroic-binary-sha-m23
. ~/.heroic-env; export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m23) WOW335_DATA=~/IdeaProjects/github/wow335-data
echo "BUILT $HEROIC_BINARY_SHA $(date +%H:%M)"
cd $R/docs/investigations/heroic-unified-2026-12-16 && ./chain_remote.sh run_m23.py ops/wsl-b.plans
GO
(setsid nohup bash -l ~/heroic-b-go.sh > $L/chain_wb.log 2>&1 &)
sleep 20; tail -2 ~/build-heroic-m23.log | cut -c1-120; date +%H:%M
