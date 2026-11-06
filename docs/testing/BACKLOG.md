# 后续优化项（跨 boss 待办索引）

更新：2026-09-26。这里只登记**已识别、尚未排期**的后续工作：每项一句问题、证据入口和建议方向。
实验叙事与样本仍写在对应 encounter README；项目被排期后，把设计写成独立设计文档或写进 encounter README 的“下一步”，并在此标为「已排期」或删除。

## 条目格式

| 字段 | 内容 |
|---|---|
| 层 | `bot`（mod-playerbots 行为）/ `框架`（mod-raidtest 编排）/ `场景`（conf、准备点） |
| 状态 | 待设计 / 已排期 / 已完成（完成后保留一行结论与提交） |
| 证据 | 触发它的 run 与 encounter README 链接 |

## 开放项总览（2026-09-26 收尾，新对话从这里挑）

口径：ilvl 200 档 `-h5g` 场景，每项先跑 5 场基线再改（memory「共享层收益不跨 boss 通用」）。规模：S=改一处、M=新 action/trigger 或框架键、L=多阶段/新行为体系。

| 建议顺序 | # | 项 | 层 | 现状 | 建议第一步 | 规模 |
|---|---|---|---|---|---|---|
| ✓ | 12 | 无 master 队伍阵亡后立即释放灵魂 | bot | **已合入**（playerbots `ce22678c`，2026-09-27） | 自然前置阵亡出现时核对 recovery_wait 走通 | — |
| ◐ | 14 | Skadi 推进节奏 | bot/框架 | 逐只拉怪 + **躲冰霜吐息已合入**，2/5（一场 1%）；吐息伤害 4–15 万 → 1.7–3.5 万 | 地面阶段旋风斩承伤；走廊刷怪耗死（Grauf 没打下来） | M |
| ✓ | 15 | Svala 献祭 | 核心+bot | **核心按 TC 对齐已合入**（Ritual Strike 落在祭坛）；bot 远程打 Channeler 无效未合入 | 关闭 | — |
| ✓ | 19 | Garfrost 永冻叠层 | 核心+bot | **核心按视线对齐 + 坦克 8 层绕岩石，已合入：0/5 → 4/5** | — | — |
| ✓ | 20 | Eregos 龙战 | bot | **已合入**（playerbots `d1181635`）：躲 Planar Anomaly 后 0/5 → 2/5 | 剩余团灭在 20–30%（雏龙+Arcane Barrage，输出/承伤） | M |
| ◐ | 23 | Falric / Marwyn / 巫妖王逃亡 | bot+框架 | 逃亡已建、**已合入**，0/5（3 次到第 4 面墙）；“英勇留到第 4 面墙”为负未合入；Falric 3/18；Marwyn 未建 | 第 4 面墙的输出/生存；英勇要留在前两面墙 | L |
| ✓ | 21 | 大勇士骑乘阶段 | bot+框架 | **完整遭遇 2/5，已合入** | 补样本；看团灭场的骑乘阶段承伤 | L |
| — | 22 | 单 boss 爆发技能不放 | bot（共享层） | 实验分支 `exp/boost-on-boss`：生效但不涨击杀；**木桩测不出**：木桩是 rank 3（世界 boss，×20），原逻辑 `balance` 本来就 ≤50% 会放爆发；之前记的“贼 +6%”是噪声（刺杀贼的爆发是战斗天赋技能，改动不影响他）。团本 boss 同理本来就会放，改动只影响 5 人本 boss | 决定是否作为正确打法合入；合入要全量回归 | S+回归 |
| — | 16/17 | Bronjahm 4/5、Devourer 3/5 | bot | 已改善 | 需要时补样本、看剩余团灭 | S |
| — | 8 | 全场景默认 MasterlessAvoidAoe | 基线决策 | 逐 boss 决定 | 待用户决策 | — |
| — | 3/4/6 | Sjonnir 续链、软泥阶段、Tribunal normal5 | 框架/观测/bot | 低优先 | — | M–L |

### 待用户确认（2026-09-27 第二轮后）

1. **#23 逃亡**：用户问过差距后，结论是装备档位（进本要求 ilvl 219，测试 200）为主，按能力边缘记账；“牧师束缚一只憎恶”是唯一值得试的 bot 杠杆，等用户决定。
3. ~~#22 爆发技能对 boss 生效~~：用户 2026-09-28 同意，已合入 playerbots `73c33b43`。
4. 旧项不变：#8 维持逐 boss 决定。
5. ~~**纳克萨玛斯 10 人格拉斯**~~（已做：两坦轮换 4/5，`633f2949`）（2026-09-28 跳过）：双坦阵容没人拉僵尸，需重写坦克分工（方案 A）或加第三个坦克（方案 B），见 [记录](bosses/naxx10-gluth/README.md)。
6. ~~**纳克萨玛斯 10 人塔迪乌斯**~~（已做：5/5，`24f94443`）（2026-09-28 跳过）：宠物阶段需要远程等坦克、坦克先贴近、两宠同步击杀，之后还有极性阶段，见 [记录](bosses/naxx10-thaddius/README.md)。
7. ~~**纳克萨玛斯 10 人迈克斯纳**（2026-09-28 跳过）~~ 2026-09-29 已解决 5/5（`1c2bf120`、`ffdd3da3`）。原记录：坏死毒液驱散覆盖、被缠者仇恨导致 boss 回血，见 [记录](bosses/naxx10-maexxna/README.md)；实验分支 `exp/maexxna-cure-webwrap`。
8. ~~**纳克萨玛斯 10 人天启四骑士**（2026-09-28 跳过）~~ 2026-09-29 已解决 5/5（B+A 方案，阵容换恢复德）。原记录：开怪后 boss 无目标不走位；近战侧印记换坦需重设计，见 [记录](bosses/naxx10-horsemen/README.md)。
9. ~~**纳克萨玛斯 10 人萨菲隆**~~（已做：5/5）（2026-09-28 跳过）：空中阶段躲冰块、顺劈站位、冰霜光环，见 [记录](bosses/naxx10-sapphiron/README.md)。

## 待办

### 1. 克里克希尔前置阶段中止（框架，主因已修 2026-09-25）

