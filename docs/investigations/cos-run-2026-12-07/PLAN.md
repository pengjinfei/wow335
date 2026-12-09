# CoS 英雄整本第一批（cos-1207f，2026-12-08 已跑完：8/8，见 FINDINGS.md）

> 状态：已跑完，8/8 击杀、0 死亡，结果见 FINDINGS.md。
> 本批相对 run 2550 的改动有四项，都是冒烟中各自查清机制后加的，作用在不同的段，按段指标判断：护送防御（火焰街、市政厅前）、删掉 Salramm 的躲尸体动作（第 10 波）、`wavewait=120`（波次开打前）、市政厅对话点改到 wp20（路线）。

## 依据

冒烟 run 2550（ws-cos-1207b）整本击杀：2119 s，0 死亡。但火焰街一段用了 14.3 分钟（1180–2040 s）：

- Arthas（63k 血）独自打火焰街的静态怪。1180–1470 s 队伍对怪的伤害为 **0**：领队站在他身边等对话标记，`route_progress` 一直是 `combat=false`，只有治疗在给他加血。
- 他死了两次，GUID 依次为 120 → 606 → 676（不开刷新兼容模式时，复活会生成新 GUID）：
  - 第一次在 1339–1372 s 之间，位置 (2561, 1210)。
  - 第二次在 1650–1783 s 之间，位置 (2500, 1355)。
- 每次死后，脚本都把他传回 wp45 (2540.5, 1129.1)（`JustDied` → `DATA_ARTHAS_REPOSITION=2` → `Reset` → `ReorderInstance(9)`）。他会重新亮出对话，于是 1005 点了 3 次，整条街走了三遍。
- 原因：打 Arthas 的怪不在任何队员的 attackers 里，所以没有 bot 去打它们。真人打法是跟着 Arthas 帮他清怪。
- 观察工具的盲区：`anomalies.py` 没有标出这一段。

## 改动（相对 run 2550 共四项，按段判断）

1. **护送防御**（`DungeonRunActions.cpp` 的 gossip 分支，只对带 `until=` 的条目生效）：护送 NPC 在战斗中时，领队去打离自己最近的敌人。敌人包括正在打它的单位（`getAttackers()`）和与它有战斗关系的单位（`GetPvECombatRefs()`）；打不到就先走过去。来源：2550 火焰街、2553 市政厅前。
2. **删掉 Salramm 的 `explode ghoul spread`**（CoS 策略）：Explode Ghoul 是瞬发，炸的是活着的食尸鬼，躲尸体没有任何作用，只会带着 boss 漂移。来源：2551。
3. **`wavewait=<s>`**（新路线字段）：CoS 波次条目等队伍 120 s（默认 20 s）。来源：2551。
4. **路线**：市政厅对话点改到 wp20 (2365.6, 1194.8)。来源：2552。

- 二进制：ws-cos-1207f，sha256 `43fae53e…9f39`。
- playerbots 工作区 diff sha 由 `run.py` 固定为 `e71c4f6a…5a3a`。

## 指标

| 指标 | run 2550 基线 | 怎么量 |
|---|---|---|
| 整本击杀 | 1/1 | `raidtest_attempts.result` |
| Arthas 死亡次数 | 2 | 火焰街段 `unit:` 采样里 entry 26499 的 `source_guid` 种类数减 1 |
| Arthas 战斗中队伍零输出的秒数 | ≈290 s（1180–1470） | Arthas `combat=true` 且 15 s 窗内队员伤害为 0 |
| 火焰街用时 | 860 s | `route_progress` along 816 → 1289 |
| 单场时长 | 2119 s（2554：1701 s） | 用来定下一批的重置余量 |
| 开打 Salramm 时最远队员 | 34 码（2551：152 码） | 波次 Salramm 首次 `creature_engage` 时，各队员 `pos:` 与坦克的距离 |
| Salramm 用时 | 51 s（2551：217 s 未打死） | 首次 engage 到 `unit:` 中 alive=false |

## 风险

- 领队去打 Arthas 的敌人时可能连带拉到附近的怪：看火焰街和市政厅段的死亡数。
- 视线不通时领队会走向敌人；走不过去（`MoveTo` 失败）就退回原来的跟随逻辑，由无进展判据兜底。
- 重置余量：每场先按 Timeout 4200 + 25 分钟算（预检 6000 s、派发 5700 s）；不跨 12:00。

## 跑法

```bash
D=$(mktemp -d /private/tmp/cos-1207-XXXXXXXX)   # 写 mysql-ro.cnf（codex_ro），再写 before-state.json 的 private_directory
python3 run.py              # 预检
( nohup caffeinate -ims python3 -u run.py --run > run.log 2>&1 & )
```
