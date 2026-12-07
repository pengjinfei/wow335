# VH 整本：怎么优化（设计稿）

依据：同目录 `FAILURE-ANALYSIS.md`（8 路基线 1 杀 / 4 灭 / 3 中止）与源码核对（2026-12-07）。
本文只写设计，不改代码。

## 0. 判断

VH 的问题不在路线寻路，也不在"开战时机"：**三条失败路径各自都能从现有数据里闭合**——

| 失败 | 直接机制（有证据） | 层 |
|---|---|---|
| 3 场无进展中止（lane 4/5/7） | 波次清空后，放出的牢房 boss 静止在远处且不主动进战；`bot->IsValidAttackTarget(boss)` 走 `Creature::CanStartAttack`，最后一步 `IsWithinDistInMap(GetAggroRange + CombatDist)` 在 43 码外为假 → **`attackable=false`**（lane 5 日志实测，6 个牢房 boss 全部如此）→ `NearestLivingMember` 永空 → `summoned` 条目"没怪" → 领队每 tick `pull action - USELESS`，直到 300 s 判死 | 底层：boss 不主动进攻 + 路线无"走近不可攻击的 boss"动作；**看门狗缺失** |
| 4 场团灭 | 非坦克被 Azure Invader/Spellbreaker/Slayer 一轮 3–5 只（每只 5–10k）打穿；死亡后队伍失去 1–2 个主力，后续波次越来越扛不住；没有任何撤退/脱战复活动作 | 策略（bot 决策）+ 框架（复活只发生在脱战时） |
| 1 场 Xevozz（lane 3） | 球跟 boss，弹幕 20 秒一次；队伍 330 秒还没打死 boss，弹幕叠伤害把除坦克外 3 人同时打死；坦克 348 s 死 | 输出量 + Xevozz 机制无人应对（球无法击杀，需"带离"或"更快击杀"） |

下面三轮，按"先让流程走完、再让战斗稳、最后处理 Xevozz"排序。

---

## 第一轮：让流程能到 Cyanigosa（只动底层，不碰 bot 决策）

### 1.1 牢房 boss 放出后主动进攻（核心脚本，VH 专用）

现状：`StartBossEncounter` 把 boss 移到 freespot 后**不设威胁**，`MoveInLineOfSight` 又被每个 boss 脚本重写成空，
于是它站着直到被人打。playerbots 的 `IsValidAttackTarget` → `Creature::CanStartAttack` → `IsWithinDistInMap(GetAggroRange
+ CombatDist)`（约 17–20 码）在 43 码外为假，所以 **`attackable=false`**（lane 5 日志实测）。

**改法 A（推荐，最小）**：`StartBossEncounter` 里 boss 到达 freespot 后（`MovementInform(POINT_MOTION_TYPE, 0)`），
给离它最近的存活队员加**少量威胁**（`AddThreat(leader, 1.0f)` + `SetInCombatWith(leader)`），让 boss 主动进战。
这等于"有一种怪会主动来"，不是作弊：玩家冲进房间时 boss 也是主动的，只是玩家先动手更快。
副作用：boss 的 AddThreat 会让它走向坦克，战斗开始位置与玩家打法相同（原地一身）。

**改法 B（不改 boss）**：路线条目补一条 boss 条目，直接寻路到 freespot 开怪。见 1.2。

推荐 A+B 都做：A 覆盖"boss 站太远 + 路线没条目"的情况，B 让路线表达"这里有个 boss 要打"。

### 1.2 路线条目：VH 需要"清完波次去打放出来的 boss"

现状 `608-violet-hold.route` 只有 4 个节点、1 个 gossip、2 个 `summoned`。牢房 boss 的 entry 虽然写进了
`summoned 91` 的 entry 列表，但 `NearestLivingMember` 用 `IsValidAttackTarget` 过滤，而 boss 在 43 码外不可攻击
（见 §0 表），所以"条目匹配不到 boss"是 1.1 的后果，不是路线写错。

- 补一条独立的 boss 条目：`boss 95 1908.42,845.85,38.72 ... entry=29266,29316,29315,29313,29312,29314`，
  每个 boss 条目带 `hold=1892.3,805.7,38.4`（沿用房间中央），让领队走到 freespot 拉，再回中央打。
- `routecheck.py` 新增检查：每个 `summoned` 条目的 `radius` 里如果**包含一个敌对的 boss entry 且其 freespot
  不被波次覆盖**，警告"可能永远匹配不到"。

### 1.3 守门怪优先的触发条件

