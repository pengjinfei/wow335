# DTK 英雄 along 300 卡死：只读因果分析

分析日期：2026-11-04。core HEAD 162f697b6，合并点 aab236b62；playerbots HEAD 727d3d0d，合并点 5a226c99。
二进制 ws-sync1104 标签沿用任务提供的信息，未重新构建、运行或核验二进制哈希。
除本报告外未写分析文件；未改源码、路线、SQL、配置，未重启或操作游戏。

## 结论

**直接卡死根因在 bot 的旧有选包逻辑，不是已证实的 core “Guardian 不再唤醒”回归。**

1. 真正反复回选的是 **item 8（从 0 开始）/ pack along 302 / spawn 127568 / Drakkari Guardian 26620**。
   队伍实际站在 node/hold 300 附近，所以日志 progress=300 并不表示选中的包 along=300。
2. 127568 是仍满足 IsAlive() 的场景尸体。其 spawn 固定 unit_flags=33555206（0x02000306），包括
   NOT_SELECTABLE、NON_ATTACKABLE、IMMUNE_TO_PC、IMMUNE_TO_NPC，另有 DISABLE_MOVE。
   它被加载在 map 的 spawn store 中，却被 IsValidAttackTarget 拒绝；不是“怪没加载出来”。
3. NextItem 在没有可攻击成员时，用“当前持有任意队员”当作“这个包已经拉过”的证据：
   `(_pullAttempts.count(i) || !_held.empty()) && AnySpawnAlive(item)`。
   对另一个正常包建立 hold 后，下次从路线开头扫描，就会倒回从未拉过的尸体 item 8。
4. Execute 能把队伍带回尸体包的 hold，却在队伍全部到齐后落入无 target 的普通包早返回，
   输出误导性的 `route cleared`。正常 StuckWithoutProgress 检查位于后面，无法兜底这个状态。
5. **引入这个选包分支的是本地 playerbots 提交 c29e3194（2026-10-13 17:53:47），不是本次上游合并。**
   指定四场历史 kill 在 10 月 5–8 日，早于该提交；历史成功与当前失败不是只差本次合并的受控对照。
   现有数据库中没有 10 月 13–14 日修改之后、11 月 4 日合并之前的 DTK 样本，不能隔离上游对触发时机/频率的影响。

**历史这几只假死 Guardian 没有“被谁唤醒并杀掉”的事件。四场 kill 中，它们都没有 engage/evade 或其他带该 spawn 来源的记录；
旧代码在 NearestLivingMember 返回空时跳过它们，队伍打的是旁边的活怪。**

## 场次核对：不是 5/5 都在 along 300 卡死

以 codex_ro 查询全部 8 个 characters 库，条件 scenario_key='heroic-dtk-run-h5g'、started_at>='2026-11-04'。
共找到以下 5 场；realm1–3 当天没有该场景。

| realm / 数据库 | run / attempt | 开始时间 | 结果、时长 | 实际结尾 |
| --- | --- | --- | --- | --- |
| 4 / acore_characters4 | 2482 / 1788429706 | 19:31:22 | wipe，326.588 秒 | 团灭；不能计作一次已证实的无 target 卡死 |
| 5 / acore_characters5 | 2444 / 1788429667 | 20:16:51 | aborted，695.723 秒 | route stalled at 300 |
| 6 / acore_characters6 | 2471 / 1788429694 | 20:16:54 | aborted，1237.798 秒 | route stalled at 662；后来回到了旧 hold |
| 7 / acore_characters7 | 2467 / 1788429690 | 20:16:57 | aborted，794.950 秒 | route stalled at 316 |
| 8 / acore_characters8 | 2472 / 1788429695 | 20:17:00 | aborted，786.751 秒 | route stalled at 316 |

四场 aborted 的最终坦克位置全部是 (-344.87,-629.65,11.01)。它们是同一回选/hold 形态，
但不能把位置、选中 item 的 along 和 progress 混为一谈。UpdateProgress 保留已达到的较大进度；
realm6 680.028 秒已记录 along=662、位置 (-420.0,-703.5,28.6)，末尾仍保留 662，身体却退回了 300 附近。

