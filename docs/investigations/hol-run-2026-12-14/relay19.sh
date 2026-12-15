#!/bin/zsh
# After b18: keep the new 602 navmesh if all 8 lanes closed as kills, else restore the originals; then switch to
# ws-hol-t2 (S2) and run b19+b20 (chain12.sh).
D=~/IdeaProjects/github/wow335/docs/investigations/hol-run-2026-12-14
W=~/IdeaProjects/github/wow335/data/world/mmaps
T=/private/tmp/hol-ro-2XFfA64O
until grep -qE "ALL CLOSED|Traceback" $D/b18.log 2>/dev/null; do sleep 30; done
sleep 30
while pgrep -f "run.py --plan" >/dev/null; do sleep 10; done
kills=$(grep -cE "^CLOSED .*	kill	" $D/b18.log)
if grep -q Traceback $D/b18.log || [ "$kills" -ne 8 ]; then
  cp -p $T/mm/orig/602* $W/ && echo "RELAY19 b18 kills=$kills: navmesh 602 restored to the originals $(date +%H:%M)" >> $D/chain.log
  echo "\nb19 note: b18 had $kills/8 kills, the 602 navmesh was restored to the originals before b19." >> $D/PLAN.md
else
  echo "RELAY19 b18 kills=8: new navmesh kept $(date +%H:%M)" >> $D/chain.log
fi
cd $D && /opt/homebrew/bin/python3 $T/prep_b19.py || { echo "RELAY19 prep failed $(date +%H:%M)" >> $D/chain.log; exit 1; }
echo "RELAY19 launching chain12 (b19 b20, ws-hol-t2) $(date +%H:%M)" >> $D/chain.log
exec zsh chain12.sh >> chain.log 2>&1
