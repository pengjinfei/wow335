R=/Users/pengjinfei/IdeaProjects/github/wow335
cd $R/azerothcore-wotlk
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m16-1218 && shasum -a 256 var/bin/ws-m16-1218 | cut -d' ' -f1 > ~/.heroic-binary-sha-m16
cmp -s var/bin/ws-m16-1218 var/bin/ws-m15-1218 && echo "SAME AS m15 - not rebuilt" || echo "differs from m15"
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m16) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
ls $WOW335_DATA/investigations/heroic-unified-2026-12-16 | tail -3 | tr '\n' ' '; echo
cd $R/docs/investigations/heroic-unified-2026-12-16
L=$WOW335_DATA/investigations/heroic-unified-2026-12-16
P=1:up,2:up,3:up,4:up,5:dtk,6:hol,7:gd,8:gd
python3 run_m16.py --plan $P --batch q16 2>&1 | tail -1 || exit 1
(nohup zsh -c "python3 -u run_m16.py --plan $P --batch q16 --run > $L/q16.log 2>&1; cd $R && python3 tools/runlab/deathtable.py $L/q16 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $L/q16-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 60; grep -c QUEUED $L/q16.log; grep -c Traceback $L/q16.log; date +%H:%M