- **结论**：主因不是站位，而是框架在 boss 自己派下一组时抢拉另一组，两组同打队伍（击杀场几乎无重叠，中止场 5–21 个 5 秒桶重叠；阵亡都在门口）。raidtest `4790175` 的 `PrerequisiteRepullDelaySeconds=20` 后 10/12 kill（原 15/30）。原“坦克拉回门口”方向作废。
- **剩余**：全员脱战时 boss 自身 evade 带下三组（950/956），原因待 `creature_engage` 复现后定位；Silthik 被派出后不过来时门禁多等至超时（956）；近战（盗贼）冲出去迎击派来的组、路过未清组 18 码内把它拉上（977）。补跑后合计 **17/20 启动 kill**。
- **证据**：[克里克希尔 README](bosses/heroic-an-krikthir/README.md)「前置阶段根因：两组同时打队伍」。

### 2. 召唤物作为前置（框架，已完成 2026-09-24）

- **结论**：德拉克瑞巨像此前已由 `EngageTrigger=summon` 解决（隔离 5/5），本条原写法有误。哈多诺克斯由 raidtest `125ccc2`（`SummonTriggerRadius` + `EngageConfirmBossState`）解除阻断，完整遭遇原生链路全部复现；ilvl 200 档基线 0/5（最好 20%），剩余问题转为第 7 条。
- **证据**：[哈多诺克斯](bosses/heroic-an-hadronox/README.md)「完整遭遇形态」。

### 3. 脚本事件后续阶段 EventFollowup（框架 + bot，待设计）

- **问题**：Tribunal DONE 后同实例续打 Sjonnir 需要多阶段场景（第二次真实 gossip、`BRANN_DOOR=DONE` 门控、重绑 followup boss），且 playerbots 没有事件后自主前往 Sjonnir 的路线；raidtest 不可代移。当前 Sjonnir 只有隔离 5/5。
- **证据**：[Sjonnir README](bosses/heroic-hos-sjonnir/README.md)「最小多阶段设计」。

### 4. Sjonnir 50% 软泥阶段未入库（观测，待查）

- **问题**：隔离基线 5 场均无 Iron Sludge 27981 事件；未确认是高 DPS 跳过阶段还是软泥不造成伤害而未被记录。
- **证据**：[Sjonnir README](bosses/heroic-hos-sjonnir/README.md)「2026-09-24 隔离 boss 战基线」。

### 5. run 行已建但 orchestrator 未启动（框架，已完成 2026-09-24）

- **结论**：run id 读回竞态——`InsertThenSelectId` 异步 INSERT 后「队列排空」即 SELECT 同场景最新行，读到上一 run 的 id；新 run 的 attempt/结果写进上一 run，新行永不收尾（run859、run892）。raidtest `fbd6bd9` 改为 `DirectExecute` 后读回，已验证 run893 id 一致。历史错挂：attempt 1788428082→run859、1788428115→run892。

### 6. Tribunal normal5 档的剩余杠杆（bot，待设计，低优先）

- **问题**：normal5（ilvl≈183）下 Holy Shield、r35 远程补视线均中间量达标但 0/5；约 200 秒叠波崩溃由总输出/生存总量决定。ilvl 200 档已 5/10。
- **方向**：若仍需 normal5 口径，只考虑能明显提高全队总输出或总治疗的组合改动，并单独记 cohort。
- **证据**：[Tribunal README](bosses/heroic-hos-tribunal/README.md)。

### 7. 哈多诺克斯：离开酸液云 / 被蛛网猛拉后拉开（已完成 2026-09-25）

- **问题**：完整形态 ilvl 200 档 0/5（boss 最低 20–95%），隔离形态 normal5 0/5；每场酸液云 59419 与蛛网猛拉 59420 各 6–13 次，阵亡者多死在原地。AN 策略对她没有任何节点。
- **方向**：先量化每次酸液云落点与受伤 bot 的停留时间、蛛网猛拉后远程被拉入近身的比例，再分别加「离开酸液云」「猛拉后回到远程距离」两个单变量。
- **进展 2026-09-24**：根因是全 bot 队伍没有启用标准 `avoid aoe`（见第 8 条）；`MasterlessAvoidAoe=1` 后 1/5，时限 900 秒 1/5，再加粉碎者阶段法师群攻归零（playerbots `e955cc80`）2/5。剩余失败都在 300 秒后的 boss 阶段；蛛网猛拉伤害仅 2.4%，不再是优先项。
- **结论 2026-09-25**：真正根因是克里克希尔节点在哈多诺克斯平台上劫持 DPS（盗贼 30/31 场零输出）；限定作用域后 5/5、0 死（playerbots `b42f27d1`）。
- **证据**：[哈多诺克斯 README](bosses/heroic-an-hadronox/README.md)。

### 8. 全部场景是否启用 MasterlessAvoidAoe（框架/基线，待决策）

- **2026-09-25 数据点**：阿努巴拉克开启后 4/5 有效样本，对基线 5/5，无收益；哈多诺克斯开启后明显改善。结论仍是逐 boss 决定。

- **问题**：mod-playerbots 只给有真人 master 的 bot 默认加 `avoid aoe`；raidtest 所有历史样本都在没有通用躲 AoE 的条件下测得。哈多诺克斯开启后酸液云承伤明显下降并拿到首杀。
- **方向**：真人带队时这是默认策略，按“正常规则、真人同等配置”应逐场景开启，但会改变每个场景的基线。建议先在仍不稳定、且有地面持续 AoE 的 boss 上开启并重跑，再决定是否作为全局默认；已稳定的 boss 抽查确认无回归。
- **证据**：raidtest `MasterlessAvoidAoe`（见哈多诺克斯 README「第 7 条：酸液云」）。

### 9. 伤害事件缺技能 id（观测，已完成 2026-09-24）

- **结论**：raidtest 在 `ModifyPeriodicDamageAurasTick` / `ModifySpellDamageTaken` / `ModifyMeleeDamage` 记 (攻击者, 受害者) 法术提示，`OnDamage` 取用写入 `spell_id`（近战 0，50 ms 过期，表封顶 4096）；哈多诺克斯 59419/59417/59420 已正确入库。

### 10. 副本内相邻 boss 的节点作用域审计（bot，已完成 2026-09-25）

