cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
for x in "6 1120 1189" "7 1117 1203"; do
  set -- $x; echo "== r$1 vic=$2"
  gzcat pos_amb/batch/realm$1/events.tsv.gz | awk -F"\t" -v v=$2 -v t=$3 '$1>(t-12)*1000 && $1<=(t+1)*1000 && (($2=="damage" && $4==v) || ($2=="state" && $3==v && $8 ~ /^pos:|^resource/) || ($2=="spell" && ($5==70434||$5==68989||$5==68987||$5==70433||$5==69012||$5==69263||$5==68996)))' | cut -f1-8 | cut -c1-150 | tail -45
done
