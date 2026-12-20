#!/bin/zsh
# Round 31 on ws-m38-1220: Paletress Tremor Totem, Oculus pack 431 hold point, Slad'ran Poison Nova (with home-mbp hs1-hs2 and WSL ws1-ws2): ls1-ls2.
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(ls1 1:oc,2:oc,3:oc,4:oc,5:toc,6:toc,7:gd,8:pos
       ls2 1:oc,2:oc,3:oc,4:oc,5:toc,6:toc,7:gd,8:pos)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m38.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m38.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
