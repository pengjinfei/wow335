#!/bin/bash
# usage: restart_world.sh <logname>   -- graceful exit (fifo, then SIGTERM), verify gone, start one instance
#
# 2026-09-18：读端从 `tail -n 0 -f` 换成 scripts/fifo_relay.py。`tail` 往管道写是块缓冲
# （16KB），`raidtest run ...` 这类短命令永远填不满一块，会一直卡在 tail 的缓冲区里，
# worldserver 一条都收不到 —— 表现为「发完命令日志和数据库都没动静」，很容易误判成
# 「启动期吞命令」。也不能用 perl 逐行打印：写端关闭时它会读到 EOF 退出，relay 一退出
# worldserver 的 stdin 就断了。详见 fifo_relay.py 头部注释。
#
# 2026-10-09（五路并行）：这台机器上同时跑着 realm 1–5，每个 worldserver 的进程名都一样。原来用
# `pgrep -x worldserver` 认「旧的自己」、`pkill -f fifo_relay.py` 清 relay、以及「还有 worldserver
# 在跑就退出」的守卫，都会**认错或误杀别的 realm**（在有 2–5 路时，realm 1 直接重启不了）。
# 现在一律按**监听端口**认（端口只可能在 realm 1 的 conf 里），relay 也带上 FIFO 路径参数以便区分。
set -u
SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SELF_DIR/../azerothcore-wotlk"
LOG=/tmp/wow335-worldserver-$1.log
FIFO=/tmp/ac_world_fifo
PORT=$(awk -F' = ' '/^WorldServerPort = /{print $2; exit}' env/dist/etc/worldserver.conf)
listener() { lsof -nP -iTCP:"$PORT" -sTCP:LISTEN -t 2>/dev/null | head -1; }
OLD=$(listener)
if [ -n "$OLD" ]; then
  python3 -c "import os; fd=os.open('$FIFO', os.O_WRONLY|os.O_NONBLOCK); os.write(fd,b'server exit\n'); os.close(fd)" 2>/dev/null
  for i in $(seq 1 12); do kill -0 $OLD 2>/dev/null || break; sleep 5; done
  if kill -0 $OLD 2>/dev/null; then echo "fifo exit ignored, SIGTERM $OLD"; kill -TERM $OLD; for i in $(seq 1 20); do kill -0 $OLD 2>/dev/null || break; sleep 5; done; fi
  if kill -0 $OLD 2>/dev/null; then
    echo "SIGTERM ignored, SIGKILL $OLD"; kill -9 $OLD; sleep 5
  fi
  if kill -0 $OLD 2>/dev/null; then echo "STILL ALIVE $OLD after SIGKILL - aborting"; exit 1; fi
  echo "old $OLD exited"
fi
pkill -f "tail -n 0 -f $FIFO$"; pkill -f "fifo_relay.py $FIFO$"; sleep 1   # $ anchors: realm 1's fifo has no digit, so an unanchored pattern would match fifo2..5 too (2026-10-09)
# /tmp 在机器重启后被清空（2026-09-27）：没有 FIFO 时 fifo_relay.py 打开失败直接退出，worldserver 就收不到命令。
[ -p "$FIFO" ] || { rm -f "$FIFO"; mkfifo "$FIFO"; }
if [ -n "$(listener)" ]; then echo "port $PORT already held - aborting"; exit 1; fi
[ -n "${S_ARCHIVE:-}" ] && cp Playerbots.log "$S_ARCHIVE" 2>/dev/null
# 重启必然打断在飞的 run —— 那一刻它就成了「finished_at IS NULL」的孤儿行，而 probe-fullrun.sh /
# 批次轮询都靠这一列判「这个 realm 忙不忙」，**一行孤儿就能让整批永远等下去**（2026-10-12 卡了三次）。
/opt/homebrew/opt/mysql@8.4/bin/mysql -uacore -pacore acore_characters -e "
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
if [ -f "$PWD/env/dist/etc/no-daily-instance-reset" ]; then
  PUSHED=$(/opt/homebrew/opt/mysql@8.4/bin/mysql -uacore -pacore -N acore_characters -e "
    UPDATE instance_reset SET resettime = UNIX_TIMESTAMP() + 365*86400; SELECT ROW_COUNT();" 2>/dev/null)
  # 0 行 = 新库/清过表：核心启动时按「今天 + 周期 + 钟点」补行，周期乘这个倍率，补出来的也在一年后；
  # 已触发过的重置排下一次时同样乘倍率（环境变量覆盖配置，见 Config.cpp EnvVarForIniKey）。
  RESET_ENV=AC_RATE_INSTANCE_RESET_TIME=365
  echo "instance_reset pushed one year ahead: ${PUSHED:-FAILED} rows"
else
  echo "daily instance reset kept (no env/dist/etc/no-daily-instance-reset marker)"
fi
# A/B batches: override BIN to run another variant on realm 1 (see scripts/build-variant.sh).
BIN=${BIN:-$PWD/var/build/obj/src/server/apps/worldserver}
( nohup sh -c "python3 -u $SELF_DIR/fifo_relay.py $FIFO | ${RESET_ENV} $BIN" > "$LOG" 2>&1 & )
# 端口出现才算起来（地图初始化约 1 分钟）；紧接着发 `raidtest run` 才不会落空。
PID=""
for i in $(seq 1 30); do PID=$(listener); [ -n "$PID" ] && break; sleep 5; done
echo "realm 1 port=$PORT pid=${PID:-none(listening 未出现)} log=$LOG"