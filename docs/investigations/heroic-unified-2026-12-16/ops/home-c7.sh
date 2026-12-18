R=/Users/pengjinfei/IdeaProjects/github/wow335
git -C $R merge -q --ff-only heroic-sync-tmp && git -C $R branch -D heroic-sync-tmp -q; git -C $R log --oneline -1 | cut -c1-70
for p in 8085 45001 45002 45003 45004 45005 45006 45007; do lsof -nP -iTCP:$p -sTCP:LISTEN 2>/dev/null | tail -n +2; done | wc -l
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m7) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
cd $R/docs/investigations/heroic-unified-2026-12-16
(nohup ./chain_fix6.sh home > $WOW335_DATA/investigations/heroic-unified-2026-12-16/chain_fix6.log 2>&1 &)
sleep 90; cat $WOW335_DATA/investigations/heroic-unified-2026-12-16/chain_fix6.log; tail -1 $WOW335_DATA/investigations/heroic-unified-2026-12-16/q6-preflight.log | cut -c1-160; grep -c QUEUED $WOW335_DATA/investigations/heroic-unified-2026-12-16/q6.log; date +%H:%M
