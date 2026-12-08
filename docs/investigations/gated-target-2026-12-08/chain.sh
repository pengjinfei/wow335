#!/bin/zsh
# Run cos, hos, ak back to back; stop at the first failure.
cd "${0:A:h}"
# instance_reset pushed a year ahead on all realms at 11:52 (servers stopped), as scripts/restart_realm.sh does
for d in cos hos ak; do
  python3 run.py --dungeon $d > $d-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $d $(date +%H:%M)"; exit 1; }
  python3 -u run.py --dungeon $d --run > $d.log 2>&1 || { echo "FAILED $d $(date +%H:%M)"; exit 1; }
  echo "DONE $d $(date +%H:%M)"
done
echo "CHAIN FINISHED"
