#!/bin/sh
# usage: make-realm.sh <realmId> [<realmId> ...]   - per-realm conf dir + run dir for a second realm.
#
# Ports are 45000+n-1 (world) and 45020+n-1 (SOAP), not the AzerothCore default 8085+n-1: 80xx is crowded
# on this machine and 45000+ is both unassigned and below the ephemeral range (49152+), so an outbound
# client socket cannot take a realm port. Override with REALM_PORT_BASE / REALM_SOAP_BASE.
set -eu
SELF_DIR=$(cd "$(dirname "$0")" && pwd)
CORE=$SELF_DIR/../azerothcore-wotlk
BASE=$CORE/env/dist/etc
REALM_PORT_BASE=${REALM_PORT_BASE:-45000}
REALM_SOAP_BASE=${REALM_SOAP_BASE:-45020}
# host;port;user;pass of realm 1's characters DB, so a machine whose MySQL is not on 3306 (the Windows WSL box: 3316) works too
CHAR_DB=$(sed -n 's/^CharacterDatabaseInfo *= *"\(.*\);[^;]*"$/\1/p' "$BASE/worldserver.conf")
[ -n "$CHAR_DB" ] || { echo "no CharacterDatabaseInfo in $BASE/worldserver.conf"; exit 1; }

for n in "$@"; do
  CONF=$CORE/env/dist/etc/realm$n
  RUN=$CORE/var/realm$n
  port=$((REALM_PORT_BASE + n - 1))
  soap=$((REALM_SOAP_BASE + n - 1))
  echo "realm $n: conf=$CONF run=$RUN world=$port soap=$soap characters=acore_characters$n"
  mkdir -p "$CONF/modules" "$RUN"

  sed -e "s|^RealmID = .*|RealmID = $n|" \
      -e "s|^WorldServerPort = .*|WorldServerPort = $port|" \
      -e "s|^CharacterDatabaseInfo .*|CharacterDatabaseInfo = \"$CHAR_DB;acore_characters$n\"|" \
      -e "s|^SOAP.Port = .*|SOAP.Port = $soap|" \
      "$BASE/worldserver.conf" > "$CONF/worldserver.conf"

  # The modules/ dir below is NOT read for this realm. ConfigMgr::LoadModulesConfigs() builds its path
  # from ConfigMgr::GetConfigPath(), which returns the *compiled-in* _CONF_DIR (Config.cpp), so every
  # realm loads the same env/dist/etc/modules/*.conf. The symlinks are kept only so the dir looks like
  # the layout the loader describes; a setting that must differ per realm has to live in the -c conf
  # itself (WorldServerPort, RealmID, CharacterDatabaseInfo, and the log paths all do that).
  # Consequence: realms cannot have their own acore_playerbotsN - they all read acore_playerbots, and
  # AiPlayerbot.DungeonRouteDir in the shared conf must be an absolute path, because realms 2+ run in
  # their own working directory (2026-10-09: a relative path there meant no route was found and every
  # attempt stalled at 0 yd).
  for f in "$BASE"/modules/*; do
    ln -sfn "$f" "$CONF/modules/$(basename "$f")"
  done
done
echo "done. start one with: sh scripts/restart_realm.sh <realmId>"