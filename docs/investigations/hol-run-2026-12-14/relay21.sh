#!/bin/zsh
D=~/IdeaProjects/github/wow335/docs/investigations/hol-run-2026-12-14
PB=~/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots
T=/private/tmp/hol-ro-2XFfA64O
until grep -qE "ALL CLOSED|Traceback" $D/b20.log 2>/dev/null; do sleep 30; done
sleep 30
while pgrep -f "run.py --plan" >/dev/null; do sleep 10; done
grep -q Traceback $D/b20.log && { echo "RELAY21 b20 traceback, not launching $(date +%H:%M)" >> $D/chain.log; exit 1; }
cd $PB && R=data/dungeon-routes/602-halls-of-lightning.route
/opt/homebrew/bin/python3 $T/v7.py $R $T/v7.route && cp $T/v7.route $R || { echo "RELAY21 V7 failed $(date +%H:%M)" >> $D/chain.log; exit 1; }
cd $D && /opt/homebrew/bin/python3 $T/prep_b21.py || { echo "RELAY21 prep failed $(date +%H:%M)" >> $D/chain.log; exit 1; }
echo "RELAY21 V7 applied, launching chain14 (b21 b22) $(date +%H:%M)" >> $D/chain.log
exec zsh chain14.sh >> chain.log 2>&1
