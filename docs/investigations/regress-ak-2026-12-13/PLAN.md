# 跨副本回归：安卡赫特这条线的共享层改动（ws-ak-1213s，2026-12-13）

前提：AK 用 b13 + b14 两批算 16 场入口整本（以 b15 起连续 16 场零死亡为准）。b14 不干净则不开跑。

二进制 ws-ak-1213s = 核心 b852136f6（干净）+ playerbots 2165996f（fork main，含 UK、HoL）+ 未提交的 AK 改动（diff sha 6fb7af99…）+ raidtest 557d7a3（干净）。

共享层部分（AK 目录和路线以外）：
- 治疗绕开挡视线的障碍走进目标视线（ReachTargetActions，M）；
- 领队等人时停下自己的行走（DungeonRunActions，L；LastMovementValue.h）；
- 盗贼低血量先开暗影斗篷（GenericRogueStrategy，R）；佯攻改为对近战目标施放、潜行中不放（RogueActions.h，F）；
- 拉怪结束：照抄 UK 线 F5/F8/F9（PullTriggers/PullStrategy/PullActions），与 home-mbp uk-2026-12-13 逐字一致。

计划：AK 以外 15 个副本，chain.sh 四批（r1、r2 各 8 路，r3 8 路，r4 6 路），每本 2 场共 30 场。

基线：regress-gd-2026-12-12（26/28 击杀、11 死）。

指标：每本击杀/死亡/中止；每次死亡 wipe_trace 倒推，判断是否落在上面四项改动的作用范围（拉怪结束原因 `pull end bot=` 日志、治疗走位、领队等人）。

## 开跑（22:4x）
- 二进制 ws-ak-1213s（2165996f + AK diff），playerbots diff 含 1897 fight=（4d77a3a7…）。chain.sh r1–r3 各 8 路、r4 8 路（含 2 路 AK 验证 1897）。

## 23:2x fork main 前进到 e9344565（魔枢：拉怪点 120 s 等待只在领队离开 >40 码再回来或死亡时重计，附近打架算等待）
- AK diff 套到 e9344565 上 3-way 全部干净（临时 worktree 验证）。
- 本回归不中途换输入，继续用 2165996f 基底跑完 r1–r4。
- 用户定（23:2x）：不再合并 e9344565 重新回归，完成当前回归即可。

## 用户授权（12-14 00:1x）
- 回归完成且确认没有问题，就提交代码、合并主分支并推送（playerbots、管理库；core/raidtest 无改动）。
