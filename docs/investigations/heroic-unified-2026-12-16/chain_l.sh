#!/bin/zsh
# Second half of the 64-run regression on ws-m26-1219 (home-mbp runs hf1-hf4): lf5-lf8, Halls of Reflection included.
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(lf5 1:hol,2:ak,3:up,4:hos,5:pos,6:an,7:nexus,8:cos
       lf6 1:uk,2:fos,3:toc,4:hor,5:vh,6:oc,7:dtk,8:gd
       lf7 1:nexus,2:cos,3:hol,4:ak,5:up,6:hos,7:pos,8:an
       lf8 1:dtk,2:gd,3:uk,4:fos,5:toc,6:hor,7:vh,8:oc)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m26.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m26.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
