#!/bin/zsh
# After b17 closes: back up map 602's navmesh, install the walkableHeight=13 one (/private/tmp/hol-ro-2XFfA64O/mm/ov),
# note it in run.py/PLAN, preflight and run b18 alone (chain11.sh).
D=~/IdeaProjects/github/wow335/docs/investigations/hol-run-2026-12-14
W=~/IdeaProjects/github/wow335/data/world/mmaps
T=/private/tmp/hol-ro-2XFfA64O
until grep -qE "ALL CLOSED|Traceback" $D/b17.log 2>/dev/null; do sleep 30; done
sleep 30
while pgrep -f "run.py --plan" >/dev/null; do sleep 10; done
grep -q Traceback $D/b17.log && { echo "RELAY18 b17 traceback, not launching $(date +%H:%M)" >> $D/chain.log; exit 1; }
mkdir -p $T/mm/orig && cp -p $W/602* $T/mm/orig/ && ls $T/mm/orig | wc -l > $T/mm/orig.count || exit 1
cp $T/mm/ov/mmaps/602* $W/ || exit 1
(cd $W && shasum -a 256 602* | shasum -a 256) > $T/mm/ov.sha
cd $D && /opt/homebrew/bin/python3 $T/prep_b18.py || { echo "RELAY18 prep failed $(date +%H:%M)" >> $D/chain.log; exit 1; }
echo "RELAY18 602 navmesh replaced (walkableHeight 13), launching chain11 $(date +%H:%M)" >> $D/chain.log
exec zsh chain11.sh >> chain.log 2>&1
