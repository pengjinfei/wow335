#!/bin/bash
# T8: Tharon'ja skeleton phase. Reference = the Turn Flesh stun (49356) sample + 3 s (its duration; the gift aura is
# only sampled once a second, a taunt a few ms before that sample was missed). First skeleton Taunt (49613) and Bone
# Armor (49609) after stun start + 2 s; non-tank damage taken from him from the stun to the first taunt + 0.5 s.
cd "$(dirname "$0")"
for r in "$@"; do gzcat $r/events.tsv.gz | awk -F'\t' -v r=$r '
$2=="state" && $3==1071 && $5==49356 && $8 ~ /^aura:on/ && !s {split($8,a,"left="); split(a[2],b," "); s=$1 + b[1] - 3000}
$2=="spell" && $3==1071 && $5==49613 && s && $1>=s+2000 && !ft {ft=$1}
$2=="spell" && $3==1071 && $5==49609 && s && $1>=s+2000 && !ba {ba=$1}
$2=="damage" && $3==162 && $4>=1072 && $4<=1075 && s && $1>=s && (!ft || $1<=ft+500) {d+=$7; if($7>m)m=$7}
END{ if (s) printf "%s stun_end_to_taunt=%.1f bone_armor_first=%s dmg=%d max=%d\n", r, ft? (ft-s-3000)/1000 : -1, (ba && (!ft || ba<ft))?"yes":"no", d, m}'; done
