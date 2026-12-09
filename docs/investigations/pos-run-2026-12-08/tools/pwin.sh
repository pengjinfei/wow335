#!/bin/zsh
# priest events in window around Tyrannus first hit: pwin.sh <batch> <realm> <from_s> <to_s>
b=$1; n=$2; db=acore_characters; [[ $n != 1 ]] && db=acore_characters$n
a=$(cut -f2 $b/realm$n/terminal.tsv)
M="/opt/homebrew/opt/mysql@8.4/bin/mysql --defaults-file=/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf -N -B $db"
t0=$(${=M} -e "SELECT MIN(rel_ms) FROM raidtest_events WHERE attempt_id=$a AND event_type='damage' AND actor_entry=36658")
${=M} -e "SELECT ROUND((rel_ms-$t0)/1000,1), event_type, source_guid, target_guid, spell_id, LEFT(detail,230) FROM raidtest_events WHERE attempt_id=$a AND rel_ms BETWEEN $t0+$3*1000 AND $t0+$4*1000 AND (source_guid=1117 OR target_guid=1117) AND detail NOT LIKE 'pos:%' AND detail NOT LIKE 'resource:%' ORDER BY rel_ms" 
