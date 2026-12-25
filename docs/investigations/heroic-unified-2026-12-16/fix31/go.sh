#!/bin/bash
# One round on one machine: [KIND=full] [BIN=m64] go.sh <round> <l|h|w> [check]. Preflights, then runs {l,h,w}<KIND, default pass><round>.plans
# in the background (chain_*.log) with var/bin/ws-<BIN, default m<round>>-1223.
set -e
cd "$(dirname "$0")/.."; N=$1; W=$2; K1=${KIND:-pass}; BIN=${BIN:-m$1}; CORE=~/IdeaProjects/github/wow335/azerothcore-wotlk
case $W in
l) export HEROIC_PRIVATE=/private/tmp/heroic-ro-gBiLXaL7 HEROIC_INTERRUPTED="1:2798+2894,2:2784+2879,3:2794+2889,4:2885,5:2847,6:2816,7:2836" ;;
h) export HEROIC_PRIVATE=$(cat ~/.heroic-private-dir) ;;
w) # WSL empties /tmp whenever it idles out; put the read-only credentials back.
   if [ ! -f "$(cat ~/.heroic-private-dir)/mysql-ro.cnf" ]; then
     p=$(mktemp -d /tmp/heroic-ro-XXXXXXXX); install -m 600 ~/.config/wow335/mysql-ro-vh.cnf "$p/mysql-ro.cnf"; echo "$p" > ~/.heroic-private-dir
   fi
   export HEROIC_BINARY_SHA=x; . ~/.heroic-env; export HEROIC_INTERRUPTED="1:200048+200099,2:200048+200098,3:200097,4:200097,5:200097,6:200097" ;;
*) exit 2 ;;
esac
# macOS empties /tmp of plain files three days old at midnight: lfull983 lost the credentials in the middle of a batch.
[ -f "$HEROIC_PRIVATE/mysql-ro.cnf" ] || install -m 600 ~/.config/wow335/mysql-ro.cnf "$HEROIC_PRIVATE/mysql-ro.cnf"
touch "$HEROIC_PRIVATE/mysql-ro.cnf"
export WOW335_DATA=~/IdeaProjects/github/wow335-data
export HEROIC_BINARY_SHA=$( (shasum -a 256 $CORE/var/bin/ws-$BIN-1223 2>/dev/null || sha256sum $CORE/var/bin/ws-$BIN-1223) | cut -d' ' -f1)
L=$WOW335_DATA/investigations/heroic-unified-2026-12-16
[ ! -e $L/chain.stop ] || { echo "chain.stop present"; exit 1; }
# The chain or runner itself: a shell that only waits for one has the same names in its command line.
chain() { pgrep -f "^[^ ]*bash \./chain_remote\.sh|^[^ ]*[Pp]ython[0-9.]* (-u )?run_m[0-9]" > /dev/null; }
chain && { echo "BUSY"; exit 1; }
read -r batch plan < fix31/$W$K1$N.plans
python3 run_m$N.py --plan "$plan" --batch "$batch" 2>&1 | tail -4; [ "${PIPESTATUS[0]}" = 0 ] || exit 1
[ "$3" = check ] && exit 0
K=setsid; [ "$(uname)" = Darwin ] && K="caffeinate -ims"
nohup $K ./chain_remote.sh run_m$N.py fix31/$W$K1$N.plans > $L/chain_$W$K1$N.log 2>&1 < /dev/null &
# On WSL the chain died with the ssh session before it began (round 80): stay until it runs.
sleep 8; chain || { echo "CHAIN DIED"; exit 1; }
echo "STARTED $batch $HEROIC_BINARY_SHA $(date +%H:%M)"
