# vh_keeperback2 — confirmation of vh_keeperback

Same binary (ws-vh-keeperback d373f6de…), route and source as vh_keeperback (8/8, 1 death).

run.py: with env/dist/etc/no-daily-instance-reset it now pushes instance_reset a year ahead before each server starts and starts it with AC_RATE_INSTANCE_RESET_TIME=365, as scripts/restart_realm.sh does (e41244d); the reset budget no longer blocks then. Not a game input.
