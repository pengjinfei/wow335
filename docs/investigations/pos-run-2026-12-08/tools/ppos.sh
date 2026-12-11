#!/bin/bash
# party positions each second: ppos.sh <batch> <realm> <t0_s> <t1_s>
cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
db=acore_characters$([ "$2" = 1 ] || echo $2)
a=$(cut -f2 $1/batch/realm$2/terminal.tsv)
/opt/homebrew/opt/mysql@8.4/bin/mysql --defaults-file=/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf -N -B $db -e "SELECT rel_ms DIV 1000 s, GROUP_CONCAT(CONCAT(source_guid-1115, '@', SUBSTRING(detail,5,13)) ORDER BY source_guid SEPARATOR '  ') FROM raidtest_events WHERE attempt_id=$a AND source_guid IN (1116,1117,1118,1119,1120) AND detail LIKE 'pos:%' AND rel_ms BETWEEN $(( $3 * 1000 )) AND $(( $4 * 1000 )) GROUP BY s ORDER BY s"