realm4：319.748 秒坦克被 127403 对应的 Belcher 杀死；326.117 秒盗贼死亡，
326.583 秒牧师被 127608 对应的 Tormentor 杀死后结束。首厅战斗没有清完，不能由此推导其后必然卡 item 8。

### 日志定位

日志没有时间戳，下列行号只用于顺序定位，不冒充精确 rel_ms：

- realm5：/tmp/codex-dtk/realm5-Playerbots.log:280576 为
  “Wretched Belcher walking off item=7 … pull”。这里 Belcher 是 clear= 的巡逻门禁对象，
  **item 7 自身是 Ghoul Tormentor 127608**，不是 Belcher 包。
  297874 行开始去 item 15 的 hold；298430 行起出现 28 条 route cleared progress=300。
- realm6：753542 行去 item 15；754742/757218 行明确“sending … hold point of item=8”；
  758044 行因移动失败临时前走到 node 336，之后确实通过首厅，到达 662；
  790169 行为 Novos 的 item 30 建立 hold，790535 行又出现去 item 8 的旧 hold。
  最后有 40 条 route cleared progress=662。
- realm7：302287 行去 item 15，302795 行发送队伍到 item 15；
  304191 行已改为 item 8，之后 40 条 route cleared progress=316。
- realm8：489900 行去 item 15，490361 行已改为 item 8，之后 43 条 route cleared progress=316。
- realm4 日志实际在 /tmp/codex-sync2/realm4-dtk-Playerbots.log，不能因 /tmp/codex-dtk 没有 realm4 文件而漏计。

realm6–8 的 item 8 选择有直接日志。realm5 的 item 编号由同一代码路径、相同旧 hold 和首个未清且不可攻击的
spawn 推定；现有 route cleared 日志本身没有打印 item/spawn，不能声称它单独直接记录了 item 8。

## 路线与程序状态

路线文件：modules/mod-playerbots/data/dungeon-routes/600-drak-tharon-keep.route。
node 不计入 item 编号。

| item | along | spawn | 类型 | hold |
| --- | ---: | --- | --- | --- |
| 7 | 301 | 127608 | Ghoul Tormentor | -345.3,-630.1,11.9 |
| 8 | 302 | 127568 | 场景尸体 Guardian | 同上 |
| 9 | 303 | 127560 | Flesheating Ghoul | 同上 |
| 10 | 304 | 127609 | Ghoul Tormentor | 同上 |
| 11 | 305 | 127583 | 场景尸体 Guardian | 同上 |
| 12 | 306 | 127404 | Wretched Belcher | 同上 |
| 13 | 307 | 127429 | Risen Drakkari Warrior | -357.5,-619.7,10.4 |
| 14 | 308 | 127439 | Risen Drakkari Soulmage | 同上 |
| 15 | 309 | 127607 | Ghoul Tormentor | 同上 |
| 16 | 310 | 127569 | 场景尸体 Guardian | 同上 |
| 17 | 311 | 127606 | Ghoul Tormentor | 同上 |
| 18 | 312 | 127559 | Flesheating Ghoul | 同上 |
| 19 | 313 | 127571 | 场景尸体 Guardian | 同上 |
| 20 | 314 | 127403 | Wretched Belcher | 同上 |
| 21 | 315 | 127567 | 场景尸体 Guardian | 同上 |

代码证据（均为 modules/mod-playerbots/src/Ai/Base/Actions/DungeonRunActions.cpp）：

- 1546 起：NextItem 每次从 items[0] 扫描；不以当前 progress 排除早先普通包，仅按 _startAlong、ItemOpen 等过滤。
- 1898 起：NearestLivingMember 检查 creature、IsAlive、bot->IsValidAttackTarget。
- 1931 起：AnySpawnAlive 只检查存在和 IsAlive，不检查攻击资格。
  因而若该分支返回 item，已经证明同一 spawn store 中有活体，不能归因于缺失对象。