- **结论**：审计 `Ai/Dungeon/*` 中所有按 `possible targets no los`（100 码、无视线/楼层）或大半径 `FindNearestCreature` 判定存在的 trigger/multiplier。仅 AN 克里克希尔两处会跨房间生效（已修 `b42f27d1`）；其余均由 `find target`（只查 bot 自身仇恨列表，即已交战单位）先门控（AK Nadox/Jedoga、HoL Bjarngrim 等）、只影响该 boss 专用动作（FoS Bronjahm）、或半径内不可能有别的 boss（AN 阿努巴拉克 200 码，最近的其他 boss 约 600 码）。克里克希尔自身回归检查无回归（boss 战 3/3，盗贼输出持平）。

### 11. boss 半血复位被记成 aborted（框架口径，已完成 2026-09-25）

- **结论**：raidtest `0abf76b`：无人死亡、boss 脱战的结局里，boss 本 attempt 掉过血且此刻 evade（或已回满血）→ **Wipe**，notes `encounter reset mid-fight (no deaths)`；从未掉血（开怪没落地）仍 aborted；掉过血但未 evade、未满血（如血量读 0 的死亡判定竞态，莫拉比 run640/665）仍 aborted 待人工核对。验证 run1000–1007：run1004 于 17% 复位记为 wipe，其余 7 场 kill。
- **历史回查**（旧口径下 `boss lost combat state` 且 boss 掉过血）：阿努巴拉克 h5g 5 次、h5g-aoe 2 次、n5 4 次（n5 共 286 条记录，击杀率几乎不变）；莫拉比 2 次为血量 0（不属此类）；naxx 早期 run2–36 共 28 次属框架初期开怪问题，不在现行台账。数据库原始行不改，重算只写进文档。
- **证据**：[阿努巴拉克 README](bosses/heroic-an-anubarak/README.md)「“卡住中止”的真相」及其后一节。

### 12. 前置阵亡改为等队友复活（**已完成 2026-09-27**，playerbots `ce22678c`）

- **改动**：`AutoReleaseSpiritAction` 在副本里、无真人 master 时，只要同图还有存活且会复活技能（牧师 Resurrection / 圣骑 Redemption / 萨满 Ancestral Spirit / 德鲁伊 Revive、Rebirth，按技能链查）的队友就不释放；全队无复活者或死满 5 分钟才释放。日志 `holds release` / `releases:`。
- **验证**：Tribunal h5g run1391–1395 共 **3/5**（上一 cohort 3/5，无回退）；4 次阵亡都打出 `holds release`，死者原地躺着。5 场里没有出现前置阵亡，恢复阶段的 `recovery_wait:dead → 牧师复活` 链路**尚未被自然触发**，下次出现时核对。raidtest 没有杀 bot 的控制台命令，确定性 smoke 未做。

#### 原记录

- **改动**：raidtest `3c26d3d`：恢复阶段遇到本场有死亡记录的成员时记 `recovery_wait:dead` 并等最多 180 秒让 bot 自己复活；超时记 `casualty not revived during recovery`。无死亡记录的死者直接判 `scene_invalid`（`73cc994`）。框架不代为复活。
- **首次触发（Tribunal run1084）**：盗贼 74.5 秒前置阵亡后**立即释放灵魂**，以鬼魂回到副本外墓地（map 571），牧师全程未施放复活——等满 180 秒中止。原因在 playerbots：无真人 master 时 `DeadStrategy` 的 "auto release" 立即释放，真人会躺着等复活。
- **方向（bot，待设计）**：无 master 的队伍里，若有存活且带复活技能的队友，延后释放灵魂（例如脱战后仍等一段时间或直到队友施放复活）；否则保持现状。改后此条框架路径才有意义；在此之前每次前置阵亡多耗 180 秒。
- **动机**：Tribunal cohort3 7 次启动中 2 次因盗贼前置阵亡作废（run1033/1035）。

### 13. 环境致死不产生死亡事件（观测，已补 2026-09-26）

- **结论**：raidtest `6569786` 加 `PlayerScript::OnPlayerJustDied` 兜底（所有玩家死亡最终都经 `Player::KillPlayer`）：同一玩家 2 秒内已由 `OnUnitDeath` 记过则跳过，否则补一条死亡事件，detail 带 `via=player_just_died`、位置与出界标志。正常死亡不重复（run1084 盗贼只记 1 条）。
- **未复现的部分**：旧沃尔坎下层准备点诊断 run1078–1080 三场均无人死亡，环境致死本身没能复现，兜底对它的效果待自然出现时核对。

### 14. 乌特加德之巅 Skadi：鱼叉链与推进节奏（**坦克逐只拉怪 + 躲冰霜吐息已合入** 2026-09-27）

- **第四轮：旋风斩沿走廊躲**（`exp/skadi-whirlwind-axis`，未合入）：原 `MoveAway` 落点常在走廊边外被同层守卫拒绝（546 次），改为沿 x 轴离 Skadi 10 码（坦克 12 码）后拒绝降为 0、旋风斩挨打从 13–19 跳降到 0–7 跳，但 run1482–1486 **1/5 且 3 场 600 秒超时**（boss 21%/86%/59%）：坦克每次跑开、Skadi 追过去，地面阶段被拖长。净负面，不合入。若再做，只让非坦克躲、坦克原地吃。
- **第三轮：躲冰霜吐息**（playerbots `6c69e81e`）：Grauf 身上的 47590/47592 周期光环标明吐息打左半（y ≥ -511）还是右半（y ≤ -511），站在被打那半的人横移到另一半（y≈-516 / -506）。原检测只认右侧 47592，左侧吐息从来没躲过。run1477–1481 **2/5**（run1481 地面阶段打到 1%），吐息伤害每场 1.7–3.5 万（上一轮 4.3–15 万）。剩余团灭：两场在 Skadi 地面阶段（旋风斩 59323 + 近战），一场没打下 Grauf 被走廊刷怪耗死。


- **第二轮**（playerbots `e925b1b3`、raidtest `e5d2390`）：飞行阶段、没有怪在打队伍时，坦克主动攻击最近的走廊小怪（Warrior 26690 / Witch Doctor 26691 / Harpooner 26692），打完再拉下一只；场景开怪点改为准备点，AT 触发后框架不再整队穿走廊。run1457–1461 **2/5**（run1461 0 死），和基线持平；但第 10 秒被 4–5 只战士秒杀的情况消失（首死推迟到 38–81 秒）。剩余团灭来自 Grauf 冰霜吐息（Freezing Cloud 60020，每场 4.3–15 万）加战士近战。
- 击杀率不变仍合入：它去掉了框架在战斗区域整队带人走位这个违背边界的做法，行为和真人一致。


