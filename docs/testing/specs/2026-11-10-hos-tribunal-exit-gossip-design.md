# Tribunal 波次间离场移动优化方案

| 状态 | 需求来源 | 涉及仓库 | 作者 | 分支 |
|---|---|---|---|---|
| 待评审 | realm1/run2497 Tribunal 首次减员 | mod-playerbots | Codex | `codex/post-merge-stalls-1105` |

## 1. 需求背景

Tribunal 仍在进行时，坦克在波次间往离场点走，治疗同时躲凝视。两人拉开后，新波护卫在坦克嘲讽范围外击杀治疗。

目标是让队伍在波次间继续守战，维持正常躲凝视和护卫接战，并在事件结束后正常离场。

## 2. 现状

```mermaid
flowchart LR
  A["事件进行中"] --> B{"路线找到可打的波次怪"}
  B -->|有| C["按原流程接战"]
  B -->|无| D["选中离场对话项"]:::changed
  D --> E["先走向布莱恩，再检查能否对话"]:::changed
  classDef changed stroke:#d00,color:#d00
```

| # | 事实 / 约束 | 影响的决策 |
|---|---|---|
| F1 | 路线在暂时无波次目标时可选中尚未开放的离场对话项。 | D1 |
| F2 | 团灭场在路线推进和躲凝视期间拉开到 44.58 码，正义防御严格检查报超距。 | D1 |
| F3 | 同波次的 realm4 对照中，首击后坦克距牧师 23.47 码。 | D1 |
| F4 | 原生事件明确设置进行、完成和重置状态。 | D2 |

## 3. 方案概述

为这条离场对话配置一个可选的 Boss 状态门禁。Tribunal 处于 `IN_PROGRESS` 时，若本轮选中了该对话项，则让出行动机会。原生事件完成后，恢复原对话接近和交互流程。门禁只包住已选中的对话项，前面的波次接战继续正常选择。

| # | 决策点 | 备选方案 | 选择及原因 |
|---|---|---|---|
| D1 | 在哪里限制移动 | 改凝视逃生方向、改变波次守点、放宽嘲讽 | 限制离场对话的靠近动作，直接覆盖已看到的移动窗口。 |
| D2 | 何时解除限制 | 一律等到 `DONE` | 只在 `IN_PROGRESS` 期间生效，保留事件重置后的原路线恢复机会。 |
| D3 | 如何标记离场项 | 在共享动作里写死地图、NPC 和路线里程 | 由路线对单条对话声明状态门禁，避免把副本细节放进共享动作。 |

## 4. 改动范围

| 仓库 | 模块 | 改动概述 |
|---|---|---|
| mod-playerbots | 路线读取与推进 | 读取可选字段，并在对话项派发移动前检查原生 Boss 状态。 |
| mod-playerbots | 岩石大厅路线 | 仅给 Brann 离场对话标记 Tribunal 状态。 |
| 管理库 | HoS 调查和交接 | 记录覆盖、终态和复核证据。 |

## 6. 关键程序设计

| 规则 | 条件 | 行为 |
|---|---|---|
| R1 | `gossip` 行声明 `wait_boss_active=<id>` | 解析可选无符号 Boss 索引，接受 0，拒绝空值和非法数值。 |
| R2 | 路线选中该对话项，实例状态为 `IN_PROGRESS` | 在查找对话对象和派发移动前返回 false，本 tick 继续原队列。 |
| R3 | 状态为 `DONE`、`NOT_STARTED` 或其他非进行态 | 走原有接近和对话流程。 |
| R4 | 实例脚本缺失或索引超出该实例 Boss 数量 | 走原有流程，在既有路线 TRACE 节流下记录无效门禁。 |
| R5 | 波次项找到可打目标，或路线未配置门禁 | 继续原有派发。 |

门禁在动作执行阶段处理。路线选项仍是当前阻挡项，因此当前 tick 不会越过离场对话选择后续路线。

## 7. 接口设计

内部路线数据新增 `wait_boss_active=<uint32>`，仅用于 `gossip`。字段缺省沿用原行为。HoS 只在 `gossip 1670` 配置索引 2。

## 10. 安全设计

读取本实例的 Boss 状态和现有路线项。所有游戏交互沿用原有入口。

## 11. 兼容分析

未声明新字段的路线沿用现有流程。新二进制和新路线配套冻结，回滚时同时恢复两者。

## 12. 灰度与开关

首轮只在单 realm 测试。路线上的可选字段控制该项，其他路线采用原配置。

## 13. 异常处理

等待时让出行动机会，下一次由原队列重判。实例信息异常按 R4 回落。

## 14. 监控告警

使用现有路线 DEBUG 节流记录受阻项、Boss 索引和状态。以实际移动、护卫目标、嘲讽检查、减员和事件终态评估效果。

## 15. 发布注意事项

