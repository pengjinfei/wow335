# 英雄岩石大厅交接（2026-11-09）

本机当前工作面是 HoS 整本稳定性。新会话从 [START-HERE](../START-HERE.md) 进入，再看 [Boss 台账](BOSS-LEDGER.md) 和 [整本记录](bosses/heroic-hos-run/README.md)。本页记录版本和接手顺序，逐场证据在 [HoS 调查记录](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md)。

## 当前进度

| 工作项 | 已验证 | 还缺什么 |
|---|---|---|
| 英雄 HoS 整本 | 最新 H2 固定五场 **3/5 通关**，和上一批持平。五场都接战 Krystallus，两场在那里团灭，三场进入 Tribunal 均通过并完成 Sjonnir。 | 胜率提升与稳定性均待验收。后续 realm7 检查点单列。 |
| Krystallus 散开 | 已按实际路径末点和石化前可达位置评分，保留能拉开间距的部分路径。旧无地板快捷路径已排除。 | 安全散开仍待验收。H2 realm2/run2486 小怪先压治疗 **11,609**，碎裂后剩 **493**，控制者普攻致死。H2 realm5/run2464 牧师满血进入首轮，含旧火元素的同次碎裂 **16,658**。 |
| 火元素与图腾召回 | 战中漏召唤门禁已修。接战前已有火元素仍能参与正常碎裂。realm7/run2496 在恢复期两次直接采到活跃 2894 火图腾距萨满 **15.41 码**，触发器因 `fire_elemental_protected` 拒绝。 | realm7/run2495 四次普通图腾召回入队后均 `USELESS`，可从清目标日志和源码还原为空 `current target`，待直接采 `isUseful()` 判定。run2496 所有召回都止于触发器，动作探针无样本。 |
| Tribunal H1 治疗补位 | realm7/run2493 触发后靠近并实际恢复治疗。run2494 七次重复目的地重试被拒，原移动继续，随后牧师给坦克有效治疗 **2,853**。 | 保留当前策略。旧场两次拒绝的具体分支无法从当时日志还原。 |
| Tribunal E1 提前嘲讽 | realm7/run2494 护卫 253 在贴身前被 31790 命中，改追坦克，首次记录普攻打坦克。首击距命中 **4.539 秒**，光环已结束，坦克已有后续伤害。 | 整本 9 条提前入选均遇冷却，未复现提前命中。realm4 护卫 267 在名义冷却结束后 **20ms** 首击萨满，早于下一条坦克决策。 |

整本证据以 [H2 五场入口回归](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h2-五场入口整本回归2026-11-09) 为准。散开机制证据在 [石化前可达点评分](../investigations/hos-shatter-reachable-2026-11-06/README.md)。后续两场原 Krystallus 检查点 run2495、run2496 分别零死亡击杀，耗时 197.270 秒和 189.665 秒。

## 待办顺序与验收

