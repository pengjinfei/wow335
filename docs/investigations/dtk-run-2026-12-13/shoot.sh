#!/bin/bash
# T10 counts: heal walks stopped by an autorepeat shot; Dred room (along 925) tank lowest HP and "reach party member
# to heal" FAILED samples while the tank is under 50%.
for r in "$@"; do
  y=$(gzcat $r/Playerbots.txt.gz | grep -a "cast-vs-move" | grep -a "issuer=reach party member to heal" | grep -a -c -E "spell=(5019|75) .*result=yield")
  gzcat $r/events.tsv.gz | awk -F'\t' -v r=$r -v y=$y '
  $2=="state" && $3==1071 && $8 ~ /^route_progress/ {split($8,a,"along="); split(a[2],b," "); al=b[1]}
  $2=="state" && $3==1071 && $8 ~ /^resource:hp=/ {split(substr($8,13),h,"/"); split(h[2],mx," "); thp=h[1]/mx[1]; if (al>=890 && al<=930 && (thp<mt||!mt)) mt=thp}
  $2=="state" && $3==1072 && $8 ~ /^heal_actions:0:/ && $8 ~ /reach party member to heal - FAILED/ && thp<0.5 && al>=890 && al<=930 {n++}
  $2=="state" && $3==1072 && $8 ~ /^heal_actions:0:/ && $8 ~ /reach party member to heal - FAILED/ {rf++}
  END{printf "%s shoot_yields_heal_walk=%d dred_tank_min=%.0f%% dred_reach_failed_tank_lt50=%d reach_failed_samples=%d\n", r, y, 100*mt, n, rf}'
done
