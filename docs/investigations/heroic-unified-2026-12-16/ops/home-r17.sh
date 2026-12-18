R=/Users/pengjinfei/IdeaProjects/github/wow335
cd $R/azerothcore-wotlk
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m17-1218 && shasum -a 256 var/bin/ws-m17-1218 | cut -d' ' -f1 > ~/.heroic-binary-sha-m17
cmp -s var/bin/ws-m17-1218 var/bin/ws-m16-1218 && echo "SAME AS m16 - not rebuilt" || echo "differs from m16"
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m17) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
ls $WOW335_DATA/investigations/heroic-unified-2026-12-16 | tail -3 | tr '\n' ' '; echo
cd $R/docs/investigations/heroic-unified-2026-12-16
L=$WOW335_DATA/investigations/heroic-unified-2026-12-16
P=1:up,2:up,3:up,4:up,5:up,6:up,7:up,8:up
python3 run_m17.py --plan $P --batch q17 2>&1 | tail -1 || exit 1
(nohup zsh -c "python3 -u run_m17.py --plan $P --batch q17 --run > $L/q17.log 2>&1; cd $R && python3 tools/runlab/deathtable.py $L/q17 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $L/q17-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 60; grep -c QUEUED $L/q17.log; grep -c Traceback $L/q17.log; date +%H:%M
