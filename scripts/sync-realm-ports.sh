#!/bin/sh
# usage: sync-realm-ports.sh [--check]
#
# acore_auth.realmlist is one table shared by every realm, and a realm's port lives in two places that must agree:
# the conf it was started with, and its realmlist row. Editing one and not the other sends new logins to a dead port
# (and realms 2+ never read their own playerbots conf, so the conf really is the only source).
# This reads each realm's conf and writes the matching realmlist row, so the conf is the single source of truth.
#
# --check only reports the differences and changes nothing: run that before a batch that must not be disturbed,
# because a realmlist row changed while its server still listens on the old port breaks that realm's logins.
set -eu
SELF_DIR=$(cd "$(dirname "$0")" && pwd)
CORE=$SELF_DIR/../azerothcore-wotlk
Q=/opt/homebrew/opt/mysql@8.4/bin/mysql

realm_conf() {
    if [ "$1" = 1 ]; then echo "$CORE/env/dist/etc/worldserver.conf"; else echo "$CORE/env/dist/etc/realm$1/worldserver.conf"; fi
}

CHECK=0
[ "${1:-}" = "--check" ] && CHECK=1

# realm 列表从实际存在的 conf 推出来，不写死 —— 2026-10-12 加 realm6+ 时这里还是 `1 2 3 4 5`，
# 新 realm 的 realmlist 行会静默漂在两个地方的其中一个上，正是这个脚本存在的理由。
REALMS=$( { echo 1; ls -d "$CORE"/env/dist/etc/realm* 2>/dev/null | sed 's#.*/realm##'; } | sort -n -u)
for n in $REALMS; do
    conf=$(realm_conf "$n")
    [ -f "$conf" ] || { echo "realm $n: no conf at $conf"; continue; }
    want=$(awk -F' = ' '/^WorldServerPort = /{print $2; exit}' "$conf")
    have=$("$Q" -uacore -pacore acore_auth -N -B -e "SELECT port FROM realmlist WHERE id=$n;" 2>/dev/null)
    if [ "$want" = "$have" ]; then
        echo "realm $n: port $want (conf = realmlist, ok)"
    elif [ "$CHECK" = 1 ]; then
        echo "realm $n: conf=$want realmlist=${have:-<无行>}  <- 不一致（未修改）"
    else
        "$Q" -uacore -pacore acore_auth -e "UPDATE realmlist SET port=$want WHERE id=$n;" 2>/dev/null
        echo "realm $n: realmlist ${have:-<无行>} -> $want (conf)  —— 该 realm 重启后才算真生效"
    fi
done
echo "--- realmlist 现状 ---"
"$Q" -uacore -pacore acore_auth --table -e "SELECT id,name,address,port FROM realmlist ORDER BY id;" 2>/dev/null