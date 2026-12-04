#!/bin/bash
# Runs the four pull-margin regression batches one after another; stops at the first failed batch.
cd "$(dirname "$0")"
# Refuse to start on battery: caffeinate cannot keep a Mac on battery awake (11-17 batch voided).
pmset -g batt | head -1 | grep -q "AC Power" || { echo "ON BATTERY"; exit 1; }
for d in an hol fos up; do
  echo "START $d $(date '+%F %T')"
  (cd pullmargin-$d-1118 && python3 -u run.py --run > run.log 2>&1) || { echo "FAILED $d"; exit 1; }
  grep -q "ALL FIVE CLOSED" pullmargin-$d-1118/run.log || { echo "NOT CLOSED $d"; exit 1; }
  echo "DONE $d $(date '+%F %T')"
done
echo "CHAIN DONE"
