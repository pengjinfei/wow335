# 英雄紫罗兰监狱整本 · 分支 `vh-wave-2026-12-07` 分析（2026-12-07）

设计参照：[09-mod-dungeon-clear-借鉴优化-设计](../../../09-mod-dungeon-clear-借鉴优化-设计.md)。本目录按阶段累积，先事实、后推断。

## 0. 为什么选 VH

- 当前未通本里，VH 有现成入口整本场景 `heroic-vh-run-h5g`、手写路线 `608-violet-hold.route`、`wotlk-vh`
  策略（守门怪优先）和 14 次整本的历史（1 次通关）。
- 第 9 节第 2、3 项回测（`dungeon-clear-items-2026-12-06`）要看"没在同步后二进制上回归的本"，VH 在这份名单里；
  同步后的呼救半径改动（上游 a415f8d4d）在 HoL 造成过退化，VH 的波次小怪是呼救密集型。
- 失败结构清楚：不是路线卡死，是"总量/命运"——单房间 18 波守门，失败集中在 Xevozz 与第 7–17 波守门波次。

## 1. 接力前已有的结论（10-07，旧代码）

`docs/testing/bosses/heroic-vh-run/README.md`：

| 失败 | 场次 | 当时归因 |
|---|---|---|
| Xevozz | 2289、2305、2310、2320、2321、2329（6 次，随机约 1/3 抽到） | 整本里以太球在第一发奥术弹幕前就合体（弹幕 18–21k，隔离 0–9k）；2321 坦克仇恨不稳 |
| 第 7–17 波守门波次 | 2303、2322–2328（8 次） | 第 12 波后每 20 秒 4 只小怪 + 看守者；等复活的平衡 |

已修（当时）：`gossip` 开场条目、`repeat=1` 波次条目、波次怪够不着回中再走、波次等待最多 20 秒（`d4400f65`）。
隔离 boss：6 个牢房 boss 除 Xevozz 4/5 外全 5/5；Cyanigosa 刚隔离时 5/5、后 6/6。

## 2. 当前代码与二进制（待核对）

| 库 | 分支 | HEAD | 与 10-07 的差异 |
|---|---|---|---|
| core | main | 5d31ffab0 | 含上游 437 提交合并、MovePoint 预计算路径；实例脚本 `instance_violet_hold.cpp` 未改 |
| mod-playerbots | main | f26850f2 | 上游同步（呼救半径、SpellHistory 等）、HoL 路线、oracle/共享层改动 |
| mod-raidtest | dev | 6545497 | 多于二进制（770185a 无进展判据等），二进制为数小时前本机构建 |
| 管理库 | `vh-wave-2026-12-07` | 本目录 | — |

二进制：`azerothcore-wotlk/env/dist/bin/worldserver`（2026-12-07 14:19）。运行配置：100 ms
（`Playerbots.CombatReactDelayWithoutMaster = 100`）、`DynamicReactDelay = 0`、`AutoAvoidAoeWithoutMaster = 1`。

## 3. 机制事实（只读源码核对，2026-12-07）

来源：`src/server/scripts/Northrend/VioletHold/{instance_violet_hold,boss_xevozz}.cpp`、playerbots `VH/*`、路线。

### 3.1 波次推进

- 波次由 `EVENT_SUMMON_PORTAL` 推进：`Update` 里 `++_waveCount`，第 6/12 波额外召 Azure Saboteur 放牢房 boss，
  第 18 波召 Cyanigosa。普通波次在上一波传送门死亡 3 秒后开下一波。
- **牢房 boss DONE 后 `_events.RescheduleEvent(EVENT_SUMMON_PORTAL, 35s)`**：35 秒后照常开下一波，
  **不等下一波传送门死亡**——即 boss 波次之后节奏不受"上波清完"约束。
- `InstanceCleanup`（门血归零或 boss FAIL/NOT_STARTED）把 6 个 boss 全部 despawn、`_waveCount` 回 0/6/12，
  **事件链从当前波次继续**（12 波后复位到 12，下一波仍是 13）。

### 3.2 守门波次（第 7–11、13–17 波）

- 守门怪（Portal Guardian/Keeper）引导，每 20 秒召 3 只（第 12 波后 4 只）Azure 入侵者，直到守门怪死。
- 入侵者走到门口对 Prison Door Seal 施 58040，每跳门血 -1。门的血量是"整场的命"，失败不是团员死就是门破。
- playerbots `wotlk-vh` 已有守门怪优先（`PortalKeeperTrigger` 要求 **bot 在战斗中**；DPS 在 80 码内找守门怪，
  `attack portal keeper` 优先于当前目标）。
- **缺口（待量）**：守门怪本身**不攻击**，`IsInCombat()` 只在有怪仇恨该 bot 时为真。波次刚召出、入侵者
  还在走向门口时，DPS 可能仍不满足条件，而入侵者一路敲门的伤害会先累积到门上。守门怪优先是否"从守门怪出现
  那一刻"就生效，需要日志确认。

### 3.3 Xevozz（英雄）

- 开战后 10 秒召球（英雄 2 个），球 `MoveFollow(boss, 0)` 跟着他；`EVENT_CHECK_DISTANCE` 每 2 秒检查
  球离他 <3 码 → 球施 Arcane Power 54160 给他随后 despawn，9 秒后再检。
- 奥术弹幕 volley 54202 在 16–20 秒首放、之后每 20 秒。
- 球**无法单独击杀**（玩家技能找不到目标脚本），只能：打死 boss 让他不再召，或让球在他 3 码外。
  历史已试三种"带他离球"写法，隔离战全负面（1/5、0/1、0/4，2290–2296、2312–2315），已撤。
- **待核**：球离 boss 的静止距离到底多少（`MoveFollow` 距离参数 0 码，但 follower 有自身尺寸与偏移），
  以及"输出绕着球打、坦克把 boss 拉到远离球一侧"是否有空间（房间尺寸、球刷新位置固定/随机）。

### 3.4 Cyanigosa（能赢整场的必经路）

- 英雄 Mana Destruction：玩家 3 秒内放 6 次以上技能 → 50% 法力并 5k 伤害。bot 是否能察觉？
- 整本历史的通关场没有到最后 boss 的记录说明是否赢；**要先确认青吉萨在整本下可杀**（隔离 6/6 是删掉
  换模型 + 主动开怪，和整本召唤形态不同）。

## 4. 下一步（按顺序）

1. **当前二进制上跑一轮 VH 入口整本基线**（≥5 场，顺序，不跨 12:00 UTC 04:00 重置）。看四类结果：
   通关、Xevozz、守门波次、Cyanigosa/其它。10-07 的 1/14 不能当基线。
2. 基线里找出**占比最大的失败段**，再决定先动哪一段。
3. 为最大失败段做**缩短迭代**：波次/守门段能否像检查点一样从第 N 波起（`FixtureInstanceData` 取
   `GetData(33)` 只读；需要框架新键入或从第 1 波跑全段的替代方案），让一轮从 15–18 分钟缩到 5 分钟。
4. 观察层：守门怪是否被优先、门血随时间、Xevozz 球与 boss 距离——能拿 mod-raidtest 现有事件/伤害
   就先用，不够再考虑 trace（需要编译）。

## 5. 时间窗口

每次入口整本要 15–45 分钟，必须在一次重置窗口（12:00 CST 之后、下一次 12:00 之前）内跑完；靠近重置开始的
时段预算最大。当前是 12-07 下午：重置约在 5 小时后，按规则**不在重置前开整本批次**，排队期间做只读分析与短场景。
