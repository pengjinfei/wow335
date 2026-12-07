# vh_pullend（2026-12-08 00:55）

依据：vh_tankfirst2 realm1 牧师之死。坦克站在 Portal Keeper 30893 上，拉怪状态从 607 s 到 623 s 没结束，其他动作全被 PullMultiplier 压成 0。Keeper 和刷出的小怪打死了牧师，接着没有治疗，团灭。
机制：路线 Pull() 的拉回点取 PULL_BACK 码之后的节点（node 46，离 loc3 门 87 码）。ReturnToPullPositionTrigger 超过 50 码就拒绝执行，PullEndTrigger 却要回到拉回点才结束，两者互卡，只能等 15 s 上限。另外，PullAction 在目标进战斗后一律返回 false，所以目标去打别人时拉怪同样卡住。
统计：坦克在战斗中、没有目标、并且被拉怪乘子压住 ≥5 s 的片段，door/portal/portal2/ghost/standoff/ready/tankfirst/tankfirst2 每批 14–20 段（约每场 2 段，每段 6–15 s），按拉怪目标的秒数排前三的是 30893/30695/30660，即守门怪。这个问题早于本轮改动。
改动（共享层 PullTriggers.cpp，只这一处）：目标在战斗中且目标的攻击对象不是自己 → 结束拉怪；拉回点超出 PULL_BACK_MAX_DISTANCE → 结束拉怪。
指标：上述拉怪卡住片段数（基线 tankfirst2 20 段/8 场）；击杀数、死亡数、刷出秒杀数、坦克脱战干等片段数。
风险：共享层改动，合并前必须做跨副本回归。正常的远程拉怪中，目标会先打坦克，不受影响；如果 DPS 抢先开怪，拉怪会提前结束，坦克转入正常战斗。
二进制 ws-vh-pullend 504113dc…；路线不变（fff754f9…）。
