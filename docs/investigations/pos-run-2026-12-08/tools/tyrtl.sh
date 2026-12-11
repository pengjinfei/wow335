#!/bin/bash
# Tyrannus/Rimefang/tank state every ~10 s from Tyrannus' first combat row (read-only, archived events)
B=~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08/pos_tyrwait/batch
for r in "$@"; do
  echo "## realm$r"
  gzip -dc $B/realm$r/events.tsv.gz | awk -F'\t' '
    ($6==36658 || $6==36661) && $8 ~ /^unit:/ { split($8, a, " "); hp=a[3]; c=a[5]; who=($6==36658?"TYR":"RIM"); last[who]=substr(a[1],10) " " hp " " c " " a[7] " " a[8]; if ($6==36658 && $8 ~ /combat=true/ && !t0) t0=$1 }
    $3==1116 && $8 ~ /^pos:/ { tp=substr($8,5) }
    $3==1116 && $8 ~ /^resource:/ { split($8,b," "); thp=b[1] }
    t0 && $1-lt>=10000 { lt=$1; printf "%5ds TYR[%s] RIM[%s] tank@%s %s\n", ($1-t0)/1000, last["TYR"], last["RIM"], tp, thp }' | head -40
done
