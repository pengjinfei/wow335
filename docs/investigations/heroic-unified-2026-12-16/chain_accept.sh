#!/bin/zsh
# The eight acceptance batches (v1-v8) on the fixed build; stop at the first controller failure.
cd "${0:A:h}"
# Nested worktree: the data root sits beside the original management checkout, which the core symlink resolves to.
export WOW335_DATA=${WOW335_DATA:-$(cd ../../../azerothcore-wotlk && pwd -P)/../../wow335-data}
logs=$WOW335_DATA/investigations/${0:A:h:t}
mkdir -p $logs
plans=(v1 1:pos,2:an,3:nexus,4:cos,5:hol,6:ak,7:up,8:hos
       v2 1:vh,2:oc,3:dtk,4:gd,5:uk,6:fos,7:toc,8:hor
       v3 1:up,2:hos,3:pos,4:an,5:nexus,6:cos,7:hol,8:ak
       v4 1:toc,2:hor,3:vh,4:oc,5:dtk,6:gd,7:uk,8:fos
       v5 1:hol,2:ak,3:up,4:hos,5:pos,6:an,7:nexus,8:cos
       v6 1:uk,2:fos,3:toc,4:hor,5:vh,6:oc,7:dtk,8:gd
       v7 1:nexus,2:cos,3:hol,4:ak,5:up,6:hos,7:pos,8:an
       v8 1:dtk,2:gd,3:uk,4:fos,5:toc,6:hor,7:vh,8:oc)
for batch plan in $plans; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch (closed)"; continue; }
  python3 run_accept.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_accept.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