- **2026-09-27 基线**（run1401–1405）：**2/5**。原记录“法师先死”不准确：3 场团灭都是**第 10–11 秒一人被 4–5 只 Ymirjar Warrior（26690，英雄 4–5k/下）同一瞬间打死**，首死是牧师（2 场）或盗贼。当时牧师在坦克身后 2–5 码，并没有超前。
- **试验“非坦克落后坦克 2–20 码”**（playerbots `exp/skadi-behind-tank`，未合入）：run1426–1430 **1/5**。非坦克确实落后了 30 码，但第 11 秒照样有一人被 4–5 只战士秒掉（盗贼 x≈387）。
- **真实原因**：坦克是被框架 `MovePoint`（AT 触发后“走到开怪点”）带着走过走廊的，**路过 x≈392–394 的战士点位时不进战斗、不拉怪**；等后面的人走到这些点位，几只战士一起扑上去。
- **待确认（改动面较大）**：a) bot 侧“坦克逐组拉怪”：飞行阶段坦克走到下一个未交战的怪点、先拿仇恨再前进（M）；b) 场景/框架：开怪点改回准备点（不整队穿走廊），由坦克自己推进（需 a 配合）。两者都要改变现有走位方式，先等用户确认。

#### 已完成部分

- **已完成**：playerbots `21fcad00`：DPS 捡 Harpoon GO → 在 Grauf 东端悬停时对发射器用物品（CMSG_USE_ITEM，走锁校验）；持鱼叉者守在发射器旁。raidtest `场景 heroic-up-skadi-h5g`：AT 4991 开战，全队走到三台发射器之间。
- **结果**：完整遭遇 3/6 击杀（run1317/1320/1321，212–399 秒）。
- **剩余**：团灭都是开战后全队一次走到东端时穿过第一波（走廊里 13 只），法师每场第 10 秒左右先死，DPS 不够时鱼叉只能打出 2 发。需要“坦克在前、逐段推进”的节奏：框架分段导航或 bot 跟随坦克推进（中改）。

#### 原记录

- **问题**：打下 Grauf 需要玩家捡 Harpoon GO 192539（Harpooner 26692 死亡召出）→ 得物品 37372 → 在 Grauf 飞到东端悬停的 10 秒窗口内使用发射器 192175–192177，三发打下后 Skadi 才可攻击。playerbots UP 策略里是 TODO；通用拾取只处理有 loot 表的 GO。另 Skadi HARD_RESET、框架坦克仇恨校验需调整。
- **方向**：参考 Ulduar `RazorscaleHarpoonAction`（`UldActions.cpp:930`）实现“捡鱼叉 → 窗口内用发射器”。
- **证据**：[乌特加德之巅 SURVEY](bosses/heroic-up/SURVEY.md)「Skadi」。

### 15. 乌特加德之巅 Svala：献祭（**核心按官方对齐已合入**，bot 部分关闭 2026-09-27）

- **核心**（`11411ee0a`，按 TrinityCore a225717b99/0675be4bc3）：Ritual Strike（48331）需要祭坛上的 Ritual Target（27327）当施法目标，AC 从没刷它，打击落在 Svala 身下的人身上。现在献祭时召出目标，开始 3 秒后打击。对齐后基线 run1447–1451 **5/5、2 死**，打击落在祭坛（被献祭者和站在祭坛边的人吃 4–6 千）。
- **bot 只让远程打 Channeler**（`exp/svala-channeler-ranged`，未合入）：run1462–1466 5/5、1 死，Channeler 对全队伤害与基线相同，没有可测效果。本条关闭。


- **基线**（run1396–1400）：**5/5、0 死**。被献祭者在 ilvl 200 档扛得住（Channeler 每场只打出 0.2–1 万），Channeler 从来没被打死，25 秒后被脚本 despawn。原来“每场 1 死”的问题在当前装备下已经不出现。
- **试验**（playerbots `exp/svala-channeler`）：非治疗切 Channeler，run1421–1425 **5/5、2 死**，Channeler 仍然 0 击杀、对全队伤害升到 1.5–2.7 万。死的是盗贼：英雄 Channeler 带 Shadows in the Dark（59407，受击触发 59408），近战打它被反噬约 2.4 万。
- **待确认**：只让远程打 Channeler（收益预计很小）或直接关闭本条。

#### 原记录

- **问题**：Ritual of the Sword 把一名队员传送到祭坛，3 只 Channeler 25 秒内不打掉就献祭致死；bot 无优先打 Channeler 的逻辑（run1095/1106 各 1 死）。
- **方向**：UP 策略加 trigger（Channeler 存在）→ DPS 切目标。

### 16. 灵魂洪炉 Bronjahm：碎片回血与二阶段（**已改善 4/5**，playerbots `fdd4ff99`，2026-09-26）

- **问题**：ilvl 200 档 3 场 0 击杀（run1114 小怪卷入超时、run1120 47%、run1125 25%）。run1125 二阶段开始时（171 秒，boss 34%）一只 Corrupted Soul Fragment（36535）没被打死，172.97 秒走到 boss 身上，boss 回到 61%；随后二阶段牧师被 Magic's Bane（69050）与 Shadow Bolt（69049）点杀。run1120 另有牧师 147.5–188.6 秒完全不施法的空窗，run1125 未复现。
- **方向**：Corrupt Soul 目标应远离 boss 再让碎片出生（现 `MoveFromBronjahmAction` 只在 boss 读条时逃 15 码）；碎片存在时 DPS 强制切目标（现只挂骷髅标记）；二阶段治疗站位。
- **证据**：[灵魂洪炉 README](bosses/heroic-fos/README.md)。

### 17. 灵魂洪炉 Devourer：哀嚎之魂站位（**已改善 3/5**，playerbots `fdd4ff99`，2026-09-26）

- **问题**：run1115 38%、run1121 22% 两场团灭。开 `MasterlessAvoidAoe` 后灵魂之井（36536）伤害从集中在一人（10.6 万）变为分散，但哀嚎之魂（70324）一场仍约 13 万，幽灵冲击（70322）压坦克。现有策略只处理 Mirrored Soul（非坦克背对 boss）。
- **方向**：Wailing Souls（68899 读条 / 68912 选目标）期间非坦克站到 boss 背后；幽灵冲击可打断的职业打断。

