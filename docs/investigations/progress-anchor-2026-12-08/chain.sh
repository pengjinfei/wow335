#!/bin/zsh
# Regression: hos on realms 1-2, nexus on 3-4, ak on 5-6, side by side (instance_reset was pushed a year ahead at 11:52).
cd "${0:A:h}"
set -A plan hos 1,2 nexus 3,4 ak 5,6
for d r in $plan; do
  python3 run.py --dungeon $d --realms $r > $d-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $d $(date +%H:%M)"; exit 1; }
done
for d r in $plan; do
  ( python3 -u run.py --dungeon $d --realms $r --run > $d.log 2>&1 && echo "DONE $d $(date +%H:%M)" || echo "FAILED $d $(date +%H:%M)" ) >> chain.log &
  sleep 20
done
wait
echo "CHAIN FINISHED" >> chain.log
