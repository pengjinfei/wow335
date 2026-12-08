# 09 · 借鉴 mod-dungeon-clear 的优化设计

更新：2026-12-06。状态：**阶段 0 已完成**，结果见 [dungeon-clear-stage0-2026-12-05/FINDINGS](investigations/dungeon-clear-stage0-2026-12-05/FINDINGS.md)。要点：
- 无进展时钟：击杀/团灭 205 场 0 误报，卡住 22/24 报出。
- 拉怪估算：三个已知连带点全中；HoL 一半的连带来自战斗漂移，静态估算看不到。
- **P1 在 Tribunal 不是杠杆**：固定坦克接手快慢后，输出先手与否对"怪打非坦克"几乎没影响，与 11-16 的 `hos-dps-wait-check` 一致。建议不做阶段 1，改查坦克接手慢的波次。
- P5 已由 `run.py` 的 `reset_budget()` 覆盖。
- **阶段 3 已实现**（raidtest dev `770185a`）：魔枢 5 场零误报，抓到 1 次真卡住，见 `nexus-noprogress-1205/FINDINGS.md`。
- 由阶段 0 的 Tribunal 分析引出：全 bot 队伍战斗 tick 改为 100 ms（`Playerbots.CombatReactDelayWithoutMaster = 100`，2026-12-06），HoL/AK 16/16。
- **还没落实的部分见第 9 节**（2026-12-06 整理）。

本文是新会话开始"借鉴开源项目做优化"时的入口文档。它列出 mod-dungeon-clear 里能借鉴的机制，每一项都对应到我们的卡点，并说明移植到哪一层、是否守规则、怎么验证。

## 1. 背景

