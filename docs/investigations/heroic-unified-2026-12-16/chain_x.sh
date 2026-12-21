#!/bin/zsh
# Round 36 = the all-dungeon regression on ws-m42-1220 (66 runs with home-mbp hm1-hm3 and WSL wm1-wm3): lm1r, lm2, lm3, Halls of Reflection only here.
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
# Unfinished rows from a1 and the interrupted lm1 launch, checked against runs.json with all eight ports idle.
export HEROIC_INTERRUPTED="1:2798+2894,2:2784+2879,3:2794+2889,4:2885,5:2847,6:2816,7:2836"
plans=(lm1r 1:hor,2:hol,3:ak,4:up,5:hos,6:pos,7:an,8:nexus
       lm2 1:hor,2:uk,3:fos,4:toc,5:vh,6:oc,7:dtk,8:gd
       lm3 1:hor,2:hor,3:cos,4:oc,5:ak,6:vh,7:pos,8:up)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m42.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m42.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
