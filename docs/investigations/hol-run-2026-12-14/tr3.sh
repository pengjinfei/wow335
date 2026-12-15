cd ~/IdeaProjects/github/wow335
for x in "5 1781" "7 1721" "8 1817"; do
  r=${x% *}; t=${x#* }
  /opt/homebrew/bin/python3 tools/runlab/wipe_trace.py docs/investigations/hol-run-2026-12-14/b14/realm$r --at $t --names /private/tmp/hol-ro-2XFfA64O/mysql-ro.cnf 2>&1 | grep -E "^==|damage in window|at death|tank did" | tail -6 | cut -c1-220
done