### 18. 萨隆矿坑 Ick：载具 boss 开怪（**已解决 5/5**，raidtest `862dc13`：治疗站在追击拴绳外，开怪点移到 20 码，2026-09-26）

- **问题**：Ick（36476）是载具，Krick 坐在上面。去掉前置怪后 3 场全部 `pull failed (tank did not establish aggro)`：坦克引擎日志每 tick `reach melee`/`reach spell` 为 USELESS、`melee` FAILED，实际距离 42 码，8 秒无一次伤害。前置怪 202156 距 Ick 8 码，会连带拉起 boss（run1123/1124）。
- **方向**：查 bot 对载具目标的 `current target` 与距离判定（是否取到了 Krick 或载具座位位置）；框架可考虑把坦克先带到 Ick 身边再拉。
- **证据**：[萨隆矿坑 README](bosses/heroic-pos/README.md)。

### 19. 萨隆矿坑 Garfrost：永冻叠层（**已完成 0/5 → 4/5** 2026-09-27）

- **核心**（`9c3e797ea`）：永冻是普通范围法术，官方按 Garfrost 到目标的视线判定；AC 脚本对近战距离内的目标一律无视岩石。去掉这个例外后（岩石判定对所有目标生效），只改核心就从 0/5 到 **1/5**（run1452–1456，战斗时长从 117–208 秒拉长到 236–340 秒）。
- **bot**（playerbots `3aa34c1d`）：坦克叠到 8 层时带 boss 躲到岩石后（每层减益只持续 3 秒，boss 绕过来的几秒里层数就清掉了），远程仍是 6 层。run1467–1471 **4/5**（1471 超时在 65%、0 死）。
- 更正：09-27 第一轮说“坦克带怪绕岩石在 AC 下无效”说过头了——层数 3 秒不刷新就消失，绕行期间 boss 不在近战距离也能清层。


- **2026-09-27 基线**（run1406–1410）：**0/5**，boss 最低 10–62%。
- **用户选的打法（坦克带 boss 到岩石后清层）在 AC 脚本下无效**：`spell_garfrost_permafrost::FilterTargets` 对 Garfrost **近战距离内**的目标一律施加永冻，岩石只过滤近战距离外、且被岩石挡在 4 码线内的目标。boss 会一直追到坦克的近战距离，坦克和近战的层数清不掉。零售服务器按视线判定，这里的实现不一样。
- **待确认**：可行方向只剩 a) 近战高层数时离开近战到岩石后清层（09-26 试过 0/4 已撤回）；b) 治疗/输出总量（装备档位问题）；c) 暂按能力边缘记账。

#### 原记录

- **现状**：playerbots `eb2aadb5`：永冻不再驱散（牧师曾前 47 秒只放驱散魔法）；远程 DPS 6 层起躲到萨隆岩石背面直到光环消失，治疗不躲（岩石会挡住到坦克的视线，run1131 牧师整场只放 14 个法术）。ilvl 200 档改前 0/6、改后 1/3（run1137 击杀，4 死）。
- **剩余问题**：脚本对近战距离内的目标永远施加永冻，run1138 盗贼 53 跳 13.2 万、坦克 63 跳 11.7 万，两场团灭都是近战先死。
- **方向**：近战 DPS 高层数时退到岩石后清层再回来；坦克需要带 boss 绕岩石或交替。需要先确认真人打法再设计。

### 20. 魔环 Eregos / 龙战（**躲 Planar Anomaly 已合入** playerbots `d1181635`，2026-09-27）

- **基线**（run1411–1415）：**0/5**，五场都停在 57–59%（第一次 Planar Shift 在 60%）。团灭来源是 Anomaly：Planar Distortion 59380 约 5.6 万、Planar Blast 57976（15.5 秒后 20 码 1.4 万）约 2.9 万。
- **改动**：骑龙时 28 码内有 Planar Anomaly（30879）就按远离方向飞 40 码（离 Eregos 超过 80 码时改为绕他侧飞），期间不放龙技能（引导会让龙停下）。
- **结果**（run1416–1420）：**2/5**（该 boss 首杀，run1416 0 死 87 秒），另外 3 场在 20–30% 团灭；Anomaly 伤害降为 0。剩余团灭是第二次 Planar Shift 之后被 Eregos Arcane Barrage（59382）和雏龙磨死，属输出/承伤问题。

#### 更早记录

- **已完成**（playerbots `0d8ea9d3`、raidtest `bc45826`）：无 master 上龙（Eregos 可攻击时；精华以 Drakos DONE 为前提）、飞到 Eregos 45 码、自行开怪（框架 `EngageTrigger=self`）；龙技能轮换放不出时顺延；翡翠龙优先 Dream Funnel；`CastVehicleSpell` 对友方目标不再转身（之前 Dream Funnel 一次都放不出）；飞行载具豁免同层守卫。无 master 时编队 3 琥珀 / 2 翡翠。
- **结果**：heroic Eregos 隔离 0/9，最好 37%（run1311）；最近几场都在 54–58% 附近团灭（Planar Shift 阶段）。
- **剩余问题**：Planar Shift 期间召出的 Planar Anomaly 15 秒后 Planar Blast，龙不会躲（`OccFlyingMultiplier` 压掉了其它移动）；Eregos 盯着一条翡翠龙打（run1312 一条龙吃 12.9 万）。需要骑龙时的躲避和威胁/承伤分担，属于中到大改。

#### 原记录

- **问题**：Eregos 在 z≈655 飞行，只能骑龙打；Varos、Urom 的设计形态也是龙战。playerbots `wotlk-occ` 里上龙、下龙、骑龙飞行的 trigger 全都依赖 master，全 bot 队伍永远不会上龙；骑上后移动也只跟随 master。另据源码推断，龙的单体技能打到不会飞的敌对目标时脚本会杀死骑手（`oculus.cpp:400-411`），需真人 GM 先验证一次。
- **方向**：playerbots 无 master 时的上龙/飞行/龙技能轮换；框架侧骑乘战的开怪与观察口径。
- **证据**：[魔环 SURVEY](bosses/heroic-oculus/SURVEY.md) §4、§5。

### 21. 冠军的试炼 Grand Champions（**完整遭遇已打通 2/5**，2026-09-27）

