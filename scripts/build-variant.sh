#!/bin/sh
# usage: build-variant.sh <name>        - build worldserver and keep it as var/bin/ws-<name>
#
# For A/B batches: two lanes run one binary and the rest run another, in the same hour on the same machine, so a
# change is compared against a control instead of against yesterday's runs (see HANDOVER: the flame sphere burn
# swings 17x between runs of the same build, so a before/after across batches proves nothing).
#
# The built binary is the one the realm scripts use by default; each variant is kept beside it under var/bin/ so a
# lane can be started with `BIN=$CORE/var/bin/ws-B sh scripts/restart_realm.sh <n>`.
# Findings go to var/bin/ws-<name>.txt (module commit, hash, options we must not forget).
set -eu
SELF_DIR=$(cd "$(dirname "$0")" && pwd)
CORE=$SELF_DIR/../azerothcore-wotlk
NAME=${1:?usage: build-variant.sh <name>   e.g. build-variant.sh A or build-variant.sh route-stuck}
MOD=$CORE/modules/mod-playerbots
LOG=$MOD/.agents/plans/fos-hol-regression/run-harness/build-$NAME.log
OBJ=$CORE/var/build/obj/src/server/apps/worldserver
OUT=$CORE/var/bin/ws-$NAME

# The Command Line Tools that ship with this macOS cannot be linked by the SDK that is installed by default:
# ld: tapi error: malformed file ... unknown architecture arm64e.x1-macos. SDKROOT fixes it.
mkdir -p "$CORE/var/bin"
SDKROOT=/Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk \
    cmake --build "$CORE/var/build/obj" --target worldserver -j4 > "$LOG" 2>&1
EXIT=$?
ERRORS=$(grep -c "error:" "$LOG" || true)
BUILT=$(grep -c "Built target worldserver" "$LOG" || true)
# A failed link leaves NO binary, so the build log and this check decide, not the exit code alone (`cmd; echo $?`
# hides a cmake failure - see the memory note on exit codes).
if [ "$EXIT" != 0 ] || [ "$ERRORS" != 0 ] || [ "$BUILT" = 0 ] || [ ! -x "$OBJ" ]; then
    echo "BUILD FAILED name=$NAME exit=$EXIT error_lines=$ERRORS built=$BUILT"
    grep -n "error:" "$LOG" | head -5
    exit 1
fi
cp -p "$OBJ" "$OUT"
{
    echo "variant:  $NAME"
    echo "built:    $(date '+%Y-%m-%d %H:%M:%S')"
    echo "module:   $(cd "$MOD" && git log --oneline -1)"
    echo "sha256:   $(shasum -a 256 "$OUT" | cut -d' ' -f1)"
    echo "log:      $LOG"
} > "$OUT.txt"
cat "$OUT.txt"
echo "start a lane on it with: BIN=$OUT sh scripts/restart_realm.sh <realmId>"