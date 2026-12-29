#!/bin/zsh
# usage: chain_sync122.sh <batch> <plan> ...   merged build, one batch after another; stop at the first controller failure
cd "${0:A:h}"
logs=$WOW335_DATA/investigations/${0:A:h:t}
for batch plan in "$@"; do
  [[ -e $logs/$batch/closure.json ]] && { echo "SKIP $batch"; continue; }
  python3 run_m122.py --plan $plan --batch $batch > $logs/$batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u run_m122.py --plan $plan --batch $batch --run > $logs/$batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  echo "DONE $batch $(date +%H:%M)"
done
echo "CHAIN FINISHED"