- **框架**（raidtest `d089c46`、`50188bd`）：`EventStarterGossipAction`（gossip 按客户端路径先走 `CreatureScript::OnGossipSelect`）、`EventStarterRequireVehicle`（等坦克自己上马，播报员只对骑在载具上的玩家给选项）、`EventStarterGossipWaitSeconds`；脚本事件可以用 `KillOnInstanceData` 判完成（ToC 没有 boss state）。场景 `heroic-toc5-champions-h5g`：选“跳过剧情”（1002，只省喊话和 escort），完成 = `GetData(4) >= 6`，无夹具。
- **bot**（playerbots `c88c9d6d`、`9b9bafa3`、`f8f227df`）：骑马时 80 码内有下马步行的冠军（NON_ATTACKABLE、无坐骑模型、带步行标志、未被晕）就骑过去践踏；拼枪逻辑改为目标有 Defend 时先退到约 14 码用 Shield-Breaker 破盾，盾破后 8–25 码 Charge、贴身 Thrust，技能都放不出时驾驶坐骑贴近。原逻辑只放技能不移动：smoke run1432 骑乘小怪清了约 330 秒，Shield-Breaker 一千多次 TOO_CLOSE，冠军从未下马。
- **结果**：run1437 击杀（407 秒 1 死，践踏 145 次）、run1439–1442 为 1/4（run1442 0 死 254 秒），合计 **2/5**。
- 骑乘阶段治疗不能施法（游戏规则），团灭场都在冠军骑乘阶段。

#### 更早记录

- **进展**：地面阶段隔离场景已建，6/6（raidtest `049620f`，`KillOnInstanceData=4:6`）。剩下骑乘阶段。

- **问题**：骑乘阶段不能按正常规则跳过；bot 没有践踏（骑马压下马的冠军）逻辑，冠军会反复上马。只做地面阶段也需要框架补“三只都投降才算完成”的判据，并清掉上一场投降的旧冠军（否则会被绑定、误判击杀）。
- **证据**：[冠军的试炼 SURVEY](bosses/heroic-toc5/SURVEY.md) §1。

### 22. 共享层：单个 5 人本 boss 上所有爆发技能都不放（bot，**已合入 `73c33b43` 2026-09-28**）

- **问题**：`BoostTrigger`（34 个爆发技能共用：英勇/嗜血、急速射击、冰冷血脉、鲁莽等）只在 `balance <= 50` 时触发。`balance` = 存活队员等级和 ÷ 敌方等级和（精英 ×3）。单个 82 级精英 boss（rank 1，5 人本 boss 基本都是）对满员 5 人是 400/246 = 162%，剩 2 人也有 65%，**永远达不到 50%**。所以隔离 boss 战里这些技能从不施放，只有同时来 3 只以上精英时才放（映像大厅 Falric：英勇每场都交在第 1 波小怪上）。
- **现状**：只在映像大厅做了窄修（playerbots `wotlk-hor`：波次期间压住英勇、Falric/Marwyn 可攻击后萨满直接放）。
- **方向**：`BoostTrigger::IsActive` 在当前目标 `IsDungeonBoss() || isWorldBoss()` 时也算触发（`DebuffOnBossTrigger` 已有同样判据）。影响所有职业所有 boss，属共享层行为变化，需要全量回归，**先待确认**。
- **实验（2026-09-26，playerbots 本地分支 `exp/boost-on-boss`，未合并）**：按上面的方向改后，单 boss 阶段的爆发确实放出来了（Falric 阶段真言术：注入每场 0 → 1–2 次，复仇之怒 1/4 → 4/4 场），但击杀率不变：Falric 1/5（改前 1/5）、Garfrost 0/5（改前 1/3）、Skadi 3/5（改前 3/6）、Tribunal 3/5（改前 11/29）。另外修正上面的说法：**带精英小怪的战斗（Garfrost 6 只 Siegesmith、Skadi、Tribunal）改前就会放爆发**，只有纯单 boss 才完全不放。结论：不是这几个卡住 boss 的杠杆；是否作为“打法更正确”的通用修正合入，需要回归后由用户决定。

### 23. 映像大厅 Falric / Marwyn / 巫妖王逃亡（**逃亡已建，0/5**，2026-09-27）

- **第二轮：英勇留到第 4 面墙**（`exp/hor-escape-heroism`，未合入）：run1472–1476 **0/5 且更差**——英勇一次都没放，3 场倒在第 1 面墙、2 场在第 2 面墙（之前 3/5 能到第 4 面墙）。原来第 72 秒那次英勇在帮前两面墙过关。打断已经有（盗贼脚踢、萨满风剪每场 5–8 次）。

- **逃亡场景** `heroic-hor-escape-h5g`（隔离：`FixtureInstanceData=5:3,7:3` 跳过前三战与对峙剧情；领袖 gossip 走 `EventStarterGossipAction`，等 gossip 标志 45 秒）。新角色 886–890 补了进本任务 24710/24712（与 851–855 同样处理）。骷髅标记先巫医 36941。
- **bot**（playerbots `e799d2dc`、`9b9bafa3`）：逃亡巫妖王 36954 不作为可选目标（`AttackersValue`，只排除这一个 entry）；逃亡进行中（巫妖王在战斗或带 Remorseless Winter）时，落到他身后 12 码以内、或本墙召唤物已清而离领袖超过 15 码，就跑到领袖身边。
- **结果**：smoke run1433 76 秒领袖死（bot 起跑时没跟上，已修）；之后 run1434、1438、1443–1446 **0/5**：3 场倒在第 4 面墙（3 憎恶 + 4 巫医 + 两批食尸鬼），2 场倒在第 2 面墙；没有 Zap 致死、没有领袖被追上。剩余是墙前的输出/生存（巫医暗影箭雨 70184、憎恶顺劈 40505）。

#### 更早记录

- **Falric**：ilvl 200 档 3/18。4 波灵魂（英雄伤害 ×13）加 Falric 本体；Defiling Horror（惊骇，驱不掉）每场约 23 万，Hopelessness 把 11% 以下的伤害/治疗砍 60%，多数团灭停在 0–5%，也有死在波次里。英勇改到 boss 上（`0fc1b7ad`）后击杀率不变。像 Tribunal 一样是装备/总量问题（见 memory「装备才是杠杆」），bot 侧没有明确的机制杠杆。
- **Marwyn**：要链式（先过 Falric，`_falricPhaseComplete` 不持久化），受 Falric 通过率限制。
- **巫妖王逃亡**：框架要改 gossip 调用（`sScriptMgr->OnGossipSelect`）并等领袖挂 gossip 标志（S）；bot 要不打不死的巫妖王、跟领袖跑、打冰墙波次，还要躲 LK 身后 20 码的持续伤害（L）。
- **证据**：[映像大厅 README](bosses/heroic-hor/README.md)、[SURVEY](bosses/heroic-hor/SURVEY.md)。

