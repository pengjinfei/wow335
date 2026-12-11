#!/bin/bash
export PATH=/opt/homebrew/opt/mysql@8.4/bin:$PATH
C=/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf
B=~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08/pos_base/batch
for r in "7 1619000 1636000" "1 1812000 1825000" "5 1744000 1772000" "6 1815000 1850000"; do
  set -- $r; db=acore_characters; [ $1 = 1 ] || db=acore_characters$1; a=$(cut -f2 $B/realm$1/terminal.tsv)
  echo "## realm$1 tank damage by spell (spell entry n sum max)"
  mysql --defaults-file=$C -N -e "SELECT spell_id, actor_entry, COUNT(*), SUM(value), MAX(value) FROM raidtest_events WHERE attempt_id=$a AND event_type='damage' AND target_guid=1116 AND rel_ms BETWEEN $2 AND $3 GROUP BY 1,2 ORDER BY 4 DESC" $db
done
