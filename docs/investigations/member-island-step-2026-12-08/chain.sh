#!/bin/zsh
# Regression 1208h: ak on realms 1-4, nexus on 5-8, side by side.
cd "${0:A:h}"
set -A plan ak 1,2,3,4 nexus 5,6,7,8
for d r in $plan; do
  python3 run.py --dungeon $d --realms $r > $d-preflight.log 2>&1 || { echo "PREFLIGHT FAILED $d $(date +%H:%M)"; exit 1; }
done
for d r in $plan; do
  ( python3 -u run.py --dungeon $d --realms $r --run > $d.log 2>&1 && echo "DONE $d $(date +%H:%M)" || echo "FAILED $d $(date +%H:%M)" ) >> chain.log &
  sleep 20
done
wait
echo "CHAIN FINISHED" >> chain.log
