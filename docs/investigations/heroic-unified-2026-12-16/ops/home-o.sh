# Round 34 on home-mbp: the all-dungeon regression on ws-m40-1220 (already built, playerbots 1c310abc), hw1-hw3. Needs ops/home-o.plans copied in.
R=/Users/pengjinfei/IdeaProjects/github/wow335
L=/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
rm -f $L/chain.stop
pgrep -f "chain_remote|run_m[1234]" > /dev/null && { echo "BUSY: a chain is still running"; exit 1; }
[ "$(lsof -nP -iTCP -sTCP:LISTEN 2>/dev/null | grep -c ':4500[0-7]')" = 0 ] || { echo "BUSY: realm ports in use"; exit 1; }
cd $R/azerothcore-wotlk/modules/mod-playerbots && [ "$(git rev-parse --short=8 HEAD)" = 1c310abc ] || { echo "playerbots is not 1c310abc"; exit 1; }
cp /tmp/home-o.plans $R/docs/investigations/heroic-unified-2026-12-16/ops/home-o.plans
cat > ~/heroic-o-go.sh <<'GO'
R=/Users/pengjinfei/IdeaProjects/github/wow335
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m40) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
echo "START $HEROIC_BINARY_SHA $(date +%H:%M)"
cd $R/docs/investigations/heroic-unified-2026-12-16 && ./chain_remote.sh run_m40.py ops/home-o.plans
GO
(nohup zsh -l ~/heroic-o-go.sh > $L/chain_ho.log 2>&1 &)
sleep 100; cat $L/chain_ho.log; tail -2 $L/hw1-preflight.log 2>/dev/null | cut -c1-200; date +%H:%M
