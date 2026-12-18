W=$(wslpath 'C:\Users\pengjinfei')
cd ~/IdeaProjects/github/wow335
tail -1 ~/build-heroic-m8.log; grep -c "error:" ~/build-heroic-m8.log; grep -c "DungeonRunActions" ~/build-heroic-m8.log
cd azerothcore-wotlk
ls -la --time-style=+%H:%M var/build/obj/src/server/apps/worldserver | awk '{print "built", $6}'
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m8-1218 && sha256sum var/bin/ws-m8-1218 | cut -d' ' -f1 > ~/.heroic-binary-sha-m8
cmp -s var/bin/ws-m8-1218 var/bin/ws-m7-1218 && echo "SAME AS m7 - not rebuilt" || echo "differs from m7"
. ~/.heroic-env; export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m8)
cd ../docs/investigations/heroic-unified-2026-12-16
L=~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
P=1:up,2:up,3:up,4:up,5:up,6:up
python3 run_m8.py --plan $P --batch x8 2>&1 | tail -1 || exit 1
(setsid nohup bash -c "python3 -u run_m8.py --plan $P --batch x8 --run > $L/x8.log 2>&1; cd ~/IdeaProjects/github/wow335 && python3 tools/runlab/deathtable.py $L/x8 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay > $L/x8-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 120; grep -c QUEUED $L/x8.log; grep -c Traceback $L/x8.log; date +%H:%M
