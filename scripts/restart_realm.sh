#!/bin/bash
# usage: restart_realm.sh <realmId>   - start or restart one realm's worldserver.
#
# Realm 1 keeps using restart_world.sh (FIFO /tmp/ac_world_fifo, CWD the core tree). Realms 2 and up
# each get their own conf dir, run dir (logs are relative names, so the CWD keeps them apart), console
# FIFO and log name; the binary and the data dir are shared.
#
# The process is identified by the port it listens on (45000+n-1, unique per realm), not by its command
# line: a pgrep pattern also matches wrappers and can pick the wrong realm, while the listening socket is
# the one thing only the live server owns. Killing that pid is enough to end the relay too - the server
# exits, the FIFO's reader goes away, the relay sees EOF - so the wrapper is never killed directly
# (killing the wrapper is what took realm 5 down on 2026-10-09).
set -u
N=${1:?usage: restart_realm.sh <realmId>}
SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
CORE=$SELF_DIR/../azerothcore-wotlk
REALM_PORT_BASE=${REALM_PORT_BASE:-45000}
PORT=$((REALM_PORT_BASE + N - 1))
CONF=$CORE/env/dist/etc/realm$N/worldserver.conf
RUN=$CORE/var/realm$N
FIFO=/tmp/ac_world_fifo$N
LOG=/tmp/wow335-worldserver-realm$N.log
# A/B batches: override BIN to run another variant on this realm (see scripts/build-variant.sh), e.g.
#   BIN=/.../azerothcore-wotlk/var/bin/ws-B sh scripts/restart_realm.sh 3
BIN=${BIN:-$CORE/var/build/obj/src/server/apps/worldserver}

listener() { lsof -nP -iTCP:"$PORT" -sTCP:LISTEN -t 2>/dev/null | head -1; }

[ -f "$CONF" ] || { echo "no conf at $CONF - run scripts/make-realm.sh $N first"; exit 1; }
[ -p "$FIFO" ] || { rm -f "$FIFO"; mkfifo "$FIFO"; }
fifo_exit() { python3 -c "import os; fd=os.open('$FIFO', os.O_WRONLY|os.O_NONBLOCK); os.write(fd,b'server exit\n'); os.close(fd)" 2>/dev/null; }

step() { echo "  [$(date '+%H:%M:%S')] realm ${N}: $1" >&2; }
step "listener: 找旧实例"
OLD=$(listener)
if [ -n "${OLD:-}" ]; then
  step "旧实例 ${OLD}：发 server exit（FIFO）"
  fifo_exit
  for i in $(seq 1 12); do kill -0 $OLD 2>/dev/null || break; sleep 5; done
  if kill -0 $OLD 2>/dev/null; then step "fifo 无效，SIGTERM"; echo "fifo exit ignored, SIGTERM $OLD"; kill -TERM $OLD; for i in $(seq 1 20); do kill -0 $OLD 2>/dev/null || break; sleep 5; done; fi
  if kill -0 $OLD 2>/dev/null; then
    # Graceful exit did not come: a server whose relay was killed has no reader for its stdout and can hang in its
    # shutdown for hours. Kill it - an instance that will not go is worse than an unclean stop.
    echo "SIGTERM ignored, SIGKILL $OLD"; kill -9 $OLD; sleep 5
  fi
  if kill -0 $OLD 2>/dev/null; then echo "STILL ALIVE $OLD after SIGKILL - aborting"; exit 1; fi
  step "旧实例已退出"
  echo "old $OLD exited"
fi
step "清该 realm 的 relay"
pkill -f "fifo_relay.py $FIFO" 2>/dev/null
sleep 1
# 重启必然打断在飞的 run —— 那一刻它就成了「finished_at IS NULL」的孤儿行，而
# probe-fullrun.sh / 批次轮询都靠这一列判「这个 realm 忙不忙」，**一行孤儿就能让整批永远等下去**
# （2026-10-12 被这个卡住三次，每次都要手工清）。在这里顺手闭合。
step "闭合孤儿 run 行"
/opt/homebrew/opt/mysql@8.4/bin/mysql -uacore -pacore "acore_characters$N" -e "
  INSERT INTO raidtest_attempts (run_id, seq, result, duration_ms, deaths, notes)
    SELECT r.id, 1, 'aborted', 0, 0, 'worldserver restart mid-run'
    FROM raidtest_runs r WHERE r.finished_at IS NULL
      AND NOT EXISTS (SELECT 1 FROM raidtest_attempts a WHERE a.run_id = r.id);
  UPDATE raidtest_runs SET finished_at = NOW() WHERE finished_at IS NULL;" 2>/dev/null || true
# 每日英雄/团本全局重置（原 Instance.ResetTimeHour=4 UTC = 北京 12:00，2026-12-08 起 20 = 北京 04:00）会把在飞的整队传出副本、记成 wipe（2026-12-08 起关掉）。
# 启动时核心直接把 instance_reset.resettime 当下次重置时间（InstanceSaveMgr::LoadResetTimes），只在停服时改才生效：
# 服务运行中改，内存里已排好的那次重置照样触发（库值不会被改回：核心只往后写）。raidtest 每场自己解绑，不靠每日重置拿新副本。
# 默认保留每日重置（正式部署忘了也不会被关）；只有本机放了标记文件 env/dist/etc/no-daily-instance-reset 才推后，
# 它不在任何仓库里，测试机 touch 一次、所有 realm 生效。恢复：删标记文件，停服时 DELETE FROM instance_reset（启动按配置重算）。
RESET_ENV=""
if [ -f "$CORE/env/dist/etc/no-daily-instance-reset" ]; then
  PUSHED=$(/opt/homebrew/opt/mysql@8.4/bin/mysql -uacore -pacore -N "acore_characters$N" -e "
    UPDATE instance_reset SET resettime = UNIX_TIMESTAMP() + 365*86400; SELECT ROW_COUNT();" 2>/dev/null)
  # 0 行 = 新库/清过表：核心启动时按「今天 + 周期 + 钟点」补行，周期乘这个倍率，补出来的也在一年后；
  # 已触发过的重置排下一次时同样乘倍率（环境变量覆盖配置，见 Config.cpp EnvVarForIniKey）。
  RESET_ENV=AC_RATE_INSTANCE_RESET_TIME=365
  echo "instance_reset pushed one year ahead: ${PUSHED:-FAILED} rows"
else
  echo "daily instance reset kept (no env/dist/etc/no-daily-instance-reset marker)"
fi
step "启动（BIN=${BIN}）"
( cd "$RUN" && nohup sh -c "python3 -u $SELF_DIR/fifo_relay.py $FIFO | ${RESET_ENV} $BIN -c $CONF" > "$LOG" 2>&1 & )
step "等端口出现（地图初始化 ~1 分钟，最多 150 秒）"
# The socket only appears once the maps are up (~1 min), so wait for it rather than reading a pid 3 s in.
PID=""
for i in $(seq 1 30); do PID=$(listener); [ -n "$PID" ] && break; sleep 5; done
echo "realm $N port=$PORT pid=${PID:-none(listening 未出现)} conf=$CONF log=$LOG fifo=$FIFO"