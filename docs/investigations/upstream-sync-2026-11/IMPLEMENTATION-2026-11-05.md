# 2026-11-05 实施与回归

用户授权按同步调查的下一步开始实施。顺序：萨满附魔异常机制分析；UP/HoS 补样本；AK 963 局部路线。需要时仅 worldserver 目标增量构建 -j4。不自动同步上游、不改变装备/cheat/难度。

## R1：补齐 UP/HoS 的新基线

开场前预声明：使用既有 ws-sync1104b（SHA-256 5788d2a681a758924f2b276928bd260b04da0f96dc52277f10e0f7e91aabffd2），core 162f697b6、playerbots e0f7c0e0、raidtest ab1ce4e 对应的当前配置与路线；本轮不热重载路线或更换二进制。

- realm1–4：heroic-up-run-h5g，各一场。
- realm5–8：heroic-hos-run-h5g，各一场。
- Heroic / heroic5gear-n5talents-v2 / ilvl 200 / BotCheats="" / GearProfile=none / 全 bot 入口整本。
- 四场全部观察至终态，保留失败；不开额外补胜率场次。只将相同边界的历史单场作为历史对照，新批次独立列出。
- 每日 12:00 重置前若无法完成则单列重置污染，不作策略输赢；11:05–12:05 不开新场次。运行期间保持 caffeinate。
- 与只读萨满调用链调查并行；行为修复与路线改动只能用于 R1 后的新批次。

首轮 10:19:04 开场被启动器中断：Python capture_output 等待后台包装进程持有的管道，180 秒超时后工具清理了进程树；所有 world 端口消失。realm/run 为 1/2473、2/2468、3/2482、4/2485、5/2446、6/2473、7/2469、8/2474。均记为 excluded launcher interruption，终态已闭合，不能算作策略输赢。

修正为 start_new_session=True、stdin=DEVNULL、stdout/stderr 独立文件的启动器；同边界重开 R1b，不复用首轮分母。结果见本节下文；运行中占位 result 不计分。

R1b 40 份开场角色快照均 valid、effective_cheats=0，已归档至 evidence/2026-11-05/r1b-rosters/。新 run 为 realm1/2474、2/2469、3/2483、4/2486、5/2447、6/2474、7/2470、8/2475。8 个 world 的 CPU 合计约 304%，加四线程构建仍低于本机 15 核容量；读取到世界 tick 最近 500 次 p99 为 7 ms，不以构建慢推断 AI 饥饿。

新增观察（不干预在飞场次）：realm1/run2474 已在 10:35:05 自然中止，along81 坐标 (509.1,-345.0,110.2)，全员满血满资源；raidtest path 回 node97 的路径类型 0x0A=SHORTCUT|NOPATH。realm7/run2470 在 along128 等萨满吃喝，540 秒时萨满与全员均满血满资源，inspect action 显示没有吃喝动作；这是另一种门禁停滞，不能冒充附魔循环的复现。

**R1b 已全部闭合**（r1b-results.tsv）：UP 新四场 **2 kill / 1 wipe / 1 aborted**，HoS 新四场 **0 kill / 3 wipe / 1 aborted**。UP 2/2469、3/2483 通关；4/2486 伊米隆段团灭，1/2474 入口导航停滞。HoS 6/2474、8/2475 主要最后承伤来源27977（Krystallus），5/2447 末次实际怪物伤害27983（Tribunal），7/2470 为满资源吃喝门禁卡死。失败阶段已按事件复核，不能从较晚的 duration 结束窗口查空推断“没有承伤”。当前仍未证明上游合并无退化；新增两处卡死列 BACKLOG #25/#26，本轮不扩大成全副本策略重写。

版本边界核对：11-04 UP/HoS 各一场在 ws-sync1104 上，早于 DTK 共享层修复；本次 ws-sync1104b 的四场不能与旧一场合成五场。按本轮预声明及用户“各补四场”预算收尾，保留两个分母，不为凑“5场”而隐去版本差异或追加场次；已存在机制 blocker，不宣称基线验收通过。

## R2：交易中自身附魔的机制 smoke（预声明，排除通关 cohort）

检查了 CastSpell 两个 item-target 重载及调用方：主/副手附魔明确传入自己的装备，但现代码只要 GetTradeData 非空便 SetSpell 后返回 true，不调用 Spell::prepare。为他人交易物品预约附魔的行为不该套在自己装备上。

