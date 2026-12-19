# Round 28b on home-mbp: playerbots c2e6220e -> f35ca341 (route file only, no build), hk0 (Ahn'kahet, 8 lanes) on ws-m34-1219.
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
grep -q "CHAIN FINISHED\|STOPPED" $L/chain_hh.log || { echo "round 28 chain has not finished"; exit 1; }
rm -f $L/chain.stop
pgrep -f "chain_remote|run_m[123]" > /dev/null && { echo "BUSY: a chain is still running"; exit 1; }
[ "$(lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -c ':4500[0-7]')" = 0 ] || { echo "BUSY: realm ports in use"; exit 1; }
cd $R/azerothcore-wotlk/modules/mod-playerbots && [ "$(git rev-parse --short=8 HEAD)" = c2e6220e ] || { echo "playerbots is not c2e6220e"; exit 1; }
git fetch -q /tmp/pb-i.bundle heroic-r14 && git merge -q --ff-only FETCH_HEAD; git log --oneline -1 | cut -c1-70
git diff --stat c2e6220e HEAD | tail -1
cd $R && git fetch -q /tmp/mgmt-i.bundle heroic-regress-2026-12-16:heroic-sync-tmp && sh /tmp/ffmerge.sh $R
cat > ~/heroic-i-go.sh <<'GO'
R=/Users/pengjinfei/IdeaProjects/github/wow335
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m34) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
cd $R/docs/investigations/heroic-unified-2026-12-16 && ./chain_remote.sh run_m35.py ops/home-i.plans
GO
(nohup zsh -l ~/heroic-i-go.sh > $L/chain_hi.log 2>&1 &)
sleep 100; tail -3 $L/chain_hi.log | cut -c1-160; tail -1 $L/hk0-preflight.log | cut -c1-160; date +%H:%M
