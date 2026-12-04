#!/bin/zsh
# 2026-11-17 regression round: nexus, an, hol, fos, up in turn on realms 1-5, after the 12:00 daily reset.
# Each batch starts only if the previous one closed cleanly.
E="${0:A:h}"
while [[ $(date +%H%M) < 1202 ]]; do sleep 30; done
for k in nexus an hol fos up; do
  cd "$E/regress-$k-1117" || exit 1
  echo "$(date '+%F %T') start $k"
  python3 -u run.py --run > run.log 2>&1
  grep -q "ALL FIVE CLOSED" run.log || { echo "$(date '+%F %T') $k did not close cleanly"; exit 1; }
  echo "$(date '+%F %T') done $k: $(grep -c ' kill ' run.log) kills"
done
echo "$(date '+%F %T') CHAIN DONE"
