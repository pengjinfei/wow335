#!/bin/zsh
# Unified regression on ws-m17-1218 (round 13 build): the eight screening plans of chain.sh, 16 dungeons x 4 runs.
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(u1 1:pos,2:an,3:nexus,4:cos,5:hol,6:ak,7:up,8:hos
       u2 1:vh,2:oc,3:dtk,4:gd,5:uk,6:fos,7:toc,8:hor
       u3 1:up,2:hos,3:pos,4:an,5:nexus,6:cos,7:hol,8:ak
       u4 1:toc,2:hor,3:vh,4:oc,5:dtk,6:gd,7:uk,8:fos
       u5 1:hol,2:ak,3:up,4:hos,5:pos,6:an,7:nexus,8:cos
       u6 1:uk,2:fos,3:toc,4:hor,5:vh,6:oc,7:dtk,8:gd
       u7 1:nexus,2:cos,3:hol,4:ak,5:up,6:hos,7:pos,8:an
       u8 1:dtk,2:gd,3:uk,4:fos,5:toc,6:hor,7:vh,8:oc)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_m17.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m17.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  (cd ../../.. && python3 tools/runlab/deathtable.py $logs/$batch --names $HEROIC_PRIVATE/mysql-ro.cnf --replay --shots > $logs/$batch-deathtable.log 2>&1)
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