- 1661：任意非空 _held 都能保住任意较早的 hold 包，不要求 _held 属于该 item，也不要求该 item 曾经可攻击或拉过。
- 1763 起：HoldGroupAt 给其他队员设置 stay 并填充 _held；这使另一个包的 hold 足以改变下一次 NextItem 的结果。
- 351 起：waitingForPack 用同一宽条件，将这种无 target item 带到它的 hold。
- 380：只有 HoldGroupAt 返回 false（队伍未齐）时会执行这里的看门狗。
  队伍齐后返回 true，代码继续走。
- 434–440：无 target 的普通包直接 return false，打印 route cleared。
- 715 起：常规 StuckWithoutProgress 在该早返回之后；“队伍齐、包活着但不可攻击”的状态没有等待上限。

因此 realm6 曾靠“队伍未齐”分支走出一次并不矛盾；后来新的 hold 再使 _held 非空，
老尸体又能被重新选中。这也解释了为何能走到 662，最后却退回第一个 hold。

## 历史事件对比：没有 Guardian 唤醒链

角色 GUID：1111 坦克、1112 牧师、1113 盗贼、1114 法师、1115 萨满。
下文秒数全部是各 attempt 的 rel_ms / 1000。spawn 来自事件 detail 的 origin:spawn_id，
不把不同实例恰好相同的 creature low GUID 当作跨场实体键。

### 接战顺序与触发者

| realm / attempt | 第一组真实怪 | 后续真实怪 | 127568 / 127583 / 127569 / 127571 |
| --- | --- | --- | --- |
| 1 / 1788429358，10-05 kill | 435.772：牧师束缚 127608；437.775：127609/127606/127560/127404 接牧师 | 482.438：127607 接坦克；482.752：127403 接坦克；484.435：127559 接坦克 | 全程无带这些 spawn 来源的事件 |
| 1 / 1788429408，10-05 kill | 364.218：牧师束缚 127608；366.228：127609/127606/127560/127404 接牧师 | 369.046：127607 接盗贼；371.046：127439/127559 接盗贼；443.577：127403 接坦克 | 同上 |
| 1 / 1788429458，10-06 kill | 241.770：牧师束缚 127608；243.769：127439/127609/127606/127560 接牧师 | 260.748：127404 接火元素；262.750：127607 接火元素；325.462：127559 接坦克；325.543：127403 接坦克 | 同上 |
| 1 / 1788429603，10-08 kill | 295.887：127404 接萨满；297.895：127608/127560 接萨满 | 332.883：127609 接坦克；334.883：127439/127606 接坦克；335.947：127607 接盗贼；337.943：127559 接盗贼；439.994：127403 接坦克 | 同上 |
| 5 / 1788429667 | 242.142：牧师束缚 127608；244.150：127439/127609/127606/127560 接牧师 | 252.949：127403 接坦克；255.957：127404 接坦克；127607/127559 没有 engage | 同上 |
| 6 / 1788429694 | 212.008：127608 接牧师，212.009 记录成功束缚；214.010：127403/127439/127609/127606/127560 接牧师 | 222.116：127404 接坦克；390.265：127607/127559 接坦克，说明本场通过了首厅 | 同上 |
| 7 / 1788429690 | 244.161：牧师束缚 127608；246.170：127609/127606/127560 接牧师 | 254.623：127404 接坦克；273.658：127439/127403 接牧师；127607/127559 没有 engage | 同上 |
| 8 / 1788429695 | 241.436：牧师束缚 127608；243.448：127609/127606/127560 接牧师 | 252.195：127403 接坦克；255.193：127439/127404 接坦克；127607/127559 没有 engage | 同上 |

“束缚”是 spell 10955、miss=0，并与对应 engage 同时或相差 1 ms：
历史第一场事件 179014081/179014082；本批 realm5 188719665/188719666；
realm6 190005470/190005471；realm7 189945099/189945100；realm8 189903318/189903319。
这是活 Tormentor 的控制开战，不是对旁边 Guardian 的复活或唤醒。

realm5 后续两只 Belcher 的 engage 事件为 188720045、188720200；
realm6 真正跨过首厅时 127607/127559 的 engage 为 190009821/190009822。
这些事件在怪物名称、spawn 和时序上都能区分尸体与活怪。

### 击杀顺序的可观测边界

