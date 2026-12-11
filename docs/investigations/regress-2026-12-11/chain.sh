#!/bin/zsh
# The four regression calls back to back; stop at the first failure.
cd "${0:A:h}"
plans=(r1 1:vh,2:uk,3:an,4:gd,5:fos,6:nexus,7:hos,8:hol
       r2 1:vh,2:an,3:uk,4:fos,5:gd,6:ak,7:cos,8:toc
       r3 1:up,2:dtk,3:dtk,4:up,5:ak,6:nexus,7:hos,8:hol
       r4 6:cos,7:toc)
for batch plan in $plans; do
  python3 run.py --plan $plan --batch $batch > $batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run.py --plan $plan --batch $batch --run > $batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
