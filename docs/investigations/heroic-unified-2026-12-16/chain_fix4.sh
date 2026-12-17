#!/bin/bash
# Second fix round, run on each remote machine by itself: ./chain_fix4.sh home | wsl
# Needs HEROIC_BINARY_SHA and HEROIC_PRIVATE in the environment (and the WSL extras from ~/.heroic-env).
cd "$(dirname "$0")"
L=$(cd ../../.. && pwd)/../wow335-data/investigations/$(basename "$PWD"); mkdir -p "$L"
case $1 in
  home) set -- q1 1:nexus,2:uk,3:pos,4:up,5:ak,6:vh,7:cos,8:dtk q2 1:nexus,2:uk,3:pos,4:up,5:fos,6:hos,7:gd,8:hol; shots=--shots ;;
  wsl)  set -- x1 1:nexus,2:uk,3:pos,4:up,5:ak,6:fos x2 1:nexus,2:uk,3:pos,4:up,5:dtk,6:cos; shots= ;;
  *) echo "usage: $0 home|wsl"; exit 2 ;;
esac
while [ $# -ge 2 ]; do
  b=$1; plan=$2; shift 2
  [ -e "$L/$b/closure.json" ] && { echo "SKIP $b (closed)"; continue; }
  python3 run_m4.py --plan $plan --batch $b > "$L/$b-preflight.log" 2>&1 || { echo "PREFLIGHT FAILED $b $(date +%H:%M)"; exit 1; }
  python3 -u run_m4.py --plan $plan --batch $b --run > "$L/$b.log" 2>&1 || { echo "FAILED $b $(date +%H:%M)"; exit 1; }
  python3 ../../../tools/runlab/deathtable.py "$L/$b" --names "$HEROIC_PRIVATE/mysql-ro.cnf" --replay $shots > "$L/$b-deathtable.log" 2>&1
  echo "DONE $b $(date +%H:%M)"
done
echo "CHAIN FINISHED"