- **对方是什么**：[jrad7/mod-dungeon-clear](https://github.com/jrad7/mod-dungeon-clear) 是一个 AzerothCore 模块，在 mod-playerbots 之上让 bot 坦克带队自动清本。
  - 我们的 fork：`git@github.com:pengjinfei/mod-dungeon-clear.git`。
  - 本机 clone：`/Users/nowcoder/IdeaProjects/github/mod-dungeon-clear`，HEAD `92b250f`（2026-12-01），与上游 master 一致。没有放进 `modules/`，也没有编译过。
- **它管什么、不管什么**：
  - 它管路线、拉怪和脚本事件。
  - boss 战内的机制完全交给 playerbots 自带策略。
  - 仓库里没有任何通关率数据。
- **对我们的价值**：它在"拉怪前后"和"跑本控制"上有一批**纯函数、带单元测试**的判定。这正好是我们整本通关反复踩坑的地方：
  - 连带开怪
  - 输出抢仇恨
  - 卡住了却没人报
  - 跨中午重置
- **它帮不上的地方**：Xevozz、Krystallus、塔达拉姆火焰球、PoS 第二波、魔枢 Magus、FoS 这几处，它都没有对应处理。

本文所有 `对方源码` 路径相对于 clone 根目录。为了写短，用两个缩写：
- `U/` = `src/Ai/Dungeon/DungeonClear/Util/`
- `A/` = `src/Ai/Dungeon/DungeonClear/Action/`

行号以 `92b250f` 为准。

## 2. 硬约束

1. **只按正常规则**。项目目标是验证 playerbots 能在正常规则下通关。下面这些做法对方有，但**一律不借**（见第 5 节）：
   - 传送队员、强制仇恨、免疫眩晕
   - 结束战斗（CombatStop）、不让 bot 释放灵魂
   - 由触发型施法代替真实施法
2. **不与 raidtest 同进程启用对方模块**。以下三点会和 raidtest 冲突：
   - 它默认 `PreventBotRelease=1`。
   - 它每 3 秒给副本内的 bot 加策略。
   - 它会覆盖 "loot roll" 和 "auto release"。

   确实要实测对方模块时，只能另编一个不带 raidtest 的 worldserver。原因有两个：模块是编进二进制的；模块配置也不能按 realm 区分（见记忆 `parallel-realms-port-and-identity`）。
3. **许可证：只借思路，不复制代码**。
   - 对方是 AGPL-3.0+。
   - 我们的 playerbots fork 是"GPLv2 或更高版本"。
   - 照抄会让相关代码落入 AGPL，影响以后往上游提交。
   - 做法：按本文描述的规则自己重写，在提交信息或注释里写明参考来源。
4. **沿用项目规则**：
   - 一次只改一个变量，每批至少 5 场。
   - ~~批次不跨 12:00 每日重置~~（2026-12-08 起重启脚本已关掉每日重置）。
   - 编译和推送都要先征得同意。
   - 共享层改动必须跨副本回归，见记忆 `shared-layer-gains-are-not-universal`。

## 3. 我们的卡点（2026-12-04 基线，详见 START-HERE）

| 编号 | 卡点 | 现象 | 现有记录 |
|---|---|---|---|
| B1 | HoS Tribunal | 护卫先打萨满和法师。T1 构建 4/5。法师 46/93 场死，死前 2–3 只护卫同时在打。V1 嘲讽门已证伪，下一方向定为"输出等坦克先接新一波"（坦克首次接触中位 3.0 s）。 | 记忆 `tribunal-taunt-gate-premise` |
| B2 | 连带开怪、多组同上 | AK 暮光厅 ≥6 只没杀完占 64%；第一大厅 Deep Crawler 峰值 ≥4 时团灭率是击杀的 5 倍。HoL 627 等满 120 s 后连带 655。UK 上层两组精英一起上来导致团灭。 | `ak-twilight-chain-pull`、HoL README、UK README |
| B3 | 巡逻怪混群 | HoS 前段巡逻怪掉头没拉中，追进两组。D5"不追走远目标"已修。 | `hos-front-patrol-pull` |
| B4 | 卡住却没人报 | 路线层不设超时、判据只看位移，空转 84 分钟没人报。魔枢 Magus 入口卡死 1/20。AK hold 冻死。 | `two-layers-assume-each-other`、`party-split-by-floor-freezes-leader` |
| B5 | 跨 12:00 重置 | 英雄本每日重置会把整队传出副本，raidtest 记成团灭。**2026-12-08 已解决**：重启脚本启动前把 `instance_reset` 推后一年，P5 不再需要。 | `heroic-daily-reset-noon` |
| B6 | 远程怪来回拉扯 | 魔枢 pack 407 远程怪来回（无害）；AK 施法者不进近战。 | 魔枢 README |
| B7 | 尚未覆盖或卡住的副本 | VH 1/14 通关（波次和守门怪）；PoS 第二波；HoR、CoS、ToC 没有整本路线；魔环 Eregos 需要载具。 | 各本 README / SURVEY |
| B8 | 量化手段 | 每改一处都要人工从事件里找指标；回放页 2026-12-05 起才有怪的位置、仇恨和光环数据。 | `tools/runlab/` |

## 4. 可借鉴项

按优先级排列。每一项都分成五部分：**对方怎么做 → 我们现状 → 移植方案 → 规则 → 验证**。

### P1 输出等坦克先打（threat lead）→ B1，兼顾 B2

**对方怎么做**
- **核心函数**：纯函数 `DungeonClearMath::ShouldHoldThreatLead`（`U/DungeonClearMath.cpp:449`），测试在 `t/TestDungeonClearMath.cpp:1032+`。
- **规则**：
  - 进战斗后，输出职业在**坦克第一次造成伤害**之后再等 `PullPlayerReleaseDelay` 才能出伤害。默认 1.5 s，英雄 3.0 s。
  - 坦克一直没打中时，最多等到"进战斗时刻 + 延迟 + 2500 ms"。
- **不受限制的情况**：
  - 坦克自己
  - 正在挨打的队员
  - 坦克血量低于 `PullThreatLeadPanicHp` 时（默认 60%，英雄 70%），全体放开
  - 治疗永远不受限（另见 `ShouldReleaseFollower`，同文件 :463）
- **例外**：单体技能打的目标如果"正在打非坦克队员"，允许出手（见 `src/.../Multiplier/DungeonClearMultiplier.cpp:60-90`）。
- **实现方式**：
  - `UnitScript::OnDamage` 记录坦克第一次命中，见 `src/DungeonClearModule.cpp:548-563`。
  - `OnPlayerEnterCombat` 记录进战斗时刻（:415）。
  - 一个 multiplier 把伤害类动作的权重置 0。伤害类动作指攻击、`dps assist`、非正面法术。

**我们现状**
- playerbots 里没有任何"等坦克先打"的规则（已搜过）。
- 拉怪时我们用 `DungeonRunAdvanceAction::Pull`（`DungeonRunActions.cpp:1162`）调用 `ReleaseGroup()`，队员随即放开。
- Tribunal 的护卫波次由脚本刷出，全员 0 仇恨，谁先打就追谁。

**移植方案**（playerbots 共享层，要编译）
1. 在 playerbots 里写一个等价的纯函数，加上同样的单元测试用例（照着对方用例的场景重写）。
2. 记录坦克首次命中：
   - 记在坦克所在小队的共享值里，用 `UnitScript` 或现有的 damage 钩子。
   - 我们的 raidtest 已有 `CombatEventBus` 的伤害事件，但 bot 决策不能依赖 raidtest，所以要在 playerbots 内自己记。
3. 加一个 multiplier，作用范围先限定在 `dungeon run` 策略和 Tribunal 波次，再看是否推广到所有 5 人本。
4. 配置项：延迟（默认 3.0 s）、无命中上限（2.5 s）、坦克血量阈值（70%）。都放进 playerbots 配置，默认关；在 raidtest 场景里打开。

**规则**：守规则，只是让 bot 晚出手。对方的"免疫眩晕"属于另一机制（P6 的高级拉怪），不借。

**验证**
- **HoS 整本**：5 场一批。对照组用当前 T1 构建，同一天交替跑。
- **指标**：
  - **Tribunal 前**：每波"输出首次伤害 − 坦克首次伤害"的分布（应 ≥ 0）。
  - **Tribunal 后**：怪打非坦克的秒数，回放页"怪打非坦"那一行，可用 `replay.py` 的 `unit:` 数据直接统计。
  - **法师**：法师死亡次数。
  - **整本**：整本通关数。
- **回归**：AN、FoS、UP 各 5 场。共享层改动在别的本可能是负收益。

### P2 拉怪规模估算 → B2

**对方怎么做**
- **核心函数**：纯函数 `DungeonClearMath::EstimateAggroCount`（`U/DungeonClearMath.cpp:14`）。游戏状态的包装在 `DcPullPlanner::ClassifyPullAdvanced`（`U/DcPullPlanner.cpp:263`）。
- **搜索范围**：
  - 以**目标**为中心，不是以坦克为中心。
  - 搜索半径 = 50 + 拉怪站位半径 + 协助半径 + 12。
  - 每只怪的仇恨距离 = `GetAggroRange(队伍最低等级成员) + CombatReach`。
  - 协助半径取引擎配置 `CreatureFamilyAssistanceRadius`。
- **怎么分组**：先看 `creature_formations`；没有编队时才用 `creature_linked_respawn`（:419-461）。
- **邻居入选的三个条件**（全部从目标测量，:382-404）：
  - 有 VMAP 视线
  - 中间没有关着的门
  - 寻路结果是 `PATHFIND_NORMAL`，且长度 ≤ 1.5 × 搜索半径
- **计数**：
  1. 起点：目标所在整组，加上同层（|dz| ≤ 5）、在目标"仇恨距离 + 站位半径"内的怪。
  2. 只做**一跳**协助扩散，不再继续传递。
  3. 编队闭包：组里有一只被算进来，整组都算。
- **权重**：精英 3，普通 1。超过 `PullDynamicMaxLeeroyMobs × 3`（英雄为 2 × 3）就判为"高级拉怪"。
- **巡逻怪**：`WAYPOINT_MOTION_TYPE` 判为巡逻；随机游荡的怪不算巡逻。
- **测试**：`t/TestDungeonClearMath.cpp`（约 122、1142、1232 行）。

**我们现状**
- `tools/runlab/routecheck.py` 做的是**静态**体检：拉怪点射程、协助半径、hold 点有没有落进别组的仇恨。
- 它不看视线、不看门、不做编队闭包，也没有一个"这一拉会来几只"的总数。
- 运行时没有估算，全靠路线条目手调。

**移植方案**（分两步，第一步不编译）
1. **离线**：在 `routecheck.py` 里加一个 `estimate` 检查，按上面的规则给每个 pack 算"预计来几只、加权多少"。
   - 编队、协助半径、仇恨距离从世界库读。
   - 视线和寻路先跳过，在报告里标注"未查视线"。
   - 用回放数据校准：`replay.py` 的 `pulls()` 给出每组**实际**开怪的单位数，形成"预测 vs 实际"对照表。对方的批跑记录里也有同样的字段。
   - 以 AK、HoL、UK、HoS 的已有归档做回测。
2. **运行时**（视第一步的准确度再定）：领队在 `NextItem` 选中 pack 时，如果加权超过阈值，就走"等控制链 / 回拉到 hold 点 / 等巡逻离开"分支。这一步要编译，属于 playerbots 改动。

**规则**：守规则，只读游戏状态。

**验证**
- **第一步**：回测的命中率，以及对 B2 已知连带点的召回率：AK 1280、HoL 627→655、UK 上层。
- **第二步**：AK 整本 5 场，看第一大厅峰值 ≥4 的比例和团灭率。按记忆 `aggregate-key-must-include-realm`，统计时 key 要带 realm；不能跨天比较。

### P3 巡逻等待与追击绳 → B3

**对方怎么做**
- **巡逻等待** `ShouldWaitForPatrol`（`U/DungeonClearMath.cpp:305`，调用处 `U/DcPullPlanner.cpp:880-910`）：
  - 去掉"独行巡逻怪"后重算一次 P2 的估算。如果去掉后不超阈值、算上就超，就在拉怪距离外停下，等巡逻走开再拉。
  - 等超时就按高级拉怪处理。
  - 配置：`PullPatrolWaitSec` 默认 8，英雄 18。
- **追击绳** `DecideChase`（`U/DungeonClearMath.h:994`，包装在 `U/DcEngageGeometry.cpp:663`）：
  - 选中目标时记下目标位置（锚点）和坦克位置（原点）。
  - 满足以下任一条件就跟：
    - 目标离锚点 ≤ 15 码
    - 目标离原点不比当初远，即正走过来的巡逻
  - 但目标站在别组的仇恨球里时不跟（`TargetInsideBystanderPack`，:588）。
  - 否则原地等 6 s，然后放弃并重新锚定。
  - 已在战斗中的怪一律跟。
- **测试**：两个纯函数都在 `t/TestDungeonClearMath.cpp`（约 2204 行）。

**我们现状**：HoS 有 D5"不追走远目标"，已修（HoS 4/5，GD/DTK 回归 5/5）。它是写死的单条规则，没有"在别组仇恨球里不追"这一条。

**移植方案**（playerbots，要编译）
- 把 D5 改写成 `DecideChase` 那样的三分支：跟 / 等 / 放弃。
- 补上"目标在别组仇恨球内不追"。
- 巡逻等待依赖 P2 的估算，放在 P2 第二步之后做。

**规则**：守规则。

**验证**：HoS 整本 5 场，看前段混群次数（开怪时同时进战斗的组数 ≥2）；GD、DTK 回归。

### P4 用内容信号判断有没有进展 → B4

**对方怎么做**
- **代码**：`DcRunProgress::Detect`（`U/DcRunProgress.cpp:31-95`）。
- **算进展的三种信号**：
  - `InstanceScript::GetCompletedEncounterMask()` 变化
  - 已清锚点数增加
  - 领队离下一个 boss/锚点的距离比历史最近值再近 ≥1 码。换目标时重置最近值。
- **故意不算进展**：拾取、战斗。
- **批跑判据**（`src/TestRun/DcTestRunJob.cpp:~2060-2135`）还会把"战斗画面变化"算作进展：进出战斗、换了受害者、受害者血量变化。
  - 600 s 没有进展判 `no_progress`。
  - 上报卡住原因满 120 s 判 `stalled_timeout`。
- **对方卡住后的处理**：传送队员到坦克身边（`DcStrandedRecovery`）、结束战斗（`DcCombatPurge`）。**都不借**。

**我们现状**
- `DungeonRunAdvanceAction::StuckWithoutProgress`（`DungeonRunActions.cpp:1353`）只看路线游标 along 有没有前进 1 码。
- raidtest 的卡住判据也以位移为主。
- 记忆里多次栽在"有无位移≠有无进展"：空转 84 分钟、跨层冻死、`NextItem` 返回空 target 站死 455 秒。

**移植方案**（分两步）
1. **离线**（不编译）：在 `tools/runlab/anomalies.py` 里加一个"内容进展时钟"，用已有事件回测历史卡住场次，看能多早报出来。
   - 进展信号：boss 死亡、路线条目清完（`route_progress`）、领队靠近下一条目 ≥1 码、战斗画面变化。
2. **raidtest 观察层**（要编译，只读）：
   - `AttemptObserver` 每秒算一次同样的信号。
   - N 秒（先定 300 s）没有进展就写一条 `no_progress` 事件，并按 `aborted` 收尾，原因写清楚。
   - 不碰任何 bot 行为。

**规则**：守规则（只观察）。

**验证**
- **第一步**：对 B4 已知的卡住场次召回率 100%，对正常击杀场次误报 0。
- **第二步**：魔枢整本 5 场。Magus 入口如果卡住，要在 300 s 内以 `no_progress` 收尾，并附上卡住时刻的状态行。

### P5 每日重置保护 → B5（不做：每日重置已在重启脚本里关掉）

**对方怎么做**：`ResetGuardUntil` / `NextResetS`（`src/TestRun/DcTestPlan.cpp:368-403`）。
- 在 `Instance.ResetTimeHour`（UTC）之前 `ResetGuardMin` 分钟（默认 45）到之后 120 s 之间，不启动英雄本和团本。
- 没有可启动的就等待。
- 测试：`t/TestDcTestPlan.cpp:299-316`。

**我们现状**：靠人工和 dungeon-run skill 的约束。skill 里写的是 75 分钟预留，依据是实测最长单场 44 分钟。

**移植方案**（不编译）
- 在批跑脚本里统一加一个守卫函数：现在距下次重置不到"预计单场时长 + 余量"就不启动新场次。
- 批跑脚本指 `docs/investigations/.../run.py` 这一类，建议放进 `scripts/` 的共用模块。
- 单场预计时长按副本取历史 P95。

**验证**：用 11:00 起始的模拟时间做单测。

### P6 拉怪执行与站位 → B6、B2（只借思路）

**对方怎么做**
- **拉怪流程**：状态机 `DungeonClearPullAction::Execute`（`A/DcPullActions.cpp:657`），阶段为 Forming → Advancing → Returning → Engage。
  - 坦克用远程技能开怪：复仇者之盾、英勇投掷、死亡之握、精灵之火（野性），射程 8–30 码，需要视线。
  - 开怪后拉回营地；所有怪都贴到 6 码内就提前停下。
  - 拉怪期间队员被设为 `passive`，宠物设为 `REACT_PASSIVE`，治疗设为 `stay`，assist 权重置 0（`.../Multiplier/DungeonClearMultiplier.cpp:423-448`）。
  - **安全阀**：被拉住的队员血量低于 65%（英雄）、且打他的不是正在拖回来的那组怪时，全员放开。
- **营地选点**：`ComputeSafeCamp`（`U/DcPullPlanner.cpp:980`），沿坦克走过的足迹往回找。
  - 选点要求：离目标 ≥25/35 码（普通/英雄），离其他同层组 ≥25/35 码，最远拖 35/55 码。
  - 远程怪会故意把营地选在**看不见**它的地方，把它逼进近战（`PullRangedLosBreak`，判远程的逻辑在 `U/DcEngageGeometry.cpp:1107`）。
- **路上绕开**：`PullEnRouteAvoid` 让坦克绕开别组的仇恨球。
- **对方没有的**：击退把坦克打进别组的处理（对应我们的 HoL 1230）；"拉怪点看不见怪"的修复（HoL 627）。

**我们现状**：我们有 hold 点回拉（`Pull()` 里 `item.hold`）和清怪控制链（`CcGateOpen`），但都由路线条目逐个手配。

**借什么**：都是思路，代码和对方的足迹、危险区、门、房间注册表耦合太深。
- **"远程怪拉到看不见的拐角"**：可以作为路线条目的新选项，或者写进路线编写规范。用于魔枢 407、AK 施法者。
- **"拉怪期队员被动 + 安全阀"**：对照我们 `ReleaseGroup()` 的时机。P1 落地后再评估要不要做。
- **不借**：高级拉怪时给坦克加眩晕免疫（`U/DcLeaderSignal.cpp:1492-1507`）。这属于违规。

### P7 离线判据与"神谕" → B8

**对方怎么做**
- **单场判据** `DcTestRunVerdict.h`：按优先级依次判 禁用 / 中止 / 团灭（15 s 宽限）/ 暂停 >60 s / 卡住 >120 s / 无进展 >600 s / 总时长 7200 s。
- **每场一条 JSONL 记录**（`DcTestRunRecord.h:168-228`），字段包括：
  - 阵容、装等、时长、结果
  - boss 时间线
  - 死亡（对手、是否在 boss 战）
  - 拉怪预测与实际
  - 卡住阶段
- **十个纯函数"神谕"**：`src/Lab/DcLabOracles.h`。
  - 列表：O1 仇恨归属、O2 输出抢跑、O3 被拉住的队员挨打、O4 坦克在打时有人闲着、O5 tick 饥饿、O6 阶段停留、O7 加入者、O8 来回摆、O9 真人干扰、O10 结果。
  - 可以对保存的 trace 离线重算：`t/LabRescore.cpp`。

**移植方案**（不编译）：在 `tools/runlab/` 加一个 `oracles.py`，用我们的事件归档实现其中适用的几项：

| 神谕 | 我们的数据来源 | 服务于 |
|---|---|---|
| O2 输出抢跑 | `damage` 事件：输出首次伤害早于坦克首次伤害 | P1 |
| O1 仇恨归属 | `unit:` 行的 `t1=`（2026-12-05 起） | P1、B1 |
| O4 坦克在打时有人闲着 | `tank_actions`/`heal_actions` 的空转，加队员没有 damage | B1 |
| O8 来回摆 | 队员或怪的 `pos:` 往返 | B6 |
| 无进展 | P4 的时钟 | B4 |
| 拉怪预测 vs 实际 | P2 的估算 + `replay.py` 的 `pulls()` | P2 |

每批跑完输出一张表，替代现在的手工统计。回放页的团灭卡已经做了其中一部分，可以复用 `replay.py` 的解析。

### P8 脚本事件表：作为新副本的调研材料 → B7

**对方怎么做**
- **框架**：执行器在 `U/DungeonEventExecutor.cpp`，步骤类型在 `Data/DungeonEventRegistry.h:47+`，表在 `Data/Events/DungeonEventTables.h`。
- **覆盖的 WotLK 副本**：UK、UP、HoS、HoL、CoS、ToC、VH、Oculus、PoS、HoR、Nexus、AN、AK、DTK、GD。
- **几个有专门驱动的副本**：

| 副本 | 驱动内容 | 违规点（不能照搬） |
|---|---|---|
| HoR | 吉安娜/希尔瓦娜斯对话、守祭坛过法力克和玛维恩的波次、巫妖王逃亡（`Overrides/HallsOfReflectionDriver.cpp`）；纯判定 `U/DcHorWaveDecision.h` | 伪造区域触发包 |
| CoS | 4 段亚瑟护送、对箱子用奥术干扰器、四处刷怪点、英雄腐化者绕路 | `CosForcePull` 强制仇恨 |
| ToC | 三次对话、侧面怪组；坦克骑马时由驱动操纵马 | `TocForcePull` 清掉怪的 evade 状态并强制攻击 |
| VH | Sinclari 开场、18 波、传送门守护者、用 `GetBossState` 追踪牢房 boss | 5 处强制仇恨 |
| PoS | 走廊驱动、崖边门、把 Tyrannus 加进名单 | 伪造区域触发包、强制仇恨 |
| Oculus | 飞行与龙站点 | 用传送代替点 Nexus 传送门、下龙时用 `NearTeleportTo` 修正高度 |

- **测试**：`t/TestHallsOfReflection.cpp`、`TestOculus.cpp`、`TestPitOfSaron.cpp`、`TestTrialOfTheChampion.cpp`、`TestCullingOfStratholme.cpp`、`TestVioletHold.cpp`。

**怎么用**
- 开 HoR、CoS、ToC 整本，或回头做 VH、PoS 时，先读对方对应的表、驱动注释和纯判定头文件，当作"核心脚本怎么走"的说明书。
  - 这些注释里写了 NPC entry、对话序号、等待条件。
  - 也写了 boss 脚本的坑。
- 再按我们的路线条目（`gossip`、`repeat`、`hold`、`summoned` 等）手写路线。
- 凡是他们靠强制仇恨或传送解决的地方，就是我们要用正常打法另想办法的地方，要在调研里标出来。

### P9 小项

- **战后复活** `DcRezDecision.h` / `U/DcRezRecovery.cpp`，测试 `t/TestPostCombatRez.cpp`。规则：
  - 脱战后选一名活着、会复活的 bot，走到尸体旁正常施放复活。
  - 只算脱战时间，90 s 超时。
  - 对照我们 UK 整本里的"复活修正"，看有没有遗漏的情形，比如复活者自己死了、施法被打断。
- **多坦克选主坦** `U/DcLeaderElection.h:36-45`：
  - 优先级：持有本场的那个坦克 > playerbots 的 `GetMainTankGuid` > 第一个候选。
  - 我们目前固定一名坦克，暂时不需要。

## 5. 明确不借

| 对方机制 | 位置 | 原因 |
|---|---|---|
| 掉队传送 `NearTeleportTo` | `U/DcStrandedRecovery.cpp:307-314` | 传送 |
| 团灭后集体复活并传送到入口 | `U/DcRezRecovery.cpp:878-881` | 复活与传送都不是正常玩法 |
| 不让 bot 释放灵魂 `PreventBotRelease` | `Action/StayDeadAction.h` | 改变死亡流程，且与 raidtest 冲突 |
| 卡住时结束战斗 `DcCombatPurge` | `U/DcCombatPurge.cpp:250-325` | `CombatStop` |
| 强制仇恨 `EngageWithTarget` / `AttackStart` | CoS、ToC、VH、HoS、PoS 驱动；`A/DcPullActions.cpp:240` | 强制仇恨 |
| 传送 boss | `A/DcPullActions.cpp:2837` | 传送 |
| 坦克免疫眩晕 | `U/DcLeaderSignal.cpp:1492-1507` | 加免疫 |
| 队员自己调用 `SetInCombatWith` 进战斗 | `A/DcFollowerActions.cpp:1430, 2130` | 不经正常交战流程 |
| 魔环用传送代替点传送门 | `OculusEvents.cpp:136-150` | 传送 |
| 触发型施法 `CastSpell(..., triggered=true)` | 事件执行器 | 跳过施法条件 |
| 伪造区域触发包 | HoR、PoS、UP 驱动 | 介于两可之间。核心仍检查 bot 在触发体积内；我们已有 playerbots 的 `AiPlayerbot.EmulateAreaTriggers`（UK 整本用过），不需要再引入 |

## 6. 实施顺序

| 阶段 | 内容 | 编译 | 验收 |
|---|---|---|---|
| 0 | P7 `oracles.py`（O2、O1、O4、无进展、拉怪预测 vs 实际）、P2 第一步、P4 第一步、P5 | 否 | 对已有归档出表；P2 对 B2 已知连带点召回率 100%；P4 对已知卡住场次召回率 100%、击杀场次 0 误报 |
| 1 | P1 输出等坦克先打 | 是（playerbots） | HoS 整本 5 场对照，O2 抢跑归零，怪打非坦克秒数和法师死亡下降，整本不低于 4/5；AN、FoS、UP 回归各 5 场不退化 |
| 2 | P3 追击绳三分支；P2 第二步（运行时估算 + 等巡逻） | 是（playerbots） | HoS 前段混群次数下降；AK 第一大厅峰值 ≥4 的比例下降（同日交替对照） |
| 3 | P4 第二步：raidtest 无进展判据 | 是（raidtest，只读） | 魔枢 5 场，卡住场次在 300 s 内以 `no_progress` 收尾 |
| 4 | P8：HoR/CoS/ToC 调研，或 VH、PoS 复盘 | 否（调研）→ 按副本另定 | 每本一份 SURVEY，标出对方靠违规手段解决、需要我们另想办法的点 |

阶段 0 不需要编译，可以立刻开始。它的产出（O2、怪打非坦克等指标）同时是阶段 1 的基线。

## 7. 新会话开场

可以直接复制：

> 读 `docs/START-HERE.md` 和 `docs/09-mod-dungeon-clear-借鉴优化-设计.md`。从第 6 节阶段 0 开始：先在 `tools/runlab/` 写 `oracles.py`，实现 O2 输出抢跑、O1 仇恨归属、O4 闲置、拉怪预测 vs 实际，用 HoS 已有归档出基线表。对方源码在 `/Users/nowcoder/IdeaProjects/github/mod-dungeon-clear`，只借思路、不复制代码（AGPL）。编译、推送前先问我。

## 8. 参考

- **对方的设计说明**：对方源码里大量的设计理由写在注释中，尤其是 `conf/mod_dungeon_clear.conf.dist`（每个配置项的说明）和 `Data/Events/DungeonEventTables.h`。
- **分析记录**：
  - 2026-12-04 的只读分析：记忆 `mod-dungeon-clear-analysis`。
  - 2026-12-05 的两份深读报告：拉怪侧、跑本控制侧。本文第 4 节已吸收这两份报告，关键行号已人工抽查（`ShouldHoldThreatLead`、眩晕免疫、`DcRunProgress::Detect`）。
- **我们的相关文件**：
  - 设计 [08-整本通关与AI带队](08-整本通关与AI带队-设计.md)
  - `DungeonRunActions.cpp`
  - `tools/runlab/routecheck.py`、`anomalies.py`、`replay.py`

## 9. 还没落实的部分（2026-12-06 整理）

已完成：P7 `oracles.py`（O1、O2、O4、无进展、拉怪预测对实际）、P2 第一步 `routecheck.py --estimate`、P4 离线回测和 raidtest 观察层、P5（`reset_budget()` 已覆盖）。P1 由数据否决，不做。

按和当前卡点的相关度排列：

| # | 项 | 编译 | 对应卡点 | 状态 |
|---:|---|---|---|---|
| 1 | P6 营地余量：打怪的位置离其他同层组 ≥25 码（英雄 35） | 否 | HoL 1165/1205 连带（上游呼救半径改为中心到中心后退化，见 `sync-baseline-2026-12-06`） | **已做**（2026-12-06）：`routecheck.py` 加 `CAMP`，默认 30 码（HoL 回测：<30 码 46% 连带，30–35 码 6%）；HoL 1160 改在南边走廊拉、hold 放进走廊，8/8，1165 连带 0/8（原 6/7）、1205 0/8。见 `camp-margin-2026-12-06/FINDINGS.md`。冲锋/击退类怪的“推出方向”routecheck 还不检查 |
| 2 | P3 追击绳三分支（跟 / 等 6 s / 放弃重锚），加"目标在别组仇恨范围内不追" | 是（playerbots） | HoL 战斗漂移连带（阶段 0：HoL 一半连带来自漂移）、HoS 前段巡逻 | **暂缓**（2026-12-06 回测）：对方只管未进战斗的目标，HoL 漂移连带它管不到；同步后 7 批，开怪前追击引起的连带几乎为 0，漂移+站在别组旁+连带的战斗 0 死亡（HoL 250 ms 的 10 人是 1160 冲锋，已用路线修）。见 `dungeon-clear-items-2026-12-06/FINDINGS.md` |
| 3 | P6 拉怪路上绕开别组仇恨范围（`PullEnRouteAvoid`） | 是 | 呼救改中心到中心后，"走近被拉到"取代"呼救带来" | **暂缓**（2026-12-07 回测）：同步后 7 批，"走进去"的战斗 HoS 0、AK 0/1、HoL 100 ms 0、魔枢 1 死亡；HoL 250 ms 的 6 人离受害者 41–50 码，不是路过被拉到。死亡都在按计划开怪的战斗里。见 `dungeon-clear-items-2026-12-06/FINDINGS.md` |
| 4 | P6 远程怪拉到看不见的拐角，逼它进近战（`PullRangedLosBreak`） | 否（路线条目）或是 | 魔枢 407、AK 施法者 | 未做 |
| 5 | P6 拉怪期间队员被动 + 血量安全阀 | 是 | 控制施法者/输出替坦克开怪 | 原计划等 P1，P1 否决后没重新评估 |
| 6 | P2 第二步：运行时估算 + 等巡逻走开（`ShouldWaitForPatrol`） | 是 | 多组同上、巡逻混群 | 暂缓：HoS/魔枢静态连带已手配；HoL 连带多为漂移 |
| 7 | P7 余下判据：O8 来回摆、O3 被拉住的队员挨打、O5 tick 饥饿、O6 阶段停留；每场一条 JSONL；O4 闲置原因拆分（移动/躲技能/读条/没目标） | 否 | 量化 | 未做 |
| 8 | P4 尾巴：打不死的怪用怪血量创新低判进展（已实现，无实测样本）；"上报卡住原因满 120 s"判据 | 是（raidtest） | 卡住没人报 | 未做 |
| 9 | P8 HoR/CoS/ToC 调研，VH/PoS 复盘 | 否 | 未覆盖副本 | 未做 |
| 10 | P9 战后复活规则对照 UK 复活修正（复活者自己死、施法被打断） | 否 | — | 未做；多坦克选主坦用不上 |

另：对方 HEAD 仍按 `92b250f` 记录，之后的上游新功能没查。
