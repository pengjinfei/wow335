#!/bin/zsh
# After b16 closes: apply route V6, pin its diff sha, preflight and launch b17+b18 (chain10.sh).
D=~/IdeaProjects/github/wow335/docs/investigations/hol-run-2026-12-14
PB=~/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots
T=/private/tmp/hol-ro-2XFfA64O
until grep -qE "ALL CLOSED|Traceback" $D/b16.log 2>/dev/null; do sleep 30; done
sleep 30
while pgrep -f "run.py --plan" >/dev/null; do sleep 10; done
grep -q Traceback $D/b16.log && { echo "RELAY17 b16 traceback, not launching $(date +%H:%M)" >> $D/chain.log; exit 1; }
cd $PB && R=data/dungeon-routes/602-halls-of-lightning.route
/opt/homebrew/bin/python3 $T/v6.py $R $T/v6.route && cp $T/v6.route $R && git diff --binary HEAD | shasum -a 256 > $T/v6.sha || { echo "RELAY17 V6 apply failed $(date +%H:%M)" >> $D/chain.log; exit 1; }
cd $D && /opt/homebrew/bin/python3 $T/prep_b17.py || { echo "RELAY17 prep failed $(date +%H:%M)" >> $D/chain.log; exit 1; }
echo "RELAY17 V6 applied, launching chain10 $(date +%H:%M)" >> $D/chain.log
exec zsh chain10.sh >> chain.log 2>&1