**现存 raidtest_events 不能直接给出这些普通小怪的精确 death 顺序。**
CombatEventBus.cpp:201–213 的 ShouldKeep 对 Death 只保留 attempt 的成员/boss/显式 observed 实体；
路线自由小怪未加入该集合。OnUnitDeath 虽产生事件，也会被此过滤器丢掉。
所以“没有 Guardian death”单独不能证明它没死；本报告结合无 engage/evade、固定标记和无唤醒机制作判断，
不把缺失的 death 事件伪造出来。

下面给可复算的“最后一次玩家伤害”顺序，作为战斗清理顺序代理，**不是精确死亡时刻或最终击杀者**
（宠物可能补最后一击）。每格为 spawn@秒；箭头按该代理时间排序。

| 历史 kill / 本批 | 第一批及后续真实怪的最后玩家伤害顺序 |
| --- | --- |
| 1 / 1788429358 | 127608@454.190 → 127560@458.550 → 127609@462.686 → 127606@463.553 → 127404@470.406 → 127559@501.175 → 127607@512.466 → 127403@523.890 |
| 1 / 1788429408 | 127608@382.414 → 127607@389.114 → 127560@390.468 → 127609@391.472 → 127606@393.950 → 127404@396.312 → 127559@396.904 → 127439@404.365 → 127403@463.573 |
| 1 / 1788429458 | 127608@255.819 → 127560@262.644 → 127606@264.816 → 127439@265.642 → 127609@270.377 → 127607@279.357 → 127404@282.790 → 127559@348.926 → 127403@351.272 |
| 1 / 1788429603 | 127608@316.550 → 127560@319.340 → 127404@324.327 → 127609@346.868 → 127606@355.511 → 127559@356.549 → 127607@360.891 → 127439@361.431 → 127403@460.480 |
| 5 / 1788429667 | 127560@258.602 → 127609@265.496 → 127606@266.713 → 127439@269.978 → 127403@299.354 → 127404@321.656 → 127608@328.798；没有进入 127607/127559 的战斗 |
| 6 / 1788429694 | 127560@231.048 → 127609@237.282 → 127606@243.550 → 127439@244.986 → 127403@250.775 → 127404@255.836 → 127608@267.015 → 127607@409.213 → 127559@409.879 |
| 7 / 1788429690 | 127560@261.913 → 127609@265.140 → 127606@271.289 → 127404@279.019 → 127403@297.873 → 127439@300.824 → 127608@310.958 |
| 8 / 1788429695 | 127560@256.858 → 127609@259.293 → 127606@261.541 → 127403@279.799 → 127439@282.744 → 127404@288.833 → 127608@301.773 |

例如 realm5 最后对 127608 的玩家伤害是事件 188723419，
rel_ms=328798、source=1113、target creature low=152、spell=57970、value=687。
历史第一场对应最后伤害为 179014980（454190 ms、萨满 spell 60043）；
历史接着打的 127607 最后玩家伤害是 179017040（512466 ms）。
两者之间没有任何 127568/127583 的接战链。

## world DB 与 DBC：两种光环到底做什么

所有实时 SQL 使用 codex_ro@localhost。SHOW GRANTS 仅有 acore_characters 系列及 acore_world 的 SELECT。
查询 creature、creature_addon、creature_template、creature_template_addon、smart_scripts、
conditions、creature_formations、waypoint_data、spell_dbc、spell_script_names、spell_linked_spell。

### 固定 spawn 配置

127568、127583、127569、127571、127567 均为：

- entry=26620，spawnMask=3，unit_flags=33555206，dynamicflags=0，spawn ScriptName 为空。
- creature_addon：bytes1=7、bytes2=1、auras='31261 49852'，path_id=0。
- 33555206 = 0x02000000 NOT_SELECTABLE + 0x00000200 IMMUNE_TO_NPC +
  0x00000100 IMMUNE_TO_PC + 0x00000004 DISABLE_MOVE + 0x00000002 NON_ATTACKABLE。
