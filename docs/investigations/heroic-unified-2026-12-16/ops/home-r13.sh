R=/Users/pengjinfei/IdeaProjects/github/wow335
cd $R/azerothcore-wotlk
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m13-1218 && shasum -a 256 var/bin/ws-m13-1218 | cut -d' ' -f1 > ~/.heroic-binary-sha-m13
cmp -s var/bin/ws-m13-1218 var/bin/ws-m12-1218 && echo "SAME AS m12 - not rebuilt" || echo "differs from m12"
export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m13) HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) WOW335_DATA=/Users/pengjinfei/IdeaProjects/github/wow335-data
ls $WOW335_DATA/investigations/heroic-unified-2026-12-16 | tail -3 | tr '\n' ' '; echo
cd $R/docs/investigations/heroic-unified-2026-12-16
L=$WOW335_DATA/investigations/heroic-unified-2026-12-16
P=1:uk,2:uk,3:uk,4:gd,5:gd,6:nexus,7:dtk,8:pos
python3 run_m13.py --plan $P --batch q13 2>&1 | tail -1 || exit 1
(nohup zsh -c "python3 -u run_m13.py --plan $P --batch q13 --run > $L/q13.log 2>&1; cd $R && python3 tools/runlab/deathtable.py $L/q13 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $L/q13-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 60; grep -c QUEUED $L/q13.log; grep -c Traceback $L/q13.log; date +%H:%M
