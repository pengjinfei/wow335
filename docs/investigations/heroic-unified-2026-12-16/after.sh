#!/bin/zsh
# After a batch closes: run rows, death table with replays and shots, the cross-dungeon counters, skip lines.
cd "${0:A:h}"
D=${WOW335_DATA:-$(cd ../../../azerothcore-wotlk && pwd -P)/../../wow335-data}/investigations/${0:A:h:t}
b=$1
python3 summary.py $D --runs --batches "$b"
python3 ../../../tools/runlab/deathtable.py $D/$b --names $(python3 -c "import json;print(json.load(open('before-state.json'))['private_directory'])")/mysql-ro.cnf --replay --shots 2>&1 | tail -1
grep "^| [0-9]" $D/$b/DEATHS.md | cut -c1-600
echo "--- tauntgap (gapA or died)"; python3 tauntgap.py $D/$b | grep -E "gapA|DIED" | cut -c1-190
echo "--- firstcontact taken>=8000"; python3 firstcontact.py $D/$b --max-since 15 | awk -F'\t' '{split($7,a,"="); if (a[2]+0>=8000) print}' | cut -c1-170
echo "--- dips under 20%"; python3 ../an-regress-2026-12-16/dips.py $D/$b | awk '{p=$5; sub(/%/,"",p); if (p+0<20) print}' | cut -c1-200
echo "--- skips"; for l in $D/$b/realm*; do gzcat $l/Playerbots.txt.gz | grep -E "^dungeon-run bot=.* skip item" | sed "s|^|${l:t} |" | cut -c1-170; done
