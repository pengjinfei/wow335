#!/bin/bash
# usage: early.sh <batch> <realm> <t0_s> <t1_s>
cd ~/IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08
db=acore_characters$([ "$2" = 1 ] || echo $2)
a=$(cut -f2 $1/batch/realm$2/terminal.tsv)
M() { /opt/homebrew/opt/mysql@8.4/bin/mysql --defaults-file=/private/tmp/pos-ro-o5lmrdU8/mysql-ro.cnf -N -B $db -e "$1"; }
t0=$(( $3 * 1000 )); t1=$(( $4 * 1000 ))
echo "== enemies hitting party"
M "SELECT e.actor_entry, c.name, COUNT(DISTINCT e.source_guid), MIN(e.rel_ms) DIV 1000, MAX(e.rel_ms) DIV 1000, SUM(e.value) FROM raidtest_events e LEFT JOIN acore_world.creature_template c ON c.entry=e.actor_entry WHERE attempt_id=$a AND event_type='damage' AND target_guid IN (1116,1117,1118,1119,1120) AND rel_ms BETWEEN $t0 AND $t1 GROUP BY 1,2"
echo "== tank hp"
M "SELECT rel_ms DIV 1000, SUBSTRING_INDEX(detail,' ',1) FROM raidtest_events WHERE attempt_id=$a AND source_guid=1116 AND detail LIKE 'resource:%' AND rel_ms BETWEEN $t0 AND $t1 ORDER BY rel_ms" | awk 'NR%3==1' | tr '\n' ' '; echo
echo "== route"
M "SELECT rel_ms DIV 1000, LEFT(detail,110) FROM raidtest_events WHERE attempt_id=$a AND detail LIKE 'route_progress:%' AND rel_ms BETWEEN $t0 AND $t1 ORDER BY rel_ms" | awk 'NR%6==1'
echo "== deaths"
M "SELECT rel_ms DIV 1000, source_guid FROM raidtest_events WHERE attempt_id=$a AND event_type='death' AND rel_ms BETWEEN $t0 AND $t1 AND source_guid<2000"