### 24. 通用开怪分工：bot 团长按标记指挥站位与职责（bot，待设计，用户 2026-09-29 提出）

- **问题**：分边、分角落、换坦这类分工现在只存在于测试框架（raidtest `SlotPreparation.N` 替团长摆好入场位置）或各 boss 策略里写死的"第 N 个远程/治疗"。真人带 bot 时 bot 默认全跟着主人，不会自己分；只能用 `go`/`stay`/`position` 逐个下指令。
- **第一步（小）**：boss 策略按团队小队号决定站哪一半（1 队左、2 队右；塔迪乌斯、四骑士后排吸引者等），真人只要像真实团队那样排小队。
- **目标（大）**：通用"分工表 + 宣布 + 标记"层。每个 boss 一张表（角色/序号 → 位置、职责，如"坦 1 科尔塔兹、坦 2 里文戴尔、治疗 A 吸女士"）；开怪前由团长（真人，或一个 bot 充当团长）分配，在团队频道/团队警告宣布，给玩家挂团队标记（3.3.5 有单位标记，没有地面标记；位置可用临时召唤的可见单位代替，`MovementAction::CreateWp` 已有同类做法）；bot 按"自己被分到的标记/职责"执行，真人按宣布和标记自己走位。分工结果进 AI 值，各 boss 策略读它，不再各自写死序号。
- **需要决定**：分工表放在哪（playerbots 配置/策略代码）、真人当团长时怎么下达（聊天指令如 `assign <角色> <标记>`）、换坦/换位这类随时间变化的职责怎么表达。

### 25. UP 入口偏离路线后无有效路径（bot，机制修复通过、整本仍不稳定，2026-11-05）

旧realm1/run2474追入口仆从后停(509.1,-345.0,110.2)，反向完整路径末点退化为自身。`46c6c853`只沿已有路径选2–6码、有LOS的邻点正常步行，保留原水中/高度等限制；F1旧版45秒未离开，F2/F3同点约18秒/16.24秒返回、0死，排除整本统计。最终UP U1 **2/5（3wipe、无入口卡死中止）**；下一步分别处理斯卡迪/伊米隆战斗失败，保留入口复发追踪。详见[本轮记录](../investigations/post-merge-stalls-2026-11-05/README.md)与[旧点证据](../investigations/upstream-sync-2026-11/IMPLEMENTATION-2026-11-05.md)。

### 26. HoS 全员满资源仍被吃喝门禁阻断（bot，门禁已修、整本仍不稳定，2026-11-05）

旧realm7/run2470满资源仍等待萨满吃喝。现场确认被动恢复42115/47821等interrupt=0、真实饮水43183有NOT_SEATED；`60756398`两处饮食条件加入该位，实际源码断言及满资源被动 `seat_interrupt=false` 现场观测通过，真实饮水仍等待。HoS B1控制与B2饮食修正版均 **1/5（各3wipe/1aborted）**，未测得完整胜率改善；下一步独立处理#28和Krystallus/Tribunal崩盘。详见[本轮记录](../investigations/post-merge-stalls-2026-11-05/README.md)。

### 27. 单 realm 聊天回复耗时阻塞世界更新（bot，工作量上限已加、历史175秒未直接复现，2026-11-05）

旧AK R5 realm8/run2477最高world tick **175,604ms**，两次采样均为MapWorker→UpdateAIInternal→ChatReplyDo→GenerateReplyMessage→GetBotText；自然aborted保留原R5分母，未人工补终态。`2b495897`将非随机账号AI bot纳入既有bot概率/冷却，一次更新最多生成1条到期回复；编译实际源码片段的可重入积压20,000→1、实服bot冷却拒绝已验。C1/C2未直接复现175秒，不能声称具体历史因果已闭合；保留后续逐条耗时/队列观测入口，没有真人客户端端到端或正式pmon对照。详见[本轮记录](../investigations/post-merge-stalls-2026-11-05/README.md)与[两次原进程采样](../investigations/upstream-sync-2026-11/IMPLEMENTATION-2026-11-05.md)。

### 28. HoS 视线外怪物持有战斗但坦克无目标（bot，准入已修、异常几何未验收，2026-11-05）

B2 realm3/run2488零死卡点：Shaper27965/spawn126719距坦克5.5码、LOS=false、path=0x04，坦克combat=true/victim=0。已确认选敌缓存按LOS过滤为空，而路线Trigger与Action usefulness同时被原始攻击者非空挡住；playerbots c1be01d8统一两处准入，最终e7f8a2c0复用AI_VALUE_REF避免复制，保留GroupReady、攻击检查和既有15秒普通步行恢复。源码条件/缓存等价断言、-j4构建及规范检查通过。

H1固定c1be01d8完整五场2/5（3wipe），旧46c6c853独立C1一场0/1；不能从小样本确认收益。现场有已有恢复段尝试，但不是原近距Shaper复现，旧目标静态坐标无vmap地板、双向部分路径仍是未验收边界。D1/D2另列且永久排除完整分母，最终结果与恢复见[本轮调查](../investigations/hos-combat-holder-2026-11-05/README.md)。下一步须捕获异常持有者形成前后的NPC位置/移动/伤害与真实恢复结果，再决定是否存在正常规则的移动修复；不先假设击退根因、不清combat、不删怪、不由raidtest代打。

### 29. HoS治疗落层前无地板快捷路被当作完整导航（bot，判据已修、历史链未现场重演，2026-11-05）

H1 realm3/run2489治疗从z208落到z0、治疗/恢复失效。K0/K1只读重放确认旧flee目标无碰撞地板、底层地形约0，普通路径0x11；核心碰撞可从平台内截回边缘，不应保留虚构高度。playerbots ddca2ff6仅在SearchForBestPath深层地板回退mask排除NOT_USING_PATH，13个实际函数体断言、-j4构建/规范通过；核心击退未改。

