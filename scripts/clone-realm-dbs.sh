#!/bin/sh
# usage: clone-realm-dbs.sh <realmId> [<realmId> ...]   - build the per-realm databases + realmlist rows.
# Realm 1's history is NOT copied: raidtest_events is skipped and the run/attempt rows and instance
# state are cleared, so realms can be queried separately (or unioned) without double counting.
# Idempotent: re-running rebuilds the realm's DBs from realm 1.
set -eu
M=/opt/homebrew/opt/mysql@8.4/bin
# 8085+ was the AzerothCore default and sits in a crowded neighbourhood (8080/8079/8888 are taken on this
# machine); 45000+ is unassigned, free here, and below the ephemeral range (macOS starts handing out
# outbound ports at 49152), so a client socket can never land on a realm port.
REALM_PORT_BASE=${REALM_PORT_BASE:-45000}
my() { $M/mysql -uacore -pacore "$@"; }
dump() { $M/mysqldump -uacore -pacore --single-transaction --routines "$@"; }

for n in "$@"; do
  cd_="acore_characters$n"; pb_="acore_playerbots$n"; port=$((REALM_PORT_BASE + n - 1))
  echo "realm $n: $cd_ + $pb_ (port $port)"
  my -e "DROP DATABASE IF EXISTS $cd_; CREATE DATABASE $cd_ DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;"
  dump --ignore-table=acore_characters.raidtest_events acore_characters | my "$cd_"
  # --ignore-table drops the schema too, but the characters DB's `updates` bookkeeping comes along and says
  # the raidtest updates are applied, so the module never creates it and every attempt dies on
  # "Table 'acore_charactersN.raidtest_events' doesn't exist". Put the bare table back.
  dump --no-data acore_characters raidtest_events | my "$cd_"
  my -e "DROP DATABASE IF EXISTS $pb_; CREATE DATABASE $pb_ DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;"
  dump acore_playerbots | my "$pb_"
  my "$cd_" -e "
    DELETE FROM raidtest_runs;
    DELETE FROM raidtest_attempts;
    DELETE FROM instance;
    DELETE FROM character_instance;
    DELETE FROM account_instance_times;"
  my acore_auth -e "
    INSERT INTO realmlist (id, name, address, localAddress, localSubnetMask, port, icon, flag, timezone,
                           allowedSecurityLevel, population, gamebuild)
    VALUES ($n, 'wow335-$n', '192.168.50.192', '192.168.50.192', '255.255.255.0', $port, 0, 0, 1, 0, 0, 12340)
    ON DUPLICATE KEY UPDATE port = VALUES(port);"
  my "$cd_" -N -B -e "SELECT CONCAT('  raidtest_accounts=', (SELECT COUNT(*) FROM raidtest_accounts),
    ' runs=', (SELECT COUNT(*) FROM raidtest_runs), ' characters=', (SELECT COUNT(*) FROM characters));"
done

my acore_auth --table -e "SELECT id,name,port FROM realmlist ORDER BY id;"