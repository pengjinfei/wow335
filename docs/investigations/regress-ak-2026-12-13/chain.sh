#!/bin/zsh
# The four regression calls back to back; stop at the first failure.
cd "${0:A:h}"
plans=(r1 1:vh,2:uk,3:gd,4:an,5:fos,6:nexus,7:hos,8:hol
       r2 1:uk,2:vh,3:an,4:gd,5:nexus,6:fos,7:hol,8:hos
       r3 1:up,2:dtk,3:cos,4:toc,5:pos,6:hor,7:oc,8:up
       r4 1:dtk,2:cos,3:toc,4:pos,5:hor,6:oc,7:ak,8:ak)
for batch plan in $plans; do
  python3 run.py --plan $plan --batch $batch > $batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run.py --plan $plan --batch $batch --run > $batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