固定N1完整候选五场3/5（2wipe），C2旧版独立0/1，均自然闭合；六场map599最低记录z≥184.65，未记录旧地下形态，不从小样本量化收益，也不称历史整条击退链已重演。两次候选失败治疗都被单次Shatter16,727击杀，后续优先实际散开/既有召唤物碎裂；不全局禁逃跑或击退。所有服务/helper停、八库未闭合0；[结论与固定证据](../investigations/hos-knockback-floor-2026-11-05/README.md)。

### 30. HoS碎裂同时选同终点与击退圈外全拒绝（bot，两处已修、安全散开未验收，2026-11-05）

旧N1两次治疗被单次16,727击杀，与来源队友约0.58/1.80码。S0实测证实35码绝对boss范围使圈外全12候选失效，以及重叠成员同时选择同一终点。playerbots e72ee064只允许圈外不再更远、评分同时避开队友当前点及活动spline终点，保留地板高度约束；18个实际函数体断言/-j4/规范通过。

固定S1正常规则单boss4/5（1wipe），全范围拒绝/同时同终点未再记录，但五场均碎裂减员、治疗两场死亡；实际13–18码仍在30码伤害范围。唯一wipe治疗同次28,567中有火元素额外15,400，另一治疗同次21,190。**下一步火元素召唤门禁漏过，再查有限地形/运动窗口内的安全距离，后续整本回归**。全部自然闭合、服务停、八库未闭合0；不混算旧整本或以S0单场推断胜率改善。[固定版本与证据](../investigations/hos-shatter-spread-2026-11-05/README.md)。

### 31. HoS萨满尚无本人威胁时漏过火元素禁召唤（bot，门禁已验收、散开仍待修，2026-11-05）

旧S1 realm3/run2491治疗同次28,567含火元素额外15,400。D0直接复现：萨满选中Krystallus、本人ThreatenedByMe空/combat=false，原门禁倍率1且召唤OK；非动作别名。playerbots 8c8d5e27仅在七种原召唤动作中额外识别当前活Krystallus，39个真实函数体断言/-j4/规范通过，散开/地形与共享选敌未改。

固定F1正常规则单boss5/5 kill，26次原识别缺口全部阻断、交战后2894及元素碎裂均0；普通前置召唤3次保留。D0不入效果分母，旧单boss/整本不混算，不以小样本推断胜率改善。治疗仍三场死于队友叠加碎裂，**下一项实际安全间距及可移动时间窗口**；尚未选中boss/已有宠物不在新增识别覆盖。30份快照匹配基线，服务/helper停、八库未闭合0、指纹不变。[固定证据与边界](../investigations/hos-summon-gate-2026-11-05/README.md)。

### 32. HoS碎裂准备窗口、角色坦克与活动终点评分（bot，机制已修、全体安全未验收，2026-11-05）

旧三次治疗击退前同点，2秒后50833再逐秒减速、5层石化，最后约2秒已无法步行。eec60cb6复用原Trigger动态11/65、远程治疗平时准备20码（非免伤阈值）。N1暴露Ground Slam AttackStop清victim令坦克散开；最终f5822ae5按角色坦克拒绝新散开请求，并修正评分考虑活动终点但准入仍比较仅当前间距的不一致。新候选同时改善当前间距，保留地板/正常技能。469函数体检查/-j4/规范通过。

最终N3原入口整本固定5场自然 **3 kill/2 wipe（前置、Tribunal）**；实际4场Krystallus全部完成，治疗碎裂死亡0/4，最高合并14,809，仍有两场法师被坦克碎裂10,276/10,518击杀。117条准备移动接受、306条角色坦克非victim保持、坦克散开接受0、新评分准入9；不将请求等同到达。下一项按法师两次死亡核对准备、减速、石化窗口的真实相对移动及施法取舍，再处理Tribunal护卫压力，不放宽地板或修改核心击退。

第一阶段N1独立2/5，P1/P2检查点不入整本；N2睡眠整批失效、原5条保留、有效样本0，不混算。85份快照匹配原基线、冻结输入不变，23:04:44自然全闭合、八库未闭合0、服务/helper停。不是稳定性或胜率收益结论；[完整结果与证据](../investigations/hos-spread-window-2026-11-05/README.md)。

### 33. HoS 散开边界候选与实际导航终点评分（bot，机制已修，2026-11-06）

旧N3 realm1法师能移动却连续9次best=-1，范围圆边界上原直线点都不能改善与坦克间距；realm2先被地刺打到低血后冰箱，整个窗口can_move=false，不是同一限制。bba8a50f仅在原12点全无改善时，将原越界方向投影回范围内侧，地板/间距/活动终点/MoveTo守卫保留。580实际函数体检查/-j4/规范通过，两个历史高度合格候选均原生完整导航；不改核心免疫或取消冰箱。

P1正常规则单bosskill/0死；最终固定N1整本 **1/5（前置1、Krystallus1、Tribunal2 wipe）**，唯一通关零死亡，失败全留不混算。实际4场Krystallus暴露、3场完成，法师直接碎裂死亡0/4，治疗仍1/4，最大同次14,105；安全散开未验收。110条arc请求接受、85条后续2秒执行观测距请求≤1码，坦克散开接受0。

旧治疗现场请求为 (978.78,804.35,193.34)，spline 终点为 (981.83,802.97,195.32)，平面差 3.348 码。原生 PathGenerator 标记 NORMAL，探针复现约 3.4 码偏差。

30份快照匹配基线、冻结输入/32原配置不变、无睡眠中断；11-06 00:14:59自然全闭合、八库未闭合0、服务/helper停，未推送。[完整报告与可复核现场](../investigations/hos-shatter-arc-2026-11-05/README.md)。

5b2d05e 已将实际路径末点纳入散开评分和准入，并派发同一条路径。14 项定向检查通过。整本 478 次初始 spline 终点一致，其中 12 次原请求与导航终点相差超过 1 码。[终点评分验证](../investigations/hos-shatter-endpoint-2026-11-06/README.md)。

### 34. HoS 首轮碎裂准备间距与移动时机（待核对，2026-11-06）

5b2d05e 固定整本 3 通关、2 次 Tribunal 团灭。五场均击杀 Krystallus。realm1/run2491 首轮治疗近邻距离采样估计 10.43 码，随后在 802267ms 同时承受法师 12,576 和萨满 7,804 碎裂伤害并死亡。下一项把准备、击退和石化窗口的三人坐标与动作按时序对齐，定位间距在哪一段丢失。[数据与逐场记录](../investigations/hos-shatter-endpoint-2026-11-06/README.md)。
