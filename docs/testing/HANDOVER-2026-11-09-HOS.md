# 英雄岩石大厅交接（2026-11-09）

> 当前接手已转到[2026-11-12交接](HANDOVER-2026-11-12-HOS.md)。本页保留版本/补丁历史，下方旧状态与运行命令不代表当前授权。

本机当前工作面是 HoS 整本稳定性。新会话从 [START-HERE](../START-HERE.md) 进入，再看 [Boss 台账](BOSS-LEDGER.md) 和 [整本记录](bosses/heroic-hos-run/README.md)。本页记录版本和接手顺序，逐场证据在 [HoS 调查记录](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md)。

## 当前进度

| 工作项 | 已验证 | 还缺什么 |
|---|---|---|
| 英雄 HoS 整本 | 11-10 召回修复版固定五场 **4/5 通关**，上一批 H2 **3/5**。五场都接战 Krystallus，四场进入 Tribunal 均通过并完成 Sjonnir。 | 胜率提升与稳定性均待验收。realm7 检查点与 realm1 原入口诊断均单列。 |
| Krystallus 散开 | 已按实际路径末点和石化前可达位置评分，保留能拉开间距的部分路径。旧无地板快捷路径已排除。 | 安全散开仍待验收。新批 realm1 满血牧师首轮被两名队友叠加碎裂 17,066 击杀。H2 realm2/run2486 小怪先压治疗 **11,609**，碎裂后剩 **493**，控制者普攻致死。H2 realm5/run2464 牧师满血进入首轮，含旧火元素的同次碎裂 **16,658**。 |
| 火元素与图腾召回 | 战中漏召唤门禁已修。接战前已有火元素仍能参与正常碎裂。realm7/run2496 在恢复期两次直接采到活跃 2894 火图腾距萨满 **15.41 码**，触发器因 `fire_elemental_protected` 拒绝。realm7/run2497 确认普通图腾召回因空目标被拒。run2499 已实测两次自身目标施放并清空火槽，run2498 同版仍保护活跃 2894。11-10 整本采到 136 次召回、123 次普通火槽清空。 | 接战前已有火元素的处理待单独验证。 |
| Tribunal H1 治疗补位 | realm7/run2493 触发后靠近并实际恢复治疗。run2494 七次重复目的地重试被拒，原移动继续，随后牧师给坦克有效治疗 **2,853**。 | 保留当前策略。旧场两次拒绝的具体分支无法从当时日志还原。 |
| Tribunal E1 提前嘲讽 | realm7/run2494 护卫 253 在贴身前被 31790 命中，改追坦克，首次记录普攻打坦克。首击距命中 **4.539 秒**，光环已结束，坦克已有后续伤害。 | 11-10 整本 7 条提前入选，2 条实际命中且首击在光环内打坦克。前一批 9 条均遇冷却。realm4 护卫 267 在名义冷却结束后 **20ms** 首击萨满，早于下一条坦克决策。 |
| Tribunal 交怪与离场 | run2500 两次取消暴风雪及完成后正常离场已覆盖。run2501 朝向候选20只护卫产生24条实际接手确认，法师、萨满顺劈承伤均为0，末段法师另有免疫。 | 候选稳定性待验收。run2501 牧师凝视后被冲锋击杀，仍自然团灭。转向宠物后的等待分支缺新候选实测。 |

