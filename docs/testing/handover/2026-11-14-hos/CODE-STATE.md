# HoS代码状态与保存清单（2026-11-14）

**当前工作树为C1累计改动，不是A4。此页整理来源/边界，不宣称完成代码审查或修复。** 本轮产品源码零修改；没有清理诊断、改接口、移动文件或重排旧补丁，避免把未验收行为混成一次“整理”。

## 四库与归档方式

[before-state.json](before-state.json)记录整理前所有tracked/untracked条目、SHA、分支/HEAD及本地upstream差异（未fetch，非远端实时状态）。管理库大量未跟踪证据/脚本仍在原位；不是可仅靠HEAD复原的干净仓库。本轮不add/commit/reset/stash或推送。

- [核心完整差异](core-working-tree.diff)：MotionMaster.cpp/h两文件，预计算路径透传。
- [playerbots完整差异](playerbots-working-tree.diff)：18个tracked文件，累计策略+观测，不是某一候选的独立patch。
- [raidtest完整差异](raidtest-working-tree.diff)：CombatEventBus.cpp，只做观测。
- [未跟踪HoSValueContext.h原字节](untracked/playerbots/src/Ai/Dungeon/HoS/HoSValueContext.h)：**普通git diff不包含它**，但BuildSharedValueContexts.cpp已引用，是恢复/构建时必需文件。

这些patch用于保存和比对，不能再次套到已有改动的工作树；从干净HEAD恢复也必须逐库匹配基点并补回未跟踪头文件。当前模块/核心有配套调用，不应只撤核心接口而保留调用方。

## 行为分组和调用边界

| 组 | 当前接入/文件 | 需要保留的边界 |
|---|---|---|
| Krystallus/召回 | HoSActions.cpp、HoSTriggers.*、ShamanTriggers.cpp | 萨满1.25码准备候选/空目标权重与旧碎裂策略；召回活跃火元素保护。ShamanActions.h自身目标覆盖已在HEAD，不是本轮dirty文件 |
| RD提前接手及诊断 | PaladinActions.cpp/h、PaladinTriggers.cpp、GenericSpellActions.cpp | 正常施法门禁、RD目标/效果池及原冷却。日志命中与持续威胁分开验收 |
| 奉献 | CastConsecrationAction，PaladinActions.cpp/h | 自身施法目标与范围判据是全局行为，影响正常pull/前段，不限Tribunal |
| 清算实时守卫 | CastHandOfReckoningAction::isUseful | C1新增7行，全局拒绝已由坦克持有目标；不要与HoS局部54合并归因 |
| HoS补拉54 | HoSStrategy、Action/TriggerContext、HoSActions/HoSTriggers.* | C1新增71行，英雄HoS且Tribunal进行中、当前合法近身护卫追同队非坦克，继承正常清算；RD55/奉献52等保留 |
| 交怪89/凝视 | HoSStrategy、HoSActions/HoSTriggers.*及Context | 交怪有状态pending列表；受阻/无安全路径的true可消耗该轮，OK不等于移动。不能简单删安全约束或把所有true改false |
| 局部治疗/路径 | HoSActions/HoSTriggers.*、HoSValueContext.h、BuildSharedValueContexts.cpp、核心MotionMaster.cpp/h | HoS治疗flee/reach覆盖、250ms缓存、凝视偏好和预计算路径配套；苦修/正常施法让位仍需保留 |
| Brann离场 | route、DungeonRouteMgr.cpp/h、DungeonRunActions.cpp | wait_boss_active=2是路线/解析/执行器配套；A4旧exe忽略新字段，复测要明确旧路线 |
| 只读观测 | GenericSpellActions/MovementActions及CombatEventBus.cpp | 施法/移动/顺劈/凝视诊断仍可能改变负载；不能补进旧程序后称精确A4 |

更细的20文件A4→B3、9文件78行B3→C1差异与来源验证，见[版本审计](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-version-regression-audit-2026-11-13/README.md)。本轮不重新运行历史C++夹具，不把之前定向通过当整本验收。