- bytes1 的低字节 7 是 UNIT_STAND_STATE_DEAD；它是站姿，不等于服务端 DeathState 已死。
- normal 模板 26620 和 heroic 模板 31339 的 unit_flags 都为 0、unit_flags2=2048；
  **不能只查模板就认定它们可攻击**。ObjectMgr::ChooseCreatureFlags（ObjectMgr.cpp:1659）会用非零
  spawn unit_flags 覆盖模板；Creature::UpdateEntry（Creature.cpp:603 起）将它写到单位上。

NearestLivingMember 用无 bySpell 的 IsValidAttackTarget。
Unit.cpp:10555 附近先因 NOT_SELECTABLE 返回 false；后面的标记检查也会因 NON_ATTACKABLE/IMMUNE_TO_PC 拒绝。
因此即使单独移掉假死光环或改变站姿，这些 spawn 仍不可攻击。假死不是唯一也不是最直接的拒绝条件。

### DBC 解码

实时 spell_dbc 对 31261、49852、49853、16345 均无覆盖行，使用本机
../data/world/dbc/Spell.dbc 的记录。按 DBCStructure.h 的字段偏移读取 WDBC，
共 49839 条、234 字段、每条 936 字节。

| spell | DBC 名称与关键效果 | 说明 |
| --- | --- | --- |
| 31261 | Permanent Feign Death (Root)；effect[0/1]=6/6（APPLY_AURA），aura[0/1]=4/26（DUMMY/ROOT）；DurationIndex=21 | 永久假死外观及定身；DB 绑定 spell_gen_feign_death_all_flags |
| 49852 | Bloody Explosion；effect[0]=6，aura[0]=23（PERIODIC_TRIGGER_SPELL），amplitude[0]=1000 ms，trigger=49853，target=SELF，DurationIndex=21 | 每秒触发一次自身 Bloody Explosion，不是定时苏醒 |
| 49853 | Bloody Explosion；effect[0]=3（DUMMY），target=SELF，SpellVisual[0]=121 | 无专用脚本/关联唤醒配置；此处是视觉 dummy，不是复活、移除光环或解除攻击标记 |
| 16345 | Disease Cloud；周期触发 16346，周期 3000 ms | Belcher 的疾病云，与 Guardian 唤醒无关 |

31261 的 AuraScript 位于 src/server/scripts/Spells/spell_generic.cpp:1928：
应用时设置 UNIT_DYNFLAG_DEAD、UNIT_FLAG2_FEIGN_DEATH、PREVENT_EMOTES，并将生物设为 REACT_PASSIVE；
移除时才撤回这些外观标记并恢复 react state。它不负责自动检测玩家靠近并移除自己。

Guardian 的 SmartAI 只有 In Combat Hamstring 9080 与 Victim Casting Shield Bash 11972。
没有 OOC LoS、受到攻击、同伴进战或移除 31261 的事件；也没有这些 spawn 的负 entryorguid 覆盖、
对应 actionlist、formation 或相关 conditions。全库 Remove Aura 31261 命中的
Withered Corpse、Arcatraz Sentinel、Melgromm 与本段无关。
spell_linked_spell 中只有 37493→31261 的既有 Feign Death 关联，无这几只尸体的唤醒链。
DTK C++ instance 脚本也没有为这些 spawn 实现唤醒。

127403/127404 确实是活的巡逻 Belcher：addon path=1274030/1274040，分别 20/13 个 waypoint，
bytes1=0、aura=16345；本批都有真实 engage 与伤害。它们不是造成 item 8 无 target 的那个单位。

## 上游因果筛查

执行 git log aab236b62^1..aab236b62^2，确认为 478 提交；
模块对应范围为 112 提交。对实际合并结果也执行 parent1→merge diff，
避免把上游分支上已有、但合并时未生效的变化当作当前代码。

