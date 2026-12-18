W=$(wslpath 'C:\Users\pengjinfei')
cd ~/IdeaProjects/github/wow335
tail -1 ~/build-heroic-m13.log; grep -c "error:" ~/build-heroic-m13.log; grep -c "RtiAction" ~/build-heroic-m13.log
cd azerothcore-wotlk
ls -la --time-style=+%H:%M var/build/obj/src/server/apps/worldserver | awk '{print "built", $6}'
cp var/build/obj/src/server/apps/worldserver var/bin/ws-m13-1218 && sha256sum var/bin/ws-m13-1218 | cut -d' ' -f1 > ~/.heroic-binary-sha-m13
cmp -s var/bin/ws-m13-1218 var/bin/ws-m12-1218 && echo "SAME AS m12 - not rebuilt" || echo "differs from m12"
. ~/.heroic-env; export HEROIC_BINARY_SHA=$(cat ~/.heroic-binary-sha-m13)
cd ../docs/investigations/heroic-unified-2026-12-16
L=~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
P=1:uk,2:uk,3:gd,4:gd,5:nexus,6:pos
python3 run_m13.py --plan $P --batch x13 2>&1 | tail -1 || exit 1
(setsid nohup bash -c "python3 -u run_m13.py --plan $P --batch x13 --run > $L/x13.log 2>&1; cd ~/IdeaProjects/github/wow335 && python3 tools/runlab/deathtable.py $L/x13 --names $HEROIC_PRIVATE/mysql-ro.cnf --replay > $L/x13-deathtable.log 2>&1" > /dev/null 2>&1 &)
sleep 120; grep -c QUEUED $L/x13.log; grep -c Traceback $L/x13.log; date +%H:%M