1. **先补 36936 普通图腾脱战样本。** 复用已经编好的最新诊断版。采到普通火槽（如天怒图腾 57722）和 `active=true reason=totem_present` 后，在同一萨满、同实例、同一 AI tick 对齐 `krystallus-recall-action`。验收读实际 `target_value`、`target_guid` 和 `reason`。若再次只出现活跃火元素保护，按未覆盖动作判定记账，复用已有保护证据。见 [历史回放](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回动作目标回放) 和 [保护实测](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回保护实测2026-11-09)。
2. **确认空目标后，再试 36936 自身目标。** 优先将改动限于 `CastTotemicRecallAction`。先验普通图腾脱战时实际施放 36936、火槽随之清空。活跃 2894 的保护仍在触发器层，需要单独决定 HoS 接战前如何用正常技能处理已有火元素。避免把普通图腾召回成功算成活跃元素问题已修。
3. **在原入口追 Krystallus 首轮小怪与散开。** 记录击退前存活的邻近怪、击退后首次接战治疗、两个嘲讽的实时门禁，以及碎裂前血量和逐来源伤害。原 realm7 检查点会先清 20 个指定刷怪点，包括历史控制者和碎片怪，适合探针验证。run2496 同刷怪点 126732 的样本发生在前置，当时两嘲讽均冷却，Boss 阶段的重叠仍待采。见 [两场首轮复盘](../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#krystallus-两场团灭首轮复盘2026-11-09)。
4. **Tribunal 单列复验。** H1 保持原移动门禁。E1 优先采技能可用、贴身前实际命中、强制攻击期间首击转向的完整窗口。冷却结束到下一次决策之间的漏接另列，避免扩大到整轮 AI 频率。
5. **候选策略稳定后跑固定五场原入口回归。** 同一冻结二进制、Heroic、`heroic5gear-n5talents-v2`、cheat0、原路线与超时。分别记整本、各 Boss 到达与终态、首次减员和机制覆盖。保留自然失败，检查点和整本分开统计。

其他未排期项继续走 [BACKLOG](BACKLOG.md)。UP 入口恢复机制已验证，整本仍待查斯卡迪和伊米隆。聊天回复工作量已限流，历史 175.6 秒尚未复现。HoS 假吃喝门禁已修，异常视线外持有者的原几何仍待复现。

## 版本与工作树

| 仓库 | 当前分支与基点 | 交接时状态 |
|---|---|---|
| 管理库 | `codex/post-merge-stalls-1105`，本交接前 HEAD `69c4afd` | 另有既存的入口、台账、AK、脚本和缓存改动。提交交接时只选本轮文档。 |
| `azerothcore-wotlk` | `main` / `162f697b6` | 已跟踪源码干净，另有未跟踪 `sync.sh` 和 `sync.since`。 |
| `mod-playerbots` | `codex/post-merge-stalls-1105` / `1051c16d` | **10 个已跟踪文件未提交**。H1/E1 策略、移动与嘲讽诊断共 8 个文件，另有萨满召回触发诊断和通用召回动作诊断各 1 个。 |
| `mod-raidtest` | `codex/hos-knockback-floor-1105` / `cfc87ac` | `src/Observer/CombatEventBus.cpp` 有未提交的接战观测，另有未跟踪的 AK `-cc.conf.dist` 场景。 |

HEAD 只表示源码基点。当前两个模块的已跟踪差异与归档补丁逐字节一致。新 worktree 若要重建，先在对应仓库确认基点和干净状态，再按顺序核对以下补丁。现有工作树已包含这些改动。

1. playerbots [H2 的八文件差异](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/h2/playerbots.diff)。
2. playerbots [召回触发探针](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/krystallus-probe/playerbots-probe.diff) 和 raidtest [接战探针](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/krystallus-probe/raidtest-probe.diff)。
3. playerbots [召回动作探针](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/recall-action-probe/recall-action-probe.diff)。

| 本机冻结二进制（在 `azerothcore-wotlk/var/bin/`） | SHA-256 | 适用口径 |
|---|---|---|
| `ws-hos-tribunal-healer-h2-1109` | `4355b42204aa44a53c914b87d2c55db9f5d8268915faf9002f87440738d8f3d1` | 最新整本 3/5 的复现基线。 |
| `ws-hos-recall-action-probe-1109` | `cf7e2d2b3899047912445d250b5ec497224b5c36733725413386d79cf9c5c6e2` | 下一次普通图腾诊断，已用于 run2496。 |

## 本机恢复方式

- 交接前已重新只读核验，realm1–8 没有未结束任务或 worldserver 监听，上一场专用 helper 已退出，原配置和冻结二进制指纹匹配。MySQL 保留。
- 下一场原检查点用 `heroic-hos-krystallus-evidenced-room-h5g`，realm7 端口 45006，FIFO `/tmp/ac_world_fifo7`。在管理库根目录以 `BIN="$PWD/azerothcore-wotlk/var/bin/ws-hos-recall-action-probe-1109" bash scripts/restart_realm.sh 7` 启动。确认监听后发 `raidtest run heroic-hos-krystallus-evidenced-room-h5g --attempts 1`。
- 临时追加 [原 TRACE 配置](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/recall-action-probe/logger.txt) 到 `azerothcore-wotlk/env/dist/etc/realm7/worldserver.conf`。终态后归档 `KrystallusProbe.log`、动作片段、事件、阵容与终态，停专用服务并恢复原配置，再核验八库和进程。见 [运行与收尾流程](WORKFLOW.md)。
- 需要编译时遵循当轮授权，默认四线程。当前构建树为 `azerothcore-wotlk/var/build/obj`，最近成功命令为 `SDKROOT=/Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk CCACHE_DISABLE=1 MTHREADS=4 cmake --build azerothcore-wotlk/var/build/obj --target worldserver --parallel 4`。先确认没有在飞基线，单独冻结新二进制。
- 保持正常游戏规则。mod-raidtest 只编排和观察，沿用原难度、装备、cheat 和路线，独立记录任何基线变化。保留各仓库既有改动。
