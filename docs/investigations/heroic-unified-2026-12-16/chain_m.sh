#!/bin/zsh
# Round 24 on ws-m30-1219: the three fixes of fix27 in the dungeons they touch (Ahn'kahet, Utgarde Pinnacle, Pit of Saron).
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(lg0 1:ak,2:ak,3:ak,4:up,5:up,6:pos,7:pos,8:pos
       lg1 1:ak,2:ak,3:ak,4:up,5:up,6:pos,7:pos,8:pos)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m30.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m30.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