- 先以 e0f7c0e0 + 两处 DEBUG 日志构建 enchantdiag-1105，不改行为；日志输出 spell、物品 entry、是否本人所有、交易对象。
- 使用空闲 realm 的原版 AK 场景，在 route_start 后、首次火舌施法前，经现有 playerbots exec / do trade 向坦克发起正常交易。此场是受控机制诊断，始终不计整本通关率。
- 执行门槛：日志明确出现 spell=58790、own=true 的交易延迟分支，且没有对应真实施法；若抢不到时序，不推断根因，保留样本并改用自然复现证据。
- 修复候选仅收窄两处交易延迟条件：目标物品归自己时走正常施法；他人的交易物品保留原延迟行为。不调整策略优先级、装备、cheat 或资源。
- 修复后的同样 smoke 门槛：确认仍在交易且目标物品归自己，并产生真实火舌施法；随后再以未人工发起交易的完整场次做回归。
- 机制门槛达到后即可软停止该排除 smoke，不等待通关。交易若晚于首次附魔，不算成功复现；最多三次只用于抢开场时序的诊断候选，不从次数推效果。

**R2 复现已闭合**：诊断 binary SHA=133b225a…；realm1/run2475 首候选交易过晚，火舌实际施法 1 次，排除为时序未命中。第二候选 run2476/attempt1788429699，在准备/开场阶段周期性发送正常 do trade（空物品列表，建立交易但不交换物品）；连续 3 次日志 `spell=58790 item=37169 own=true trader=Hpbvcranfive` 进入延期分支，真实 58790 施法为 0。13.542 秒按门槛软停止，永久排除通关 cohort。日志、查询及断言结果见 r2b-enchant-trace.txt / r2b-result.json / r2-terminal.tsv。

修复候选已改两处 owner 判据，enchantfix-1105 SHA=5736039a…，-j4 目标构建与 C++ codestyle 均通过；临时日志改为在判定前记录交易/所有权。R3 同条件 smoke 已闭合，见下文。

**R3 验证通过**：realm1/run2477，同样的周期性正常 do trade 条件；日志记录 `spell=58790 item=37169 own=true` 仍在交易中，事件表出现 1863 ms 的真实 58790 施法（source=1095）。门槛闭合后软停止，不计整本成绩。`python3 evidence/2026-11-05/check_enchant_smokes.py` 已通过，验证修复前本人武器延期且无施法、修复后仍在交易而确有施法。

临时日志已删除，最终行为 diff 仅两个 owner 判据及原因注释。最终二进制 ak-stability-1105 SHA=45061ca63c71fff2751ebbd4ce0f1c5db1cfab17f9956498962e48e109027812，构建、codestyle、diff-check 通过；源码和路线指纹见 final-fingerprints.json。尚未提交或推送。

## R4：963 局部路线执行 smoke（预声明，排除整本 cohort）

- 复用既有 wait 条目，在 947→1122 的 11 个现有坡道节点上各设 ms=1 的一次性到达点，避免从塔达拉姆平台直接走暮光 hold。route 与 route-gen overrides 同步保存，不改全局移动算法。
- 仅在已结束 R1b 的 realm6/7/8 重载候选 AK 路线；在飞 UP/HoS 的路线和二进制不动。realm1 的 R3 已在启动时加载旧 AK 路线，不热重载。
- 使用原 ws-sync1104b，原装备/难度/cheat；3 个候选均为既有 heroic-ak-run-from-taldaram-boss-h5g 检查点（有清前段 fixture，永久排除完整副本口径）。
- 执行门槛：领队按日志经过各坡道到达点，越过 1122/1138 且不掉到 (518.4,-794.9,1.9) 孤岛；达到门槛即可软停止。boss 阶段失败而未到目标段只记未到达，不假称路径失败。
- 不从 3 场推出通关率效果；路线留用仍需后续至少 5 场入口完整回归。

R4 开场 run：realm6/2475、realm7/2471、realm8/2476。只读导航探针验证 10/10 相邻坡道段均为 type=0x01 完整路径（r4-path-probes.txt）；7/8 先走完全部 11 个到达点、以 5/5 存活越过 1138，并按门槛软停止。realm6 在目标段前恢复吃喝/复活后也通过，最终结果见下文。

