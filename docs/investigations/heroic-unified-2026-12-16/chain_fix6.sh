#!/bin/bash
# Fourth fix round, more runs of the same binary on the two remote machines by themselves: ./chain_fix6.sh home | wsl
# Needs HEROIC_BINARY_SHA and HEROIC_PRIVATE in the environment (and the WSL extras from ~/.heroic-env).
cd "$(dirname "$0")"
L=$(cd ../../.. && pwd)/../wow335-data/investigations/$(basename "$PWD"); mkdir -p "$L"
case $1 in
  home) set -- q6 1:uk,2:up,3:dtk,4:nexus,5:pos,6:ak,7:an,8:oc q7 1:gd,2:hol,3:hos,4:fos,5:vh,6:cos,7:toc,8:uk; shots=--shots ;;
  wsl)  set -- x6 1:uk,2:up,3:dtk,4:nexus,5:pos,6:ak x7 1:gd,2:hol,3:fos,4:cos,5:up,6:uk; shots= ;;
  *) echo "usage: $0 home|wsl"; exit 2 ;;
esac
while [ $# -ge 2 ]; do
  b=$1; plan=$2; shift 2
  [ -e "$L/$b/closure.json" ] && { echo "SKIP $b (closed)"; continue; }
  python3 run_m7.py --plan $plan --batch $b > "$L/$b-preflight.log" 2>&1 || { echo "PREFLIGHT FAILED $b $(date +%H:%M)"; exit 1; }
  python3 -u run_m7.py --plan $plan --batch $b --run > "$L/$b.log" 2>&1 || { echo "FAILED $b $(date +%H:%M)"; exit 1; }
  python3 ../../../tools/runlab/deathtable.py "$L/$b" --names "$HEROIC_PRIVATE/mysql-ro.cnf" --replay $shots > "$L/$b-deathtable.log" 2>&1
  echo "DONE $b $(date +%H:%M)"
done
echo "CHAIN FINISHED"