整本证据以 [H2 五场入口回归](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h2-五场入口整本回归2026-11-09) 为准。散开机制证据在 [石化前可达点评分](../investigations/hos-shatter-reachable-2026-11-06/README.md)。诊断版的三场原 Krystallus 检查点 run2495–2497 均零死亡击杀，耗时分别为 197.270、189.665、159.291 秒。[普通图腾召回实测](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#普通图腾脱战召回空目标实测2026-11-09)。

自身目标候选版 run2498 152.379 秒击杀，零死亡，run2499 162.309 秒击杀，零死亡。两场检查点独立计数。[自身目标实测](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回自身目标实测2026-11-09)。

11-10 冻结召回修复版完成五场整本，四场通关。realm4 的 Tribunal 一度停滞，随后自然恢复。[新批逐场证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回修复后五场原入口回归2026-11-10)。

## 待办顺序与验收

1. **局部治疗避砸击落点方案待评审。** [2026-11-12设计](specs/2026-11-12-hos-healer-smash-design.md)覆盖普通flee、治疗靠近和凝视逃离：普通补位同时验实际砸击间距、凝视路径及治疗LOS/距离，拟12码触发、14码末点；紧急凝视保留原安全回落。HoS两动作局部适配及缓存近距入口，既有权重、移动锁、苦修及奉献修复保留。按tech-design门禁待人工评审后实施，边界/四线程构建/单场运行另按当轮授权。本轮纯设计，20份已测源码/路线指纹一致，无编译或新场次，固定整本仍4/5。[设计依据与未采控制位](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/brann-checkpoint/priest-movement-review/README.md)。
2. **继续采 Krystallus 近距窗口。** realm1/run2497 五次近距 Boss 查找失败，距队友 1.93–3.98 码，散开均未入队。查找恢复后赶上首轮，权重 56 击退前六次入队、两次派发 5 码，1.25 码为零。牧师首轮有效碎裂伤害为 0。本场在 Tribunal 自然团灭，1,999.538 秒，八库已收尾，固定整本仍为 4/5。保留当前触发条件，等独立场次出现近距 Boss 查找缺失持续到击退，再评估独立识别。短步实战到位及活跃火元素参与碎裂单列。[原入口证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#同-tick-原入口实测-realm1run24972026-11-10)。
3. **候选策略稳定后跑固定五场原入口回归。** 同一冻结二进制、Heroic、`heroic5gear-n5talents-v2`、cheat0、原路线与超时。分别记整本、各 Boss 到达与终态、首次减员和机制覆盖。保留自然失败，检查点和整本分开统计。

其他未排期项继续走 [BACKLOG](BACKLOG.md)。UP 入口恢复机制已验证，整本仍待查斯卡迪和伊米隆。聊天回复工作量已限流，历史 175.6 秒尚未复现。HoS 假吃喝门禁已修，异常视线外持有者的原几何仍待复现。

## 版本与工作树

| 仓库 | 当前分支与基点 | 交接时状态 |
|---|---|---|
| 管理库 | `codex/post-merge-stalls-1105`，当前 HEAD `8838871` | 另有既存的入口、台账、AK、脚本和缓存改动。提交交接时只选本轮文档。 |
| `azerothcore-wotlk` | `main` / `162f697b6` | 已跟踪源码干净，另有未跟踪 `sync.sh` 和 `sync.since`。 |
| `mod-playerbots` | `codex/post-merge-stalls-1105` / `33d334a0` | **17 个已跟踪文件未提交**，含已测H1/E1、路线/离场、交怪朝向候选、凝视观测及准备短步诊断。run2502冻结差异在凝视观测归档，当前安全路径候选已以run2503实测，仅HoSActions.cpp相对run2502变化；完整差异/二进制已冻结。本轮另在GenericSpellActions.cpp/HoSActions.cpp补奉献/站位TRACE，已构建并以run2504采样；run2504对应新诊断版。11-12又在PaladinActions.h/cpp加入奉献自身范围候选，已构建并以run2505验证实际施放；接手净收益及副本稳定性仍待验收。 |
| `mod-raidtest` | `codex/hos-knockback-floor-1105` / `cfc87ac` | `src/Observer/CombatEventBus.cpp` 有未提交的接战观测，另有未跟踪的 AK `-cc.conf.dist` 场景。 |

HEAD 只表示源码基点。两个模块的已测诊断差异均有归档补丁。playerbots 工作树另有已构建、原入口仅在首轮碎裂后覆盖提权的 Krystallus 准备短步候选。重建 run2497 的诊断版时，playerbots 基点为 `1051c16d`。重建 run2498–2499 的自身目标版时，使用上表提交。两个版本都按顺序核对以下诊断补丁。

1. playerbots [H2 的八文件差异](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/h2/playerbots.diff)。
2. playerbots [召回触发探针](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/krystallus-probe/playerbots-probe.diff) 和 raidtest [接战探针](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/krystallus-probe/raidtest-probe.diff)。
3. playerbots [召回动作探针](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/recall-action-probe/recall-action-probe.diff)。
4. 准备短步候选另应用 [两文件差异](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/krystallus-preparation-2026-11-10/preparation-candidate.diff)。
5. 原入口同 tick 探针另应用 [日志差异](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/krystallus-first-round-alignment-2026-11-10/spread-trigger-probe.diff)。

| 本机冻结二进制（在 `azerothcore-wotlk/var/bin/`） | SHA-256 | 适用口径 |
|---|---|---|
| `ws-hos-tribunal-healer-h2-1109` | `4355b42204aa44a53c914b87d2c55db9f5d8268915faf9002f87440738d8f3d1` | 上一批 H2 整本 3/5 的复现基线。 |
| `ws-hos-recall-action-probe-1109` | `cf7e2d2b3899047912445d250b5ec497224b5c36733725413386d79cf9c5c6e2` | 召回诊断，已用于 run2496 的火元素保护和 run2497 的普通图腾空目标实测。 |
| `ws-hos-consecration-self-1112` | `b1e1deddfec4be0d4fa62e611b2a5afcaebc1cffe7444bed0cc3bcf553d53d64` | run2505局部修复版，31次自身目标实际施放、6次新窗口；路线停滞aborted，未完成检查点。 |
| `ws-hos-consecration-position-1111` | `d5bde03efdd3c856a3d6043f378ab982c9190256ead58709eb4be22578d3426d` | run2504奉献/站位观测；睡眠前机制有效，合盖后的终态排除正常胜负。 |
| `ws-hos-recall-self-target-1109` | `300b77b72ab5391d8720093de0c0ad43e1c8074154a7c7ec8a00a2a1958a6594` | 原检查点验证自身施放和清槽，11-10 原入口整本 4/5。 |
| `ws-hos-preparation-step-1110` | `c304efbbd5fbce83ffc5e3161f5d2c5139853f92f6f3d9a73da5781cbd8a5609` | 原检查点零死亡击杀，原入口单场通关。短步仍未覆盖。 |
| `ws-hos-spread-trigger-1110` | `92c9a124b1b7a5defdc371fc798672e157535b2e1d990a3b6582b00b2b6b2866` | realm1/run2497 原入口同 tick 探针，已收尾。 |
| `ws-hos-exit-gossip-1110` | `8ad2dd1d8cfe80e3a8ee9ecac7f57071726c7b2a58991f86a9bb5ef874a33a82` | 搭配归档路线，布莱恩检查点已收尾。 |
| `ws-hos-protector-handoff-1110` | `dc2ca5225290150961e8a42f93a9777f257c2c24dee150d0584aa90e1ba4bea3` | realm1/run2499 远程交怪候选检查点已收尾。 |
| `ws-hos-cleave-observe-1111` | `6a33af0068c69e16f5e2b9812d1589fbc7e170449aa53c68032a763ca9fb130f` | realm1/run2500 顺劈观测检查点已收尾，原交怪行为。 |
| `ws-hos-facing-handoff-1111` | `f0816d2fdf7f4e7d196fb8945aa9189e4fa0824316e777002ec6b6a237b8dcc3` | realm1/run2501 朝向筛点与接手等待候选，检查点已收尾。 |
| `ws-hos-gaze-move-observe-1111` | `138a7a92b6d5bb2c4418798259038d4be9225c640751646181482692d7d71706` | realm1/run2502纯凝视观测；Tribunal通过、后续怪包wipe，已收尾。 |
| `ws-hos-gaze-safe-path-1111` | `5fff542200222d266ec787f53a117c7cc7e849c279845b23b1068cfbb59287cb` | realm1/run2503安全路径候选，24/24到点，Tribunal自然wipe，已收尾。 |

## 本机恢复方式

- realm1/run2503安全路径候选及此前检查点均已收尾；18:48:55八库未闭合0、八端口无监听、专用helper退出，32份原配置和冻结输入指纹一致。MySQL保留。
- 复现诊断时用原检查点 `heroic-hos-krystallus-evidenced-room-h5g`，realm7 端口 45006，FIFO `/tmp/ac_world_fifo7`。在管理库根目录以 `BIN="$PWD/azerothcore-wotlk/var/bin/ws-hos-recall-action-probe-1109" bash scripts/restart_realm.sh 7` 启动。确认监听后发 `raidtest run heroic-hos-krystallus-evidenced-room-h5g --attempts 1`。
- 临时追加 [原 TRACE 配置](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/recall-action-probe/logger.txt) 到 `azerothcore-wotlk/env/dist/etc/realm7/worldserver.conf`。终态后归档 `KrystallusProbe.log`、动作片段、事件、阵容与终态，停专用服务并恢复原配置，再核验八库和进程。见 [运行与收尾流程](WORKFLOW.md)。
- 需要编译时遵循当轮授权，默认四线程。当前构建树为 `azerothcore-wotlk/var/build/obj`，最近成功命令为 `SDKROOT=/Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk CCACHE_DISABLE=1 MTHREADS=4 cmake --build azerothcore-wotlk/var/build/obj --target worldserver --parallel 4`。先确认没有在飞基线，单独冻结新二进制。
- 保持正常游戏规则。mod-raidtest 只编排和观察，沿用原难度、装备、cheat 和路线，独立记录任何基线变化。保留各仓库既有改动。