| 检查项 / 提交 | 发现与因果判断 |
| --- | --- |
| DTK C++ 脚本、creature_addon/bytes1、假死注册与处理 | 合并没有改本段脚本、addon 加载机制或 31261 处理。假死 AuraScript 可追溯到 ce40ed627（2023，#15496），已在合并第一父中 |
| _IsValidAttackTarget | 对本例关键的可选中、NON_ATTACKABLE、IsImmuneToPC 检查未改变；合并中的相关改动是 PvP area 判断提取，bot 此处 bySpell=null、目标非玩家，不会命中 |
| 982504980，#28073 | 区域法术 PvP 检查；不解释无 spell 的玩家攻击 NPC 校验 |
| 24df41b02，#26152 | WorldObject/GO 施法迁移，含隐形 GO 反向侦测、无 caster GUID aura 等变化；此处是 Player 对 Creature 的校验，两个 addon aura 是 Creature 自施法，没有发现能让本例由 true 变 false 的路径 |
| 746a29884，#27391 | SmartAI 施法移动/射程处理；没有给 Guardian 增删唤醒事件，也没有改变其固定不可攻击标记 |
| 68dfded67，#27916 | Drakkari Oracle 的施法追逐配置；是不同 entry，不是 DTK Guardian |
| 081e3b1ad，#27786；5c87f702f，#27721 | 法术免疫计数移除及 BYPASS_MECHANIC_IMMUNITY；不绕过 NOT_SELECTABLE/NON_ATTACKABLE/IMMUNE_TO_PC 的普通目标资格 |
| ec218ca8f，#27390；72ac3d9cf，#26901 | leash 更新及分摊伤害接战；不为这些无触发脚本的尸体提供唤醒机制 |
| bfd4d25fb，#27738；33f5b8a46，#27766 | formation evade/respawn；这几个尸体不在 creature_formations 的成员中，不能解释本例 |

git diff --name-only aab236b62^1 aab236b62 -- data/sql 共 190 文件。
逐个新增/删除行匹配相关 entry/spawn/spell 后：

- 2026_09_24_02.sql 涉及 26620/26621 及英雄 entry 的金钱掉落；没有改攻击标记、AI 或 addon。
- 2026_10_01_04.sql 的相关数字出现在韩语文本/物品本地化数据，不是本段行为。
- 2026_09_24_06.sql 用到 31261，但对象是 Melgromm Highmountain。
- 2026_10_16_08.sql 的 31261 属于其他场景的 @CGUID，非 DTK 这几个 spawn。
- 未发现相关 Guardian/Tormentor/Belcher 的 smart_scripts、conditions、auras、
  creature unit_flags 或 DTK instance 行为在这批 SQL 中改变。base 这几张相关表也没有合并差异。

模块 parent1→merge 的 DTK route 无差异，DungeonRunActions.cpp 仅把 Pull 的
sPlayerbotAIConfig.reactDelay 改名为 ReactDelay；本报告定位的逻辑在合并两侧相同。

### 能定位的真正引入提交

git blame 将 NextItem:1661 及 waitingForPack 处理定位到本地 **c29e3194f4f2173aa033339b3f0ef8645681d5b2**，
标题为 “fix(dungeon-run): a hold the group never reaches, a pulled pack, a boss never attackable”。
git merge-base --is-ancestor 确认它已在 5a226c99^1 中；不是本次 112 提交上游输入。

它针对 AK 暂时不可攻击的已拉包加入等待，但把 !_held.empty() 当作跨包条件，
并未让“队伍已齐”的等待分支到达看门狗。c29e3194 的第一父在 !nearest 时没有这条普通 hold 包返回，
而是继续扫描，恰好能跳过 DTK 场景尸体。

因此没有依据为了本例回滚某个 core 上游提交或改全局攻击资格。
**尚不能排除上游其他变化改变开战/hold 时序；只是直接死锁不需要这种假设就能解释，且“旧样本曾唤醒尸体”的前提不成立。**

## 最小修法建议（未实施）

### 优先：bot 侧修正同一缺陷

1. 等待已拉包只认该 item 的实际拉取/激活记录，去掉“持有任意队员”这个跨包依据。
   同时修改 NextItem 与 Execute 的 waitingForPack，避免二者状态定义不一致。
   现有 _pullAttempts 可作为最小起点；如果确需保留“尚未 Pull，但刚选中时短暂失去目标”的等待，
   也应记录具体 item 的激活状态，不能借用全局 _held 或仅凭共用 hold 坐标推断。
