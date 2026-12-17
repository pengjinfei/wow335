set -eu
b=$1
I=docs/investigations/hol-risk-2026-12-15
V=../wow335-data/investigations/hol-risk-2026-12-15
B="$V/$b"
while kill -0 "$2" 2>/dev/null && ! grep -q '^ALL CLOSED' "$B/driver.log"; do sleep 20;done
grep -q '^ALL CLOSED' "$B/driver.log" && test -s "$B/closure.json" || exit 1
python3 tools/runlab/deathtable.py "$B" --names "$HOME/.config/wow335/mysql-ro.cnf" --replay --shots
cp "$B/DEATHS.md" "$I/$b/"
# One batch per route. segments and anomalies scan realm*/events.tsv.gz below the argument.
root=$(mktemp -d)
tmp="$root/$b"
mkdir "$tmp"
trap 'rmdir "$tmp" "$root"' EXIT
n=0
for map in 578 619 658 604 601; do
 n=$((n+1))
 d="$I/$b/realm$n"
 test -s "$d/terminal.tsv"
 ln -s "$PWD/$B/realm$n" "$tmp/realm$n"
 for k in segments anomalies;do
   set --
   if [ "$k" = segments ]; then set -- --min-runs 1; fi
   python3 "tools/runlab/$k.py" --route azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/"$map"-*.route "$@" "$tmp" > "$d/$k.txt"
   grep -Eq '^runs: 1(,|$)' "$d/$k.txt"
 done
 unlink "$tmp/realm$n"
 python3 tools/runlab/nearmiss.py "$B/realm$n" >"$d/nearmiss.txt"
 grep -q '^runs: 1;' "$d/nearmiss.txt"
done
echo 'reports ready'
python3 tools/runlab/deathtable.py --check "$B/DEATHS.md"
python3 tools/runlab/deathtable.py --check "$I/$b/DEATHS.md"
