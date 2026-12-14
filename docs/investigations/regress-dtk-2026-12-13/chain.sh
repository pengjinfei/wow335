#!/bin/zsh
# The two regression calls back to back; stop at the first failure. HoR left out (user, 2026-12-13).
cd "${0:A:h}"
plans=(q1 1:vh,2:gd,3:ak,4:an,5:fos,6:nexus,7:hos,8:hol
       q2 1:up,2:uk,3:cos,4:toc,5:pos,6:nexus,7:ak,8:hol)
for batch plan in $plans; do
  /opt/homebrew/bin/python3 run.py --plan $plan --batch $batch > $batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  /opt/homebrew/bin/python3 -u run.py --plan $plan --batch $batch --run > $batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
