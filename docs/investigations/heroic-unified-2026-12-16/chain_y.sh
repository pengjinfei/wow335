#!/bin/zsh
# Round 15 on ws-m19-1219: Ahn'kahet and the Violet Hold only, two batches of four runs each.
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(y1 1:ak,2:vh,3:ak,4:vh,5:ak,6:vh,7:ak,8:vh
       y2 1:vh,2:ak,3:vh,4:ak,5:vh,6:ak,7:vh,8:ak)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m19.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m19.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
