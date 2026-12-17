set -eu
b=$1
I=docs/investigations/hol-risk-2026-12-15
V=../wow335-data/investigations/hol-risk-2026-12-15
B="$V/$b"
R=azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/602-halls-of-lightning.route
while kill -0 "$2" 2>/dev/null && ! grep -q '^ALL CLOSED' "$B/driver.log";do sleep 20;done
grep -q '^ALL CLOSED' "$B/driver.log" && test -s "$B/closure.json" || exit 1
python3 tools/runlab/deathtable.py "$B" --names "$HOME/.config/wow335/mysql-ro.cnf" --replay --shots
cp "$B/DEATHS.md" "$I/$b/"
for k in segments anomalies;do python3 "tools/runlab/$k.py" --route "$R" "$B" >"$I/$b-$k.txt";done
python3 tools/runlab/nearmiss.py "$B" >"$I/$b-nearmiss.txt"
python3 "$I/audit.py" "$V" "$b" >"$I/$b.csv"
for pair in timing reach steel floor approach mechanics:metrics open_steel:opens bomb patrol room paths:steps ramp_end:ramp contact24:contact first_contact:entry exposure;do
  python3 "$I/${pair%:*}.py" "$B" >"$I/$b-${pair#*:}.csv"
done
python3 - "$I" "$B" <<'PY' >"$I/$b-packs.csv"
import csv,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import packs
packs.items[60]=packs.items.pop(59)
packs.items.update({5:155,16:369,20:373,53:1160})
packs.groups.update({155:{126879,126887,126942},369:{126878,126939},373:{126886,126899},1160:{126937,126938}})
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow('batch realm along pull wait restart skip absent spread_ms'.split())
b=Path(sys.argv[2])
for path in sorted(b.glob('realm*')):
    for row in packs.scan(path): w.writerow([b.name,path.name,*row])
PY
echo "reports ready"
python3 tools/runlab/deathtable.py --check "$B/DEATHS.md"
python3 tools/runlab/deathtable.py --check "$I/$b/DEATHS.md"
