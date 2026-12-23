#!/bin/bash
# Round 62 on one machine: go62.sh <l|h|w>. Preflights, then runs {l,h,w}pass62.plans in the background (chain_<l|h|w>pass62.log).
set -e
cd "$(dirname "$0")/.."; W=$1; CORE=~/IdeaProjects/github/wow335/azerothcore-wotlk
case $W in
l) export HEROIC_PRIVATE=/private/tmp/heroic-ro-gBiLXaL7 HEROIC_INTERRUPTED="1:2798+2894,2:2784+2879,3:2794+2889,4:2885,5:2847,6:2816,7:2836" ;;
h) export HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) ;;
w) export HEROIC_BINARY_SHA=x; . ~/.heroic-env; export HEROIC_INTERRUPTED="1:200048+200099,2:200048+200098,3:200097,4:200097,5:200097,6:200097" ;;
*) exit 2 ;;
esac
export WOW335_DATA=~/IdeaProjects/github/wow335-data
export HEROIC_BINARY_SHA=$( (shasum -a 256 $CORE/var/bin/ws-m62-1223 2>/dev/null || sha256sum $CORE/var/bin/ws-m62-1223) | cut -d' ' -f1)
L=$WOW335_DATA/investigations/heroic-unified-2026-12-16
[ ! -e $L/chain.stop ] || { echo "chain.stop present"; exit 1; }
pgrep -f "chain_remote|run_m[0-9]" > /dev/null && { echo "BUSY"; exit 1; }
read -r batch plan < fix31/${W}pass62.plans
python3 run_m62.py --plan "$plan" --batch "$batch" 2>&1 | tail -4; [ "${PIPESTATUS[0]}" = 0 ] || exit 1
[ "$2" = check ] && exit 0
K=; [ "$(uname)" = Darwin ] && K="caffeinate -ims"
nohup $K ./chain_remote.sh run_m62.py fix31/${W}pass62.plans > $L/chain_${W}pass62.log 2>&1 < /dev/null &
echo "STARTED $batch $HEROIC_BINARY_SHA $(date +%H:%M)"
