#!/bin/zsh
# After b19: revert V4' in the route, pin the diff, run b20+b21 (chain13.sh).
D=~/IdeaProjects/github/wow335/docs/investigations/hol-run-2026-12-14
PB=~/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots
T=/private/tmp/hol-ro-2XFfA64O
until grep -qE "ALL CLOSED|Traceback" $D/b19.log 2>/dev/null; do sleep 30; done
sleep 30
while pgrep -f "run.py --plan" >/dev/null; do sleep 10; done
grep -q Traceback $D/b19.log && { echo "RELAY20 b19 traceback, not launching $(date +%H:%M)" >> $D/chain.log; exit 1; }
cd $PB && R=data/dungeon-routes/602-halls-of-lightning.route
/opt/homebrew/bin/python3 $T/v4r.py $R $T/v4r.route && cp $T/v4r.route $R || { echo "RELAY20 revert failed $(date +%H:%M)" >> $D/chain.log; exit 1; }
cd $D && /opt/homebrew/bin/python3 $T/prep_b20.py || { echo "RELAY20 prep failed $(date +%H:%M)" >> $D/chain.log; exit 1; }
echo "RELAY20 V4' reverted, launching chain13 (b20 b21) $(date +%H:%M)" >> $D/chain.log
exec zsh chain13.sh >> chain.log 2>&1
