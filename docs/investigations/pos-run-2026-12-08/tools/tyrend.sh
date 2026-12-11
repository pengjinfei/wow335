#!/bin/bash
B=~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08/pos_tyrwait/batch
for r in 1 4 6 7 8; do
  gzip -dc $B/realm$r/events.tsv.gz | awk -F'\t' -v r=$r '
    $6==36658 && $8 ~ /^unit:/ { if ($8 ~ /combat=true/ && !t0) t0=$1; if (match($8, /hp=[0-9]+/)) { hp=substr($8, RSTART+3, RLENGTH-3)+0; if (hp==0 && !td) td=$1; if (t0 && !td) last=hp } }
    $1 ~ /^[0-9]+$/ { end=$1 }
    END { printf "realm%s tyr_engaged=%ds tyr_dead=%s fight=%s min_hp_before_death=%d end=%ds\n", r, t0/1000, (td? int(td/1000) "s" : "no"), (td? int((td-t0)/1000) "s" : "-"), last, end/1000 }'
  gzip -dc $B/realm$r/events.tsv.gz | awk -F'\t' '$5==0 && $2=="death" && $3>=1116 && $3<=1120' | wc -l | xargs echo "  party deaths total:"
done
