W=$(wslpath 'C:\Users\pengjinfei')
cd ~/IdeaProjects/github/wow335
tail -1 ~/build-heroic-m10.log; grep -c "error:" ~/build-heroic-m10.log; grep -c "DungeonRunActions" ~/build-heroic-m10.log
cd azerothcore-wotlk
ls -la --time-style=+%H:%M var/build/obj/src/server/apps/worldserver | awk '{print "built", $6}'
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m10-1218 && sha256sum var/bin/ws-m10-1218 | cut -d' ' -f1 > ~/.heroic-binary-sha-m10
cmp -s var/bin/ws-m10-1218 var/bin/ws-m9-1218 && echo "SAME AS m9 - not rebuilt" || echo "differs from m9"
. ~/.heroic-env; export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m10)
cd ../docs/investigations/heroic-unified-2026-12-16
L=~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
P=1:up,2:up,3:up,4:uk,5:gd,6:gd
python3 run_m10.py --plan $P --batch x10 2>&1 | tail -1 || exit 1
(setsid nohup bash -c "python3 -u run_m10.py --plan $P --batch x10 --run > $L/x10.log 2>&1; cd ~/IdeaProjects/github/wow335 && python3 tools/runlab/deathtable.py $L/x10 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay > $L/x10-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 120; grep -c QUEUED $L/x10.log; grep -c Traceback $L/x10.log; date +%H:%M
