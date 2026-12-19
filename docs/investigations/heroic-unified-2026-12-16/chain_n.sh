#!/bin/zsh
# Round 24b on ws-m32-1219: the patrol pull without crowd control (Ahn'kahet) and the Whirlwind diagnostic (Utgarde Pinnacle).
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(lh0 1:ak,2:ak,3:ak,4:ak,5:ak,6:up,7:up,8:up
       lh1 1:ak,2:ak,3:ak,4:ak,5:ak,6:up,7:up,8:up)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m32.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m32.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
