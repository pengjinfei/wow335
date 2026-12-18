R=/Users/pengjinfei/IdeaProjects/github/wow335
cd $R/azerothcore-wotlk
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m15-1218 && shasum -a 256 var/bin/ws-m15-1218 | cut -d' ' -f1 > ~/.heroic-binary-sha-m15
cmp -s var/bin/ws-m15-1218 var/bin/ws-m14b-1218 && echo "SAME AS m14b - not rebuilt" || echo "differs from m14b"
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m15) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
ls $WOW335_DATA/investigations/heroic-unified-2026-12-16 | tail -3 | tr '\n' ' '; echo
cd $R/docs/investigations/heroic-unified-2026-12-16
L=$WOW335_DATA/investigations/heroic-unified-2026-12-16
P=1:up,2:up,3:up,4:up,5:ak,6:ak,7:up,8:up
python3 run_m15.py --plan $P --batch q15 2>&1 | tail -1 || exit 1
(nohup zsh -c "python3 -u run_m15.py --plan $P --batch q15 --run > $L/q15.log 2>&1; cd $R && python3 tools/runlab/deathtable.py $L/q15 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $L/q15-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 60; grep -c QUEUED $L/q15.log; grep -c Traceback $L/q15.log; date +%H:%M
