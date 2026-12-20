#!/bin/zsh
# Round 35 on ws-m41-1220: Gundrak (Slad'ran rim, crossing gather), Oculus (entrance crossing, Urom patches), Drak'Tharon (last enemy not sheeped), Nexus (tank mana). lx1-lx2.
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(lx1 1:gd,2:gd,3:oc,4:oc,5:gd,6:oc,7:dtk,8:nexus
       lx2 1:gd,2:gd,3:oc,4:oc,5:gd,6:oc,7:dtk,8:nexus)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m41.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m41.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