对照原路线和装备快照，按授权四线程增量构建后冻结二进制及路线指纹。若波次、复活或离场退化，则恢复上一冻结二进制与原路线。

## 16. 待确认问题

无设计依赖项。历史日志记录了推进动作成功和随后走位，目标项编号需由候选版运行日志直接确认。

## 17. 风险点

门禁只约束路线离场移动。若躲凝视本身仍使治疗超距，需要把实际落点和下一波转火作为独立证据。视线外 Kaddrak 曾持有战斗，需确认现有恢复和复活仍能推进。

## 18. 实施任务拆分

| # | 仓库 | 任务 | 依赖 | 验证方式 | 负责人 |
|---|---|---|---|---|---|
| T1 | mod-playerbots | 实现可选门禁并配置 HoS 离场项 | 评审 | 校验解析、状态分支、改动行和 C++ 规范 | Codex |
| T2 | 管理库 | 归档机制验证与整本回归 | T1 | 核对同一冻结输入和自然终态 | Codex |

## 19. 验收场景

使用现有布莱恩起跑检查点 `heroic-hos-run-from-brann-h5g` 及原入口 `heroic-hos-run-h5g`，两者都启用 `DungeonRun = 1`。保留 `heroic5gear-n5talents-v2`、cheat 0、既有超时和正常游戏规则。先以一次布莱恩检查点验证门禁，随后用同一冻结候选跑五场原入口。

| 编号 | 前置条件 | 操作 | 预期与核对 |
|---|---|---|---|
| V1 | 事件进行中，路线暂未选中波次目标 | 等待下一波 | DEBUG 记录离场项被挡住，旧躲凝视和下一波接战照常。 |
| V2 | 事件已完成 | 等自然离场 | 原对话实际触发，整本继续向 Sjonnir 推进。 |
| V3 | 进入事件重置状态或未配置字段 | 静态检查分支 | 旧对话路径仍可执行。 |
| V4 | 五场固定入口 | 等自然终态 | 独立报告整本通关、Tribunal 到达及击杀、首次减员和治疗超距。 |
| V5 | 样本未覆盖波次间离场选择 | 结束并归档 | 记为机制覆盖不足，保留该场终态。 |

## 附录 A：代码索引

| 现有能力 | 代码位置 | 处理 |
|---|---|---|
| 路线项和 gossip 解析 | `mod-playerbots/src/Mgr/Dungeon/DungeonRouteMgr.{h,cpp}` | 加可选字段及输入校验。 |
| 波次和对话选择 | `mod-playerbots/src/Ai/Base/Actions/DungeonRunActions.cpp:1593` | 保留选择顺序。 |
| 对话靠近与执行 | `mod-playerbots/src/Ai/Base/Actions/DungeonRunActions.cpp:467` | 在接近前应用 R2–R4。 |
| Tribunal 离场项 | `mod-playerbots/data/dungeon-routes/599-halls-of-stone.route:164` | 仅配置 `gossip 1670`。 |
| 原生事件状态 | `azerothcore-wotlk/src/server/scripts/Northrend/Ulduar/HallsOfStone/brann_bronzebeard.cpp:430` | 读取 `GetBossState(2)`。 |
| 凝视逃生 | `mod-playerbots/src/Ai/Dungeon/HoS/HoSActions.cpp:386` | 复用现有逃生。 |

## 附录 B：事实与证据

| # | 事实 | 证据 |
|---|---|---|
| F1 | Tribunal 波次路线未设 `hold`，空档可落到下一项 gossip。 | [共享推进代码](../../../azerothcore-wotlk/modules/mod-playerbots/src/Ai/Base/Actions/DungeonRunActions.cpp#L1593) · [HoS 路线](../../../azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/599-halls-of-stone.route#L161) |
| F2 | 路线推进成功早于新波刷出，护卫首击后约 2.9 秒牧师阵亡。 | [首减复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#realm1run2497-tribunal-首次减员复盘2026-11-10) |
| F3 | 两场 27983 同批护卫分别在首波后 164.492 秒和 164.497 秒刷出；realm4 对照距牧师 23.47 码，随后自然恢复并通关。 | [realm4 事件](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/recall-self-full-2026-11-10/n1-realm4-events.tsv.gz) · [realm4 终态](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/recall-self-full-2026-11-10/n1-realm4-terminal.tsv) |
| F4 | Brann 在初始化、完成、死亡时分别写入 `IN_PROGRESS`、`DONE`、`NOT_STARTED`。 | [事件脚本](../../../azerothcore-wotlk/src/server/scripts/Northrend/Ulduar/HallsOfStone/brann_bronzebeard.cpp#L419) |
| F5 | 按团灭场早期两处坦克实测站位静态回放，分别距牧师实际停点 7.94 和 14.03 码。 | [原始坐标](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/krystallus-spread-trigger-entry-2026-11-10/n1-realm1-events.tsv.gz) |
