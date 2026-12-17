#!/bin/zsh
# The two verification batches of the third fix round (f4, f5); stop at the first controller failure.
cd "${0:A:h}"
export WOW335_DATA=${WOW335_DATA:-$(cd ../../../azerothcore-wotlk && pwd -P)/../../wow335-data}
logs=$WOW335_DATA/investigations/${0:A:h:t}
plans=(f4 1:dtk,2:nexus,3:gd,4:uk,5:dtk,6:nexus,7:gd,8:uk
       f5 1:pos,2:pos,3:pos,4:hor,5:hor,6:hos,7:hos,8:fos)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_fix3.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_fix3.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