2. 对被选中的合法 waitingForPack，在无 target 早返回之前执行有上限的等待/已有看门狗处理。
   队伍齐不应使看门狗消失；真正清空路线与“包还活着但不可打”也应输出不同日志。

第一项直接阻止未拉过的永久尸体回选；第二项修掉同一机制对真正 evade/暂不可攻击已拉包的无限等待。
只改 route cleared 的日志或只去掉早返回不够；也不应在 AnySpawnAlive 中简单调用 IsValidAttackTarget，
那会破坏它原本保留暂不可攻击已拉包的用途。

### 最小内容缓解：路线排除尸体

如果先做范围更小的 DTK 修复，可将纯尸体单体包 **302、305、310、313、315**
（127568、127583、127569、127571、127567）标为 side=1 或从路线中删除。
保持 301/303/304/306/307/308/309/311/312/314 等真实怪和 hold/pull/clear 设置。
仅跳过 302 会把问题顺延到 305；只改 hold 距离或让坦克靠近尸体没有已知唤醒机制支持。

这五个是本路线含 hold、会命中本次分支的纯尸体包；混合包 360 中的 127570/127584
也属于尸体，但不能为此跳过同包的活 Ghoul/Tormentor。
入口 127436/127437、127596 虽有初始免疫/不可攻击配置，却属于 Scourge Reanimator 的明确脚本事件，
不应使用“删掉所有带免疫标记的怪”的通用过滤器。

路线缓解可以直接消除本场景的错误成员数据，但不能修复通用等待分支的无看门狗缺陷。

### 不建议：core 改动或补“唤醒”数据

没有证据表明这些尸体应被玩家靠近、AOE 或同伴接战唤醒。
强制移除 31261、改全局 IsValidAttackTarget、清 spawn 免疫标记或给它们新造 SmartAI，
都会改变既有内容语义，且不解决跨包 _held 判断本身。

## 验证建议与此次已做检查

此次只读验证：

- MySQL：CURRENT_USER、SHOW GRANTS、SHOW COLUMNS、SELECT；查全 8 库当天场次及四个历史 kill；
  按 (realm, attempt, spawn_id) 对齐 engage/evade、spell、damage、route_progress 和位置。
- 事件数据没有自由小怪 death 记录，已核对 CombatEventBus 的过滤条件，明确使用末次玩家伤害代理，不虚报死亡顺序。
- Git：478/112 提交范围、相关路径/关键字历史、实际合并 diff、SQL 190 文件差异、git blame 与祖先关系。
- world DB：固定 spawn 标记、normal/heroic 模板、SmartAI/脚本覆盖、关联条件、formation、
  addon/waypoint、spell_dbc/script_names/linked_spell。
- DBC：读取本机二进制字段，确认 31261 是 dummy+root，49852 每秒自施 49853 dummy。
- 复查全部给定日志与 realm4 的另存日志；未修改仓库中原有未跟踪 sync.sh、sync.since。

修复后的最小验证（本次未执行）：

1. 同装备用同一 DTK 场景重跑，必须跨过 301–315，正常进入 Trollgore/Novos 后续流程；
   在其他 hold 建立后也不得回选未激活的 corpse item。realm6 已经证明“偶尔走出首厅”不足以算修复。
2. 确认这些场景尸体仍保持其原本外观/免疫，正常活 Guardian 和入口 Reanimator 脚本不受影响。
3. 对一个真正已经拉过、随后 evade 或暂不可攻击的 hold 包，检查仍会有限等待，
   队伍齐后看门狗照常推进，恢复可攻击后继续拉取；清掉后不会守空包。
4. 若仍要回答“上游为何使触发更频繁”，需在相同 c29e3194 之后模块代码和同一 DB/路线下，
   对比合并前后 core；现存四场 10 月上旬 kill 无法替代该对照。

未编译、未运行测试、未重启、未进行上述游戏验证，符合只读限制。
当前缺口是自由小怪精确死亡/光环状态的历史采样，以及本地 10 月中旬变更之后的合并前 DTK 对照；
这不阻碍定位 item 8 的跨包回选与无限等待，但限制了对“合并导致失败频率变化”的归因。

