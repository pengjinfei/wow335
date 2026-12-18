W=$(wslpath 'C:\Users\pengjinfei')
cd ~/IdeaProjects/github/wow335
tail -1 ~/build-heroic-m14.log; grep -c "error:" ~/build-heroic-m14.log
cd azerothcore-wotlk
ls -la --time-style=+%H:%M var/build/obj/src/server/apps/worldserver | awk '{print "built", $6}'
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m14b-1218 && sha256sum var/bin/ws-m14b-1218 | cut -d' ' -f1 > ~/.heroic-binary-sha-m14
cmp -s var/bin/ws-m14b-1218 var/bin/ws-m13-1218 && echo "SAME AS m13 - not rebuilt" || echo "differs from m13"
. ~/.heroic-env; export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m14)
cd ../docs/investigations/heroic-unified-2026-12-16
L=~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
P=1:gd,2:up,3:uk,4:uk,5:nexus,6:pos
python3 run_m14.py --plan $P --batch x14 2>&1 | tail -1 || exit 1
(setsid nohup bash -c "python3 -u run_m14.py --plan $P --batch x14 --run > $L/x14.log 2>&1; cd ~/IdeaProjects/github/wow335 && python3 tools/runlab/deathtable.py $L/x14 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay > $L/x14-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 120; grep -c QUEUED $L/x14.log; grep -c Traceback $L/x14.log; date +%H:%M
