#!/bin/bash
# T3 count per run: was cluster 2 pulled by the leader (a "pull item=" trace on a 307-314 item, or the tank's first
# hit before any cluster-2 engage), the tank's distance to the cluster-2 hold (-357.5,-619.7) 5 s after cluster 2
# engaged, the priest's delay into combat and the tank's lowest HP in that fight.
# usage: t3count.sh <batch dir>...
for b in "$@"; do for r in $b/realm*; do
  pulled=$(gzcat $r/Playerbots.txt.gz 2>/dev/null | grep -a "dungeon-run bot=Txjokwanfive pull item=" | grep -a -c -E "along=3(0[7-9]|1[0-4]) ")
  gzcat $r/events.tsv.gz | awk -F'\t' -v r=$r -v pulled=$pulled '
  function d(a,b,c,e){return sqrt((a-c)^2+(b-e)^2)}
  $2=="state" && $8 ~ /^creature_engage/ && $8 ~ /spawn_id=(127607|127559|127569|127571)/ && !e {e=$1}
  $2=="state" && $8 ~ /^pos:/ && ($3==1071||$3==1072) {split(substr($8,5),p,","); x[$3]=p[1]; y[$3]=p[2]; if(e && $1>=e+5000 && !th && $3==1071) th=d(p[1],p[2],-357.5,-619.7)}
  $2=="state" && $3==1071 && e && $1>=e && $1<=e+25000 && $8 ~ /^resource:/ && match($8,/hp=[0-9]+\/[0-9]+/) {split(substr($8,RSTART+3,RLENGTH-3),a,"/"); p2=100*a[1]/a[2]; if(!mn||p2<mn) mn=p2}
  $2=="state" && $3==1072 && e && $1>=e && !pc && $8 ~ /in_combat=true/ {pc=$1}
  END{printf "%s pulled=%d tank_hold_5s=%.0f priest_combat_after=%.0fs tank_min=%d%% %s\n", r, pulled, th, (pc-e)/1000, mn, (th>25?"AWAY":"")}'
done; done
