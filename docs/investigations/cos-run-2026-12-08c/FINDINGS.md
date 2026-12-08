# CoS 英雄整本第三批 cos-1208c（2026-12-08 11:02–11:32）

- 二进制 ws-cos-1208c：在 ws-cos-1208b 基础上加了 `GossipNpc`，带 `until=` 的护送对话条目超出 80 码时，按记住的 GUID 找护送 NPC。
- 授权：用户 2026-12-08「开始跑」。用户选择把重置余量收紧到 2700/2400 s。

## 结果：8/8 击杀，共 1 名队员死亡（realm4）

| 场 | 时长 s | Salramm 死于 s | 开打 Salramm 时最远队员（码） | Salramm 用时 s | Arthas 死亡 | 火焰街 s |
|---|---|---|---|---|---|---|
| realm1 | 1695 | 896 | 15 | 39 | 0 | 355 |
| realm2 | 1709 | 890 | 17 | 41 | 0 | 350 |
| realm3 | 1605 | 819 | 32 | 38 | 0 | 355 |
| realm4 | 1747 | 986 | **190** | 116 | 0 | 310 |
| realm5 | 1665 | 838 | 27 | 41 | 0 | 355 |
| realm6 | 1546 | 774 | 27 | 45 | 0 | 335 |
| realm7 | 1566 | 783 | 26 | 43 | 0 | 340 |
| realm8 | 1626 | 799 | 32 | 43 | 0 | 385 |

三批对比：

| 指标 | 1207f | 1208b | 1208c |
|---|---|---|---|
| 击杀 | 8/8 | 4/8 | **8/8** |
| 市政厅前因 Arthas 被缠住而中止 | 0 | 4 | **0** |
| 开打 Salramm 时最远队员 | 29–127 码 | 13–31 码 | 15–32 码（realm4 190，见下） |
| Arthas 死亡 | 1 | 0 | **0** |
| 火焰街 | 320–455 s | 325–370 s | 310–385 s |

- **80 码外救援生效。** realm1、realm2 的 Salramm 死在约 890 s，晚于僵尸刷新的时间点。上一批在同样的时间点 Arthas 都被缠住了。这次领队的日志是 `defending Arthas from Risen Zombie dist=110.5 approach`：走过去把僵尸打掉，然后点开 1003。
- **护送行走时不等回蓝生效。** 日志里出现 `with Arthas on its escort, not waiting: … eating or drinking`。三批合计 16 场，Arthas 都没死。

## 没解决：realm4 的萨满在战斗状态里卡住，没跟队（1 人死亡）

- **卡住的经过：**
  - 595–599 s：元素萨满（guid 1175）走到 (2335.2, 1188.6) 放下图腾。之后到 878 s 一动没动。
  - 这段时间服务器报告她 `in_combat=false`，蓝是满的；但她的 bot AI 一直在跑战斗引擎：`combat formation move - FAILED`、`lightning bolt/lava burst/flame shock - USELESS`、`T:combat stuck`、`reset botAI - FAILED`。
  - 跟随属于非战斗动作，所以她没跟上去。
- **领队那边：**
  - 先在 44 码外等她（`waiting: Ugcgdienfive 44 yd away`）。
  - 等满 `wavewait=120` 后放弃等待，去打下一波。
  - 最后一波 Salramm 刷在她身边，她一个人被打死（878 s）。
- **机制（查清了）：**
  1. 上一波打完，她丢掉了失效的目标。就在同一时刻 `dps assist` 又给她挑了一个新目标：市政厅门口的一只静态 Risen Zombie。这只怪刚和盗贼交过手，随即脱离了战斗。
  2. `AttackAction` 把她切进战斗引擎，`reach spell` 让她走到离目标 30 码处（595–599 s）。
  3. 之后她每个法术都被 `CastSpellAction::CanStartAttack` → `DungeonRunStrategy::CanAssistTarget` 拦下（"开打闸门"：跑本时非坦克不先打没进战斗的怪），日志里都是 `USELESS`。
  4. 而这个目标活着、可攻击、在射程内，`invalid target` 不会触发，所以她既不会丢弃目标，也回不到非战斗引擎去跟随。

## 修法（ws-cos-1208d，sha `6c845377…0322`，未跑）

`InvalidTargetValue`：当 bot 自己不在战斗中、当前目标又被"开打闸门"拦着时，判这个目标无效。这样会触发 `drop target`，bot 回到非战斗引擎，继续跟随。

- 坦克不受影响：`CanAssistTarget` 对坦克总是放行。
- 闷棍和其他控场动作不受影响：它们有自己的目标值，不用 `current target`。
- 这是共享层改动，所有跑本的非坦克都会走到。合并前要在其他副本回归。

## 没验证的部分

- 三项改动目前只在 CoS 上测过。
  - "等波次时停下"会影响紫罗兰监狱（默认 20 s 等待），没有回归。
  - 另两项只对 `until=` 条目生效，目前只有 CoS 的路线用到。
- 改动都还没提交。
