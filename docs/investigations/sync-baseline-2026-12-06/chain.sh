#!/bin/zsh
# Run the post-sync baselines and the 100 ms HoL/AK batches back to back; stop at the first failure.
cd "${0:A:h}"
for spec in ${@:-"hos" "ak" "hol" "nexus" "hol 100" "ak 100"}; do
  set -- ${=spec}
  args=(--dungeon $1); [ -n "$2" ] && args+=(--react $2)
  log=$1${2:+-react$2}.log
  python3 -u run.py $args --run > $log 2>&1 || { echo "FAILED $spec $(date +%H:%M)"; exit 1; }
  echo "DONE $spec $(date +%H:%M)"
done
echo "CHAIN FINISHED"
