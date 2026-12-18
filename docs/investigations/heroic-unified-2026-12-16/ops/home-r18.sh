R=/Users/pengjinfei/IdeaProjects/github/wow335
cd $R/azerothcore-wotlk
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m17) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
ls $WOW335_DATA/investigations/heroic-unified-2026-12-16 | tail -3 | tr '\n' ' '; echo
cd $R/docs/investigations/heroic-unified-2026-12-16
L=$WOW335_DATA/investigations/heroic-unified-2026-12-16
P=1:up,2:up,3:up,4:up,5:up,6:up,7:up,8:up
python3 run_m18.py --plan $P --batch q18 2>&1 | tail -1 || exit 1
(nohup zsh -c "python3 -u run_m18.py --plan $P --batch q18 --run > $L/q18.log 2>&1; cd $R && python3 tools/runlab/deathtable.py $L/q18 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $L/q18-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 60; grep -c QUEUED $L/q18.log; grep -c Traceback $L/q18.log; date +%H:%M
