#!/bin/zsh
# Run the three DynamicReactDelay regression batches back to back; stop at the first failure.
cd "${0:A:h}"
for d in hos-react250-b2-1205 hol-react250-1205 ak-react250-1205; do
  (cd $d && python3 -u run.py --run > run.log 2>&1) || { echo "FAILED $d"; exit 1; }
  echo "DONE $d $(date +%H:%M)"
done
echo "CHAIN FINISHED"
