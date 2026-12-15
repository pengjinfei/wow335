cd ~/IdeaProjects/github/wow335/docs/investigations/hol-run-2026-12-14
for x in "5 1755 1782 1075" "8 1790 1818 1072"; do
  set -- $x
  echo "== realm$1"
  /opt/homebrew/bin/python3 /private/tmp/hol-ro-2XFfA64O/vg.py b14/realm$1 $2 $3 | grep -v "damage.*59178" | grep -E "route_progress|creature_engage|death|spell| $4 0 0 0 0 pos|1071 0 0 0 0 pos" | cut -c1-200 | head -40
done
