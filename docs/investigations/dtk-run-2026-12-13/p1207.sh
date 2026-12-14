#!/bin/bash
# T5/T5b: pack 1207 - non-tank damage from it in its first 30 s, the tank's first spell on it after the engage.
cd "$(dirname "$0")"
for r in "$@"; do gzcat $r/events.tsv.gz | awk -F'\t' -v r=$r '
$2=="state" && $8 ~ /^creature_engage/ && $8 ~ /spawn_id=(127432|127433|127578|127579) / {g[$3]=1; if(!e)e=$1}
$2=="damage" && ($3 in g) && $4>=1072 && $4<=1075 && $1<=e+30000 {d+=$7; if($7>m)m=$7}
$2=="spell" && $3==1071 && e && !tk && ($4 in g) && $1>=e {tk=$1}
END{printf "%s nontank_dmg=%d max=%d tank_first_spell=%.1fs\n", r, d, m, tk? (tk-e)/1000 : -1}'; done
