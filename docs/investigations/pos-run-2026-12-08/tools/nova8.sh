cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08/pos_nova/batch/realm8
gzcat events.tsv.gz | awk -F"\t" '$1>1270000 && $1<=1280000 && (($2=="state" && $3==153 && $8 ~ /^unit:/) || ($2=="state" && ($3==1119||$3==1116) && $8 ~ /^pos:/) || ($2=="damage" && $4==1119 && $7>0))' | cut -f1-7,8 | cut -c1-140
echo; gzcat events.tsv.gz | awk -F"\t" '$1>1272000 && $1<=1280000 && $3==1119 && $8 ~ /actions/' | cut -f1,8 | cut -c1-420
