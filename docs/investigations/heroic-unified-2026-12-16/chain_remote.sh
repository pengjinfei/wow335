#!/bin/bash
# Unified regression on a remote machine: chain_remote.sh <controller.py> <plans file: "<batch> <plan>" per line>
# Environment (HEROIC_BINARY_SHA, HEROIC_PRIVATE, WOW335_DATA) comes from the caller. Stops at the first failure.
cd "$(dirname "$0")"
logs=$WOW335_DATA/investigations/$(basename "$PWD")
while read -r batch plan; do
  [ -z "$batch" ] && continue
  [ -e "$logs/$batch/closure.json" ] && { echo "SKIP $batch (closed)"; continue; }
  [ -e "$logs/chain.stop" ] && { echo "STOPPED before $batch $(date +%H:%M)"; exit 0; }
  python3 "$1" --plan "$plan" --batch "$batch" > "$logs/$batch-preflight.log" 2>&1 || { echo "PREFLIGHT FAILED $batch $(date +%H:%M)"; exit 1; }
  python3 -u "$1" --plan "$plan" --batch "$batch" --run > "$logs/$batch.log" 2>&1 || { echo "FAILED $batch $(date +%H:%M)"; exit 1; }
  echo "DONE $batch $(date +%H:%M)"
done < "$2"
echo "CHAIN FINISHED"
