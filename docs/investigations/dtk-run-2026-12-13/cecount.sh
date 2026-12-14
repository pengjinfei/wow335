#!/bin/bash
# T4 count per run: Corpse Explode hits on group members (59809 heroic / 49618 normal) and their damage.
cd "$(dirname "$0")"
for r in "$@"; do gzcat $r/events.tsv.gz | awk -F'\t' -v r=$r '
$2=="damage" && $3!="" && $4>=1071 && $4<=1075 && ($5==59809||$5==49618) {n++; d+=$7; if($7>m)m=$7}
END{printf "%s corpse_explode_hits=%d damage=%d max=%d\n", r, n, d, m}'; done
