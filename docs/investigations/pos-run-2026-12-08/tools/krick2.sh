cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
echo "== r7 Ick (153) units + casts"
gzcat pos_amb/batch/realm7/events.tsv.gz | awk -F"\t" '$1>1190000 && $1<=1204000 && (($2=="state" && $3==153 && $8 ~ /^unit:/) || ($2=="spell" && $3==153) || ($2=="aura" && $5==68987))' | cut -f1-5,8 | cut -c1-200
echo "== r6 mage last 3s damage"
gzcat pos_amb/batch/realm6/events.tsv.gz | awk -F"\t" '$1>1186000 && $1<=1190500 && $2=="damage" && $4==1120' | cut -f1-7
gzcat pos_amb/batch/realm6/events.tsv.gz | awk -F"\t" '$1>1183000 && $1<=1190500 && (($2=="state" && $3==153 && $8 ~ /^unit:/) || ($2=="spell" && ($3==153||$3==154)))' | cut -f1-5,8 | cut -c1-160
