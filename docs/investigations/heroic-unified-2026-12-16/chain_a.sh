#!/bin/zsh
# Round 17 on ws-m22-1219: all 16 dungeons, instant items used on the move.
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(a0 1:vh,2:vh,3:vh,4:vh,5:vh,6:vh,7:vh,8:vh
       a1 1:ak,2:hos,3:hor,4:pos,5:oc,6:fos,7:nexus,8:vh
       a2 1:hol,2:up,3:dtk,4:gd,5:cos,6:an,7:uk,8:toc)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m22.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m22.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