## 留存程序与工作树分开记录

- A4: `azerothcore-wotlk/var/bin/ws-hos-recall-self-target-1109`，SHA `300b77b72ab5391d8720093de0c0ad43e1c8074154a7c7ec8a00a2a1958a6594`。
- B3: `azerothcore-wotlk/var/bin/ws-hos-healer-smash-1112`，SHA `cf73371765ea32c954d0bcad165e613fb02242c4b14d4c71781b43c93993dd7f`。
- C1: `azerothcore-wotlk/var/bin/ws-hos-pickup-1113`，SHA `b6df896f06aad9c88ab160ec6cb888dff6b607b6ea20c3cddd1ef3ac7e67ca89`。

三个实文件SHA本轮重验吻合，未执行程序。A4复测的74份冻结输入也保持一致；它们既记录旧程序/隔离路线，也保护当前C1源码/基础配置不漂移，并不意味着74项都是A4源码。

此前构建/边界测试见各候选原证据，授权已耗尽。当前未实施：交怪受阻恢复、仅停用89入口的隔离候选。请勿把历史“待实现”“下一步”当作当前执行授权。

## 完整产品文件状态（整理前）

### core

分支 `main`，HEAD `162f697b64e4cd17097218a99d9157072407809e`。

- ` M` `src/server/game/Movement/MotionMaster.cpp`
- ` M` `src/server/game/Movement/MotionMaster.h`
- `??` `pmon_total.json`（既存非本轮HoS源码，保留）
- `??` `sync.sh`（既存非本轮HoS源码，保留）
- `??` `sync.since`（既存非本轮HoS源码，保留）

### playerbots

分支 `codex/post-merge-stalls-1105`，HEAD `33d334a0dd15410c238d8df993d1e9bdc091d3ab`。

- ` M` `data/dungeon-routes/599-halls-of-stone.route`
- ` M` `src/Ai/Base/Actions/DungeonRunActions.cpp`
- ` M` `src/Ai/Base/Actions/GenericSpellActions.cpp`
- ` M` `src/Ai/Base/Actions/MovementActions.cpp`
- ` M` `src/Ai/Class/Paladin/Actions/PaladinActions.cpp`
- ` M` `src/Ai/Class/Paladin/Actions/PaladinActions.h`
- ` M` `src/Ai/Class/Paladin/PaladinTriggers.cpp`
- ` M` `src/Ai/Class/Shaman/ShamanTriggers.cpp`
- ` M` `src/Ai/Dungeon/HoS/HoSActionContext.h`
- ` M` `src/Ai/Dungeon/HoS/HoSActions.cpp`
- ` M` `src/Ai/Dungeon/HoS/HoSActions.h`
- ` M` `src/Ai/Dungeon/HoS/HoSStrategy.cpp`
- ` M` `src/Ai/Dungeon/HoS/HoSTriggerContext.h`
- ` M` `src/Ai/Dungeon/HoS/HoSTriggers.cpp`
- ` M` `src/Ai/Dungeon/HoS/HoSTriggers.h`
- ` M` `src/Bot/Engine/BuildSharedValueContexts.cpp`
- ` M` `src/Mgr/Dungeon/DungeonRouteMgr.cpp`
- ` M` `src/Mgr/Dungeon/DungeonRouteMgr.h`
- `??` `src/Ai/Dungeon/HoS/HoSValueContext.h`（独立保存）

### raidtest

分支 `codex/hos-knockback-floor-1105`，HEAD `cfc87ac1c3560877b6826d67fb2aca4a6c3315ef`。

- ` M` `src/Observer/CombatEventBus.cpp`
- `??` `conf/mod-raidtest-scenario-heroic-ak-run-h5g-cc.conf.dist`（既存非本轮HoS源码，保留）

管理库1426个未跟踪文件和13个tracked变更完整列表在JSON，不在此重复；其中AK记录、共享启动脚本及原pyc删除不属于本轮交接可随意整理的范围。

[主交接](../../HANDOVER-2026-11-14-HOS.md) · [整理验证](verification.json)
