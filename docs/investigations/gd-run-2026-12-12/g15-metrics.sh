#!/bin/sh
# g15 counts, one line per run. Usage: sh g15-metrics.sh g13 g14 g15
for b in "$@"; do for r in 1 2 3 4 5 6 7 8; do d=$b/realm$r; [ -f $d/events.tsv.gz ] || continue
  pool=$(python3 water.py $d | grep A_pool | sed -E 's/.*, n=([0-9]+)\).*/\1/' | awk '{s+=$1} END{print s+0}')
  e377=$(gzcat $d/events.tsv.gz | grep creature_engage | grep -c 'spawn_id=127019')
  p377=$(gzcat $d/Playerbots.txt.gz | grep -c 'pull item=[0-9]* along=377 target=Spitting Cobra')
  ledge=$(gzcat $d/Playerbots.txt.gz | grep -cE 'falls from z=13[67].* at \(16[67][0-9]')
  e878=$(gzcat $d/events.tsv.gz | grep creature_engage | grep -c 'spawn_id=127102')
  z0=$(gzcat $d/events.tsv.gz | grep fall_detect | grep -v 'spline_dest=0.00,0.00' | grep -c 'spline_dest=[0-9.-]*,[0-9.-]*,0.00')
  swim=$(gzcat $d/Playerbots.txt.gz | grep -c "yd under the leader")
  echo "$d pool_ms=$pool cobra377_engage=$e377 cobra377_pull=$p377 ledge813_drops=$ledge frenzy878_engage=$e878 z0_dest=$z0 swim_guard=$swim"
done; done
