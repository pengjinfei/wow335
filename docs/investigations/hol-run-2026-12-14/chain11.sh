#!/bin/zsh
# b18 alone (ws-hol-t1 + G1 S1 R1 V1 V2 V4 V5 V4' V6 + navmesh 602 walkableHeight 13) back to back; stop at the first failure.
cd "${0:A:h}"
P=1:hol,2:hol,3:hol,4:hol,5:hol,6:hol,7:hol,8:hol
for batch in b18; do
  /opt/homebrew/bin/python3 run.py --plan $P --batch $batch > $batch-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  /opt/homebrew/bin/python3 -u run.py --plan $P --batch $batch --run > $batch.log 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  echo "DONE $batch $(date +%H:%M)"
done
