#!/bin/zsh
# Round 34 = the all-dungeon regression on ws-m40-1220 (66 runs with home-mbp hw1-hw3 and WSL ww1-ww3): lw1-lw3, Halls of Reflection only here.
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(lw1 1:hor,2:hol,3:ak,4:up,5:hos,6:pos,7:an,8:nexus
       lw2 1:hor,2:uk,3:fos,4:toc,5:vh,6:oc,7:dtk,8:gd
       lw3 1:hor,2:hor,3:cos,4:oc,5:ak,6:vh,7:pos,8:up)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m40.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m40.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