`PortalKeeperTrigger` 要求 `bot->IsInCombat()`。VH 的守门怪出现时战斗已经开始（波次先召入侵者），
所以这条本身不是缺口；但需要一条**数据核对**：在 lane 1/6/8 的 `Playerbots.txt` 里，守门怪出现后多少秒
有 DPS 把目标切到它（`attack portal keeper`）。如果每次都晚于入侵者落地，就可以把它改成"守门怪存在
即触发"（去掉 `IsInCombat` 条件，代价是脱战时会去打守门怪——VH 里它只在战斗中活）。

## 第二轮：让战斗稳（策略 + 观察）

### 2.1 入侵者群 AoE 集火（playerbots 策略层）

现状：bot 对同一波 3–5 只入侵者是"单目标选怪"，逐个转火；玩家用 AoE 秒群。
- 数据：lane 1 的牧师 13.9k 血量，58 s 被 Invader 6.6k + Spellbreaker 5.2k + Invader 10.6k 打死；
  同一批 4–6 只怪里，只要 2 只同时打治疗，就超过它的血量。
- 目标：**同一波内同时存在的入侵者 ≥3 时，法/贼/萨优先 AoE，而不是单点**。这是通用清怪原则，
  不是 VH 专属（AK 的暮光厅同理）。做成共享层（`TrashCcPullStrategy` 或 `MarkRtiStrategy` 的 AoE 偏好），
  由一个 `mob_count >= 3` 的触发器驱动，不是"看到任何怪就 AoE"。

### 2.2 战斗中阵亡后的恢复

现状：死亡在战斗中不能复活；lane 1 牧师 64 s 死、172 s 才再有人死，说明中间 108 秒没有恢复。
- 玩家打法：死人→坦克拉脱→治疗复活。bot 没有"拉脱"动作，只在 `GroupReady` 脱战时才处理尸体。
- 设计：给 `DungeonRunAdvanceAction` 增加"队伍减员且 boss 不在攻击范围内时，领队退到 hold 点、脱战后触发复活"
  （现有 `StuckWithoutProgress`/`_fightingSince` 已有与战斗相关的状态，可复用）。**只做轮换，不改 bot 的战斗 AI。**
  风险：VH 的波次是连续开的（上一波特门死亡 3 秒后下一波），退走可能会丢波次；这会与 2.1 冲突，所以**先做 2.1，
  2.2 在 2.1 之后用数据重评**。

### 2.3 观察层

- 每场记录：每波开波/清波时刻、每波最大同时怪数、每名成员死亡时的治疗施法列表。
- `raidtest_events` 的 `actor_entry` 在部分行里不可靠（已有记录），伤害归属改用 `source_guid` + 生物 entry 对表。

## 第三轮：Xevozz

### 3.1 先量

- lane 3 已经证明：**打不死 = 死**。需要先量的是"同样的 roster 在 Xevozz 单战中要多少秒"，以及
  "球合体后弹幕的伤害总量随时间怎么涨"（球每 20 秒一次，合体一次给 boss Arcane Power 34%）。
- 用现有 `heroic-vh-xevozz-h5g` 场景 + 当前二进制跑 5 场，不看击杀率，看**击杀时间分布**和**每场第 2 次
  volley 前的 boss 血量**。若一般 60–90 秒内可杀，lane 3 的 330 秒就说明整本里输出被别的东西吃掉了（转火小怪、
  走位），需要查 lane 3 的输出构成。

### 3.2 只做数据能支持的改动

- 球"跟着 boss"——历史上带球离身的三种写法全负，**不再动**。
- 若量出总输出够但被分散：在 VH 策略里加"Xevozz 在战斗时，DPS 不转火召唤物/不追其他目标"，类似现有
  `IchoronMultiplier` 对 boss 的优先级，只是这次是"不让 DPS 离开 boss"。

---

## 风险与不变式

- 不改装备、不给 bot 作弊、不改难度；`StartBossEncounter` 的改法只让 boss 进战，不改血量/伤害。
- 每轮一次一个变量，每批 ≥5 场，不跨 12:00（UTC 04:00）重置；批量脚本沿用 `vh_wave/run.py`（已修 realm1 端口、
  重复批次检查、deserter 检查）。
- 先跑一轮**不改代码的复测**（例如 1.1 只加日志不触发），确认 `IsValidAttackTarget` 是唯一缺口，再动代码。

---

## 附录：本轮基线的可信度（2026-12-07 20:00 追加）

- 台账上的"1 kill"是 lane 2 的 `KillOnBossState=DONE` 假阳性（同场 `boss_hp_min=100%`、无 boss 被 engage）。
  在查清前，VH 当前基线按 **0 杀 / 4 灭 / 3 中止** 计。
- 这也说明观察层需要一条"kill 时必须有 boss 的死亡事件"的交叉检查，否则任何整本批次的"通关"都可能混入假阳性。
