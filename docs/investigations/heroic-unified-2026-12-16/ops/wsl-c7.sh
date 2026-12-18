W=$(wslpath 'C:\Users\pengjinfei')
cd ~/IdeaProjects/github/wow335
git fetch -q $W/mgmt-heroic10.bundle heroic-regress-2026-12-16:heroic-sync-tmp && git merge -q --ff-only heroic-sync-tmp && git branch -D heroic-sync-tmp -q; git log --oneline -1 | cut -c1-70
ss -ltn | grep -cE ':4500[0-5] '
. ~/.heroic-env; export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m7)
L=~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
cd docs/investigations/heroic-unified-2026-12-16
(setsid nohup bash -c "./chain_fix6.sh wsl > $L/chain_fix6.log 2>&1" > /dev/null 2>&1 &)
sleep 100; cat $L/chain_fix6.log; tail -1 $L/x6-preflight.log | cut -c1-160; grep -c QUEUED $L/x6.log; date +%H:%M
