#!/bin/bash
export PATH=/opt/homebrew/opt/mysql@8.4/bin:$PATH
C=/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf
B=~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08/pos_base/batch
# windows: second-ambush lower fight, start .. wipe (realm6: lower fight only)
for r in "1 1812000 1840000" "2 1839000 1893000" "3 1958000 1986000" "4 1647000 1675000" "5 1744000 1788000" "6 1815000 1890000" "7 1619000 1647000" "8 1706000 1752000"; do
  set -- $r; db=acore_characters; [ $1 = 1 ] || db=acore_characters$1; a=$(cut -f2 $B/realm$1/terminal.tsv)
  mysql --defaults-file=$C -N -e "
    SELECT 'realm$1',
      (SELECT COUNT(*) FROM raidtest_events WHERE attempt_id=$a AND event_type='spell' AND spell_id IN (1766,57994,2139) AND rel_ms BETWEEN $2 AND $3) AS interrupts,
      (SELECT GROUP_CONCAT(CONCAT(source_guid-1115,':',s) ORDER BY source_guid) FROM (SELECT source_guid, SUM(value) s FROM raidtest_events WHERE attempt_id=$a AND event_type='damage' AND actor_entry=0 AND rel_ms BETWEEN $2 AND $3 AND target_guid IN (SELECT DISTINCT source_guid FROM raidtest_events WHERE attempt_id=$a AND actor_entry=36842 AND rel_ms BETWEEN $2 AND $3) GROUP BY source_guid) x) AS dmg_to_cw_by_slot1to5,
      (SELECT SUM(value) FROM raidtest_events WHERE attempt_id=$a AND event_type='damage' AND target_guid=1116 AND spell_id=70277 AND rel_ms BETWEEN $2 AND $3) AS frostbolt_on_tank" $db
done