生成器 overrides 另补回了既有 fcaf118f 的 375/385 下层集合点：运行路线此前已是 620.8,-1042.1,23.1，生成源却仍是旧上层点；只同步生成源，不改变本轮实际运行基线。

R4 三个候选均已实际走完全部 11 个坡道点、越过 1138，未掉孤岛，门槛闭合后软停止。第三场先发生战斗阵亡/恢复，然后也通过坡道；不能把这 3 场称为整本 3/3 通关。逐点日志见 r4-realm{6,7,8}-waypoints.txt。

## R5：最终组合的入口完整回归（预声明）

- 在 realm1/3/6/7/8 各一场 heroic-ak-run-h5g，共 **5 场**，不补满胜率或追加 16 场。
- 最终 binary ws-ak-stability-1105（45061ca6…）；行为为自身装备附魔 owner 判据修复，运行 AK 路线为 11 个局部坡道到达点。装备/天赋/难度/cheat 与原基线一致，无人工发起交易、无检查点清怪 fixture。
- 逐场观察到自然终态，保留早灭、卡死等所有失败。固定版本/路线，不热重载；若受到 12:00 每日重置影响则单列污染，不做策略判断。
- 验证重点为是否仍出现火舌动作空成功的跟随饥饿、进入目标段后是否仍掉 963 孤岛，以及完整流程有无新失败。5 场不能用于宣称统计显著提升，也不能把组合效果归给单个变量。
- UP/HoS 的 R1b 仍按原二进制分别收尾，不混入本批。

R5 于 10:55:50 同时开场，固定 realm/run：1/2478、3/2484、6/2476、7/2472、8/2477。25 份开场快照 valid、effective_cheats=0，同职责装备/天赋/技能/补给指纹完全一致，已归档。统计等待 finished_at，不把占位 aborted/0 当作失败。

11:24 已逐一核对：R5 五个入口完整候选全部实际走完 11 个坡道点并越过 1138，未重现原 963 孤岛掉落；日志为 r5-realm{1,3,6,7,8}-waypoints.txt。这里只闭合路径执行门槛，**不是五场整本通关结论**，仍须等待全部自然终态。

最终检查：core 与 playerbots 各自的 C++ codestyle 均通过，源码 diff-check 通过；clang-format 命令不可用（exit127，证据归档），新增行人工核对 120 列/无制表符/无尾随空白。未改 SQL 文件；未运行会自动 fetch origin master 的 SQL linter，遵守不自动同步上游边界。

### R5 的聊天阻塞观察

realm8 在 along1230 等法师，五人仍存活；世界 tick 从最高 97,450 ms 增长到 175,604 ms。11:32:59、11:37:00 两次独立 2 秒进程取样均显示世界主线程在 MapUpdater::wait，地图线程热点为 ChatReplyDo → GenerateReplyMessage → PlayerbotTextMgr::GetBotText（文本条目复制/分配）。机器接电、本轮 caffeinate 断言有效，其他 realm 正常推进；这不是足以排除场次的全机休眠证据。尚未证明队列无限增长或明确的触发消息，单列 BACKLOG #27，不在本批中禁用聊天或热修复。

随后 runner 自然记录 `route stalled at 1230 yd (tank at 497.3,-806.1,-24.2)`；11:42 附近只读 status 为 SERIALIZE_RESULT，必须等 finished_at 真正落库再计数，不能把 CombatEventBus ended 当作 run 已闭合。

日志 `dropped` 是 CombatEventBus::ShouldKeep 过滤掉非本 attempt 实体事件的计数，并非队列溢出或 SQL 丢失量；本 attempt bot 的 Spell/Damage 会被保留。不能从这个数字单独断言观测数据不完整。Playerbots.log 没有逐行时间戳且会继续记录终态后的空闲 AI，动作摘录只能表示本次专用进程的观察范围，不能与 attempt 内施法次数逐条强行对齐。

### R5 最终结果（全部自然终态）

