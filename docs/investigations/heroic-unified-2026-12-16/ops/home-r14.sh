R=/Users/pengjinfei/IdeaProjects/github/wow335
cd $R/azerothcore-wotlk
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m14b-1218 && shasum -a 256 var/bin/ws-m14b-1218 | cut -d' ' -f1 > ~/.heroic-binary-sha-m14
cmp -s var/bin/ws-m14b-1218 var/bin/ws-m13-1218 && echo "SAME AS m13 - not rebuilt" || echo "differs from m13"
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m14) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
ls $WOW335_DATA/investigations/heroic-unified-2026-12-16 | tail -3 | tr '\n' ' '; echo
cd $R/docs/investigations/heroic-unified-2026-12-16
L=$WOW335_DATA/investigations/heroic-unified-2026-12-16
P=1:gd,2:gd,3:up,4:up,5:uk,6:dtk,7:fos,8:hol
python3 run_m14.py --plan $P --batch q14 2>&1 | tail -1 || exit 1
(nohup zsh -c "python3 -u run_m14.py --plan $P --batch q14 --run > $L/q14.log 2>&1; cd $R && python3 tools/runlab/deathtable.py $L/q14 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $L/q14-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 60; grep -c QUEUED $L/q14.log; grep -c Traceback $L/q14.log; date +%H:%M
