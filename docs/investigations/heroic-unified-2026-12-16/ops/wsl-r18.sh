W=$(wslpath 'C:\Users\pengjinfei')
cd ~/IdeaProjects/github/wow335
cd azerothcore-wotlk
. ~/.heroic-env; export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m17)
cd ../docs/investigations/heroic-unified-2026-12-16
L=~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
P=1:up,2:up,3:up,4:up,5:up,6:up
python3 run_m18.py --plan $P --batch x18 2>&1 | tail -1 || exit 1
(setsid nohup bash -c "python3 -u run_m18.py --plan $P --batch x18 --run > $L/x18.log 2>&1; cd ~/IdeaProjects/github/wow335 && python3 tools/runlab/deathtable.py $L/x18 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay > $L/x18-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 120; grep -c QUEUED $L/x18.log; grep -c Traceback $L/x18.log; date +%H:%M
