#!/bin/zsh
# Round 32 on ws-m39-1220: formation spot under a standing leader, Poison Nova way out, Paletress 25% hold (with home-mbp ht1-ht2 and WSL wt1-wt2): lt1-lt2.
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(lt1 1:toc,2:toc,3:gd,4:gd,5:oc,6:oc,7:an,8:fos
       lt2 1:toc,2:toc,3:gd,4:gd,5:oc,6:oc,7:an,8:fos)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m39.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m39.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