| realm / run / attempt | 结果 | duration | 框架 deaths 字段 | 结束原因 |
|---|---|---:|---:|---|
| 1 / 2478 / 1788429701 | wipe | 1739.049 s | 5 | 暮光区，最后 route_progress along1278 |
| 3 / 2484 / 1788429707 | kill | 2714.797 s | 0 | boss state completion |
| 6 / 2476 / 1788429699 | kill | 2814.530 s | 1 | boss state completion |
| 7 / 2472 / 1788429695 | kill | 2996.560 s | 2 | boss state completion |
| 8 / 2477 / 1788429700 | aborted | 2243.808 s | 1 | route stalled at1230，伴随聊天长耗时 |

合计 **3/5 通关、1 wipe、1 aborted**，不能证明通关率提升或上游合并无回归。五场均从入口启动，无人工交易、检查点清怪、装备/难度/cheat 调整。全部通过 11 个坡道点，未重现原 963 孤岛；该执行门槛已闭合，整本稳定性未闭合。

realm1 最后一轮崩盘在 1709–1739 秒，最后 100 秒承伤包括 3 只 30111 Worshipper 共 80,506、30319 Darkcaster 30,382、30179 Apostle 30,111，以及元素单位。证据见 r5-realm1-failure.tsv；不能归为本轮已闭合的附魔预约或 963 掉层。deaths 列是框架捕获的不同角色计数，不是总死亡事件数（例如 realm1 实际记录 7 次死亡）。

realm8 最终于 **11:46:11** 自然完成结果序列化；未重启或人工补写其 attempt/run，未将它排除分母。耗时与 run finished_at 不能混为一谈。日志、两次栈采样和路线状态已经持久化；聊天热点仍是待独立复现的 blocker。

完成事件 flush 后复查，五场 source1095 的真实 58790 施法分别为 **1、2、2、2、2 次**，每场均有开场施法；专用进程动作日志中只见少量对应补附魔，未再见连续空成功循环。先前在运行中查询 realm8 只见 1 次，最终 flush 后为 2 次，不能以未 flush 的瞬时查询断言缺失。机制修复的直接因果证据仍来自 R2/R3 的受控 smoke。事件数见 r5-flametongue-casts.tsv；动作文件明确标注进程生命周期范围。

### 收尾与下一步

- 用户实施授权内完成目标 -j4 构建、两项修复和预声明回归；最终源码/二进制/路线指纹未变，未保留临时诊断日志。core/playerbots 的 C++ linter 与 diff-check 通过；clang-format 未安装，不声称运行通过。
- 八库未闭合 run 均为 0（final-unfinished-runs.tsv）；全部自然终态均早于 12:00。八个 worldserver 正常 server exit，随后只清理本轮 FIFO relay 与 caffeinate，MySQL 保留运行。没有为了收尾人工修改 R5 结果。
- 优先独立复现/修复 BACKLOG #27 的聊天回复耗时；再调查 #26 HoS 坐姿/恢复光环的假吃喝门禁和 #25 UP 入口无效路径。AK 暮光区失败仍须按正常拉怪、控制、站位继续分析，不放宽装备或开启 cheat。
- 工作树保留本轮两个 playerbots 文件和 route-gen override 改动，以及既有文档/脚本改动；未提交、推送、同步上游。恢复已测候选应核对 final-fingerprints.json 与两个 patch，而非只核对 HEAD。

关键入口：[终态明细](evidence/2026-11-05/r5-terminal.tsv)、[源码/二进制/路线指纹](evidence/2026-11-05/final-fingerprints.json)、[playerbots patch](evidence/2026-11-05/playerbots-final.patch)、[生成源 patch](evidence/2026-11-05/route-generator-final.patch)、[火舌施法记录](evidence/2026-11-05/r5-flametongue-casts.tsv)、[UP/HoS 终态](evidence/2026-11-05/r1b-results.tsv)、[最终 Git/进程/检查快照](evidence/2026-11-05/final-verification.json)。

### 后续工具补齐：clang-format

用户要求先安装 clang-format，已通过 Homebrew 安装稳定瓶装版 **23.1.3**，命令路径 `/opt/homebrew/bin/clang-format`。模块 CI 与 AGENTS.md 未固定版本。版本查询及读取模块 `.clang-format` 的标准输入格式化断言通过；本次未改写 C++，未编译或启动服务，也未补跑全文件格式检查。上文“clang-format 不可用”及对应历史证据仅描述此前回归时点。安装与验证记录见 [clang-format-installed.json](evidence/2026-11-05/clang-format-installed.json)。
