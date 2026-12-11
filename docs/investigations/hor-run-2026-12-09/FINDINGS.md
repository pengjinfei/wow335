# 映像大厅整本 · 2026-12-09 结果

## 批次

| 批次 | 二进制 | 结果 | 最远 |
|---|---|---|---|
| run-smoke | ws-toc-1209b（core c2af4a378） | 0/8（7 团灭 + 1 卡住中止） | Falric 8/8 击杀，之后第 6–8 波团灭 |
| run-rez | ws-hor-1209a（core 355e24fc6，多一个复活修复） | 0/8（8 团灭） | 第 9 波（realm 5、7），无人见到 Marwyn |
| run-heal | ws-hor-1209b（+ 赞美诗只数 40 码内低血队友；走回 trace） | 0/8（8 团灭） | Falric 6/8 过，之后第 6–9 波团灭 |
| run-losdiag | ws-hor-1209c（同 1209b，trace 多记坐标与分层视线） | 0/8（8 团灭） | Falric 8/8 过，realm 4 到 Marwyn（936 s 团灭） |
| run-camp35 | ws-hor-1209c + 路线营地挪到离中心 35 码 | 0/8（8 团灭） | Falric 8/8 过，666–867 s 团灭 |
| run-stack | ws-hor-1209d（+ `hor wave stack` 战斗中抱团） | 0/8（8 团灭） | Falric 8/8 过且**零死亡**，691–860 s 团灭 |

路线本身走通：Jaina 对话、营地守波、Falric 条目都按设计执行；没有出区复位，也没有误判卡住（smoke realm 8 的中止是 4/5 人存活时波次不重开）。

## 冒烟批的直接原因：本机 core 缺复活修复

Falric 战死人后，牧师每次复活都 `IMPOSSIBLE`（整段波次算遭遇进行中）。修复 `355e24fc6` 早在 fork 主分支（紫罗兰监狱时推送），本机 core 停在 c2af4a378。
run-rez 带上修复后，复活几乎用不上：Falric 死后波次紧接着来，全队一直在战斗，复活本来就放不出（8 路只成功 1 次）。

## run-rez 每波耗时（tools: /private/tmp 下 waves.py，按怪首末次受伤聚类）

| 阶段 | 耗时 | 死亡 |
|---|---|---|
| 第 1–4 波（3/3/4/4 只） | 33–52 s | 8 路 0 死 |
| Falric | 97–136 s | 1、3、8 团灭；2、4、6 死 1–2 人；5、7 0 死 |
| 第 6–9 波（各 5 只） | 45 → 80 s 逐波变慢 | 2、4、5、6、7 在第 8–9 波团灭 |

下一波在上一波全灭 5 s 后来，或最多 150 s 后强制来；我们没有被计时器叠波，是每波打得越来越吃力。

## Falric 战：恐惧把治疗打散

- Defiling Horror（英雄 72452）：每 20 s 一次，4 s 恐惧 + 每秒 4k 暗影。机制 24（HORROR），**战栗图腾、防恐结界都无效**；全队已有暗影防护。
- DPS 最大血 16–18k，每次恐惧掉 9–12k；绝望（72390 等）再降治疗效果。
- realm 1 实例：恐惧把牧师推到大厅东侧（离法师 43 码、离坦克 54–59 码）。随后：
  1. 牧师开**神圣赞美诗**引导 8 s，40 码内只有他自己，只奶满了自己。触发条件 `medium group heal setting` 数的是视野距离（SightDistance）内的低血队友，不看 40 码施法范围（`AoeHealValue::Calculate`）。
  2. 引导期间 `reach party member to heal` 被判 USELESS（正在引导）。
  3. 引导结束后走回动作反复 FAILED，偶尔 OK；482–491 s 离法师约 37 码时治疗仍全 IMPOSSIBLE，疑似被大厅中央祭坛挡住视线（未用 los 探针证实）。
  4. 法师 3.5k、萨满 5.2k、盗贼 6.3k 撑了 15 s 没有任何治疗，下一次恐惧全死。
- 跨批量化（Falric 战内"有人 <50% 血且在牧师 40 码外"的秒数）：smoke 2–30 s，rez 3–40 s；10 场里 7 场 ≥15 s。

## 视线被大厅中央台座挡住（run-heal / run-losdiag）

- 赞美诗修复（AoeHealValues 只数 HealDistance 内）：空放（40 码内低血 <2 人）从 smoke+rez 的 9/17 降到 run-heal 3/8。
- run-heal 的 reach trace 显示走回时 los 几乎全 false，但 trace 时间与事件对不准，坐标配对不可信。
- 静态探针（realm 2，run-heal Falric 战 311 对 ≤20 码的牧师-队友坐标）：10 码内 104 对只 2 对被挡 → 近距离看不见不是静态地形造成的。
- run-losdiag 的 trace 直接记双方坐标和分层视线：los_vmap=false 37 次，**27 次连线离中心 <3 码**；另 10 次静态通、被动态物件挡（`Icecrown_Frostmourne_Altar.m2`，碰撞盒约 5×5×2.8 码），连线也都过中心。
- 结论：营地离中心只有 19.8 码，恐惧和追怪把队员散到台座两侧，中间的台座+祭坛挡视线，治疗读不出条。真人打法是全队贴门一侧守波。
- 处理：营地挪到门一侧离中心 35 码（run-camp35，只改路线）。

## 营地挪远无效，改战斗中抱团（run-camp35 → run-stack）

- run-camp35 0/8（Falric 8/8 过，666–867 s 团灭）。营地只决定脱战时站哪：战斗中坦克离营地的中位数，Falric 期间 38–61 码、6–9 波 32–55 码。走回时连线离中心 <3 码的次数从 27 升到 205，挪远反而更糟。
- 机制：波次幽魂激活时用 `SelectTarget(MaxDistance)` 打**最远**的玩家，并近战追过去（halls_of_reflection.cpp:877 等）。队伍站得散，怪就跑向牧师，坦克跟着满场追。
- run-stack：HoR 策略加 `hor wave stack`，Falric/Marwyn 还活着且已进战斗时，离营地 >8 码就回营地（坦克站营地点上，其余人站 3 码环）。

## run-stack 结果

| 批次 | 团灭时间中位数 | Falric 期间死亡 | 到 Marwyn |
|---|---|---|---|
| run-losdiag | 764 s | 9 | 1 |
| run-camp35 | 794 s | 12 | 0 |
| run-stack | 798 s | **0** | 0 |

- 抱团生效：战斗中坦克离营地中位数 4–5 码（之前 25–60 码）；Falric 期间"低血且离牧师 >40 码"0–2 s（之前 2–42 s）；走回时被地形挡视线的次数 realm 3 只有 10 次。
- 与战斗阵型移动没有严重拉扯：realm 2 法师整场真正走回营地 29 次，其余是移动途中的重复判定（FAILED）。
- 团灭仍在 6–9 波：realm 1/2/8 坦克倒下时牧师只剩 4–18% 蓝；realm 3 第 6 波开局 14 s 内暗影佣兵（38177）近战打死牧师、幽灵步兵（38173）打死法师，那 30 s 里坦克奉献只放了 1 次，复仇者之盾 0 次。
- 法师暴风雪等技能大量 IMPOSSIBLE，因为三个用蓝职业在 6–9 波同时见底。

## 第 6–9 波：蓝耗尽（run-losdiag）

- 团灭全部在 Falric 之后（678–936 s）。Falric 后 60 s 间歇大家喝满；6–9 波每波 5 只、波间 5 s，喝不了水。
- 牧师蓝：600 s 时 50–100% → 690–750 s 时 17–53%，随后团灭；元素萨满、法师同步见底（萨满多场 0–5%）。
- 牧师回蓝手段都用了：暗影魔 1–2 次、法力药水 2–5 次、希望圣歌 0–1 次。花费大头是真言术：盾（570 s 后每场 6–37 次）；快速治疗只 2–11 次，射击（魔杖）3–50 次。
- **装备门槛**：`dungeon_access_template` 里映像大厅英雄 min_avg_item_level = **219**，ToC/PoS/FoS 英雄均为 200。当前口径是 ilvl 200 档（h5g）。是否换装备档由用户决定。

## 没验证的

- 第 6–9 波：蓝与输出总量不足；装备档（ilvl 219）是否调整待用户决定。坦克在群怪下奉献/复仇者之盾用得少，未单独验证。
- Marwyn、将军、逃亡段在本批次都没覆盖到；九月隔离逃亡 0/5。

## g219（16:22）：8/8 进本前被拒，不是打法问题

- 8 路都在开局 1 秒内中止，terminal 记的原因是 `teleport stage timeout waiting for instance leader`；Server.log 写的是 `TeleportToRaid: rejected ... enter_reason=11`（准入要求没过）。
- 原因：新场景 `heroic-hor-run-h219` 让 raidtest 按“场景 + 槽位”另建了一套角色（8 个库里 guid 都是 1181–1185），而进映像大厅需要先交萨隆矿坑任务 24710/24712。旧角色 886–890 两条都有，新角色两条都没有。
- 修法（用户确认）：停服后给 8 个库的 1181–1185 各补 24710、24712（active=1，与旧角色一致），每库共 10 行。写入前的备份在 `quest-backfill-1209/`，写入前这些角色在该表中没有记录。重跑批次为 g219b。
- 教训：换场景名就会换一套新角色，凡是靠角色状态过准入的副本（任务、调和），新场景第一批前都要核对。

## g219b（ws-hor-1209d，219 档首批有效数据，17:00–17:30）

| realm | 结果 | 打到 | 死亡 |
|---|---|---|---|
| 1 | 团灭 706 s | 第 8 波 | 6 |
| 2 | 团灭 761 s | 第 9 波 | 6 |
| 3 | 中止 785 s，route stalled | Marwyn 开打（10 波 + Falric 零死亡） | 0 |
| 4 | 中止 1402 s，no progress | 逃亡起点 479（Falric、Marwyn、霜誓将军都已击杀） | 0 |
| 5 | 团灭 743 s | 第 8–9 波 | 6 |
| 6 | 中止 1395 s，no progress | 逃亡起点 479 | 0 |
| 7 | 团灭 675 s | 第 6–7 波（Falric 打到 674 s） | 6 |
| 8 | 中止 1322 s，no progress | 逃亡起点 479 | 0 |

- 装备核对：5 人每人 17 件，16–17 件为 219，剩下 1 件 213（圣契/图腾/投掷武器），均校验通过。
- 219 档下，刷波存活从 200 档的 0/8 升到 4/8；凡是撑过刷波的场次，零死亡打到了 Marwyn 或更后面。

### 阻塞 1：逃亡对话（realm 4、6、8）
- 1099 s 吉安娜（36955）站到 LeaderEscapePos (5576.8, 2235.6)，7 s 后开放对话。
- 领队寻路最近只能到 (5577.03, 2240.54)，离她 4.99 码；吉安娜的位置在导航网格外。
- 路线对话条目要求中心距离 ≤ 4 码（GOSSIP_DISTANCE），而服务端对玩家的判据是 `IsWithinDistInMap(npc, INTERACTION_DISTANCE = 5.5)`（按边缘距离）。所以对话一直没发出，5 人在 5558–5581 之间来回走，300 s 后被判无进展。
- 修法（共享层，只放宽）：路线对话条目改用服务端的同一判据，删去 GOSSIP_DISTANCE。

### 阻塞 2：观察层误判卡住（realm 3）
- 路线进度只在领队走到节点时前进；抱团把坦克固定在营地，10 波加 Falric 约 530 s 原地不动，撞上 480 s 的 route stall 判据，在 Marwyn 刚开打时被中止。
- 修法（raidtest，仅观察层）：一只怪死亡（只认死亡，不认消失）把 route stall 时钟清零。原本要拦的"每次拉都脱战重置、永远打不死"的卡死，仍会触发。

### 刷波团灭（realm 1、2、5、7）：原因不止一种
- realm 1：坦克 681→689 s 从 19k 掉到 890，牧师满蓝（93%），公共冷却却用在驱散（优先级 40 > 危急快速治疗 32）和"给没满血的人套盾"（35）上；坦克有虚弱灵魂，盾都给了盗贼和萨满。被驱散的多是暗言术：痛 72319、冰霜射击 72269。
- realm 7：Falric 拖到 674 s，牧师 600 s 时只剩 1% 蓝。
- realm 5：法师/萨满 660 s 时只剩 5%/1% 蓝。
- 暂不动刷波打法（一次一个变量）；下一批 e219 只带两处阻塞修复（ws-hor-1209e）。

## e219（ws-hor-1209e：对话距离 + 击杀清零卡住时钟，17:30–17:56）

- 已结束 7 路全部零失败地打过 10 波、Falric、Marwyn、霜誓将军，打到逃亡起点 479，然后全部 no progress 中止。只有 realm 3 在 Falric 战死 2 人（492 s 盗贼、512 s 法师，都死于亵渎恐惧 72452：被恐惧跑散后不在群体治疗范围，25% 血停了 6 s）。
- 刷波打法与 g219b 完全相同，刷波存活却从 4/8 变成 7/7：方差很大，后面判断刷波相关的改动要按团灭率、看多批。
- 对话距离的修复不够，真正的阻塞是两个动作互相拉扯：
  - 路线条目 `wait 440`（王座触发点 5539.65, 2247.05，ms=25000）要求领队站在 3 码内满 25 s；
  - `hor escape keep up` 原本把"巫妖王在战斗中"当成逃亡开始。但对峙阶段巫妖王本来就在和吉安娜打，吉安娜跑到逃亡点 (5576.8, 2235.6) 后，离那个等待点约 38 码。领队一往西走到离她 15 码，就被拉回去，等待永远凑不满。领队在 5558–5577 之间来回走：推进 OK 53 次，跟上 OK 54 次。
- 修法：逃亡开始的判据改成副本里巫妖王的 boss 状态为 IN_PROGRESS（DATA_LICH_KING = 2）。脚本在对话时（EVENT_START_RUN → DATA_START_LK_FIGHT）设置这个状态，团灭后由 DATA_STOP_LK_FIGHT 复位。

## f219（ws-hor-1209f：逃亡判据改为巫妖王 boss 状态，17:58–18:21）：1/8，首次整本通关

| realm | 结果 | 时长 | 死亡 | 卡点 |
|---|---|---|---|---|
| 1 | 团灭 | 1340 s | 6 | 逃亡第 3 墙（754 s 法师先死一次） |
| 2 | 团灭 | 1278 s | 6 | 逃亡第 4 墙 |
| 3 | 团灭 | 641 s | 5 | 刷波 6–7 波 |
| 4 | 团灭 | 1279 s | 5 | 逃亡第 2 墙 |
| 5 | 团灭 | 1272 s | 6 | 逃亡第 3 墙 |
| 6 | 团灭 | 1237 s | 6 | 逃亡第 3 墙（670 s 萨满先死一次） |
| 7 | 团灭 | 1286 s | 6 | 逃亡第 3 墙 |
| 8 | **击杀** | 1316 s | 1 | 1249 s 盗贼死于憎恶顺劈 |

- 7/8 打过 10 波、Falric、Marwyn、霜誓将军进入逃亡；对话、逃亡开始都正常（`gossip item=0 Lady Jaina Proudmoore menu=11031 option=1001`）。团灭位置从刷波移到了逃亡。
- 逃亡伤害（7 路合计，按怪/法术/承受者）：憎恶 37069 呕吐 70181 打坦克 419k、顺劈 40505 打盗贼 375k / 坦克 275k；巫医 36941 暗影箭 70182 打坦克 310k、暗影箭雨 70184 全队约 830k；巫妖王 36954 冬日 69781 只在 realm 1、6 出现（合计约 290k）。
- 首个死亡：盗贼 4 次、萨满 / 坦克 / 牧师各 1 次。死前 8 s 的伤害来源：顺劈 + 呕吐（realm 5、8），冬日（realm 1、6），巫医暗影箭雨 + 顺劈（realm 2、4、7）。
- 憎恶的顺劈有 13–24 次/路没有打到坦克：憎恶在打非坦克，坦克没拉住。
- 牧师在冰墙阶段蓝量 56–99%，这次不是没蓝的问题；realm 4 坦克死前 10 s 牧师只放了一次愈合祷言（另查）。
- **位置**：第 2 墙之后，坦克离吉安娜的中位距离多为 40–135 码，队伍被拉散，萨满常常独自留在吉安娜身边。原因是 `hor escape keep up` 的触发条件：30 码内有正在战斗的本墙小怪时就地开打。小怪从巫妖王处刷出，往吉安娜跑，坦克在半路迎上去打；巫妖王带着冬日光环一路走过来，realm 1、6 离坦克最近 3–8 码。
- 下一批 g219c（ws-hor-1209g）只改这一条：离吉安娜超过 25 码时，即使在战斗中也继续跟上（小怪会跟着仇恨走）；15–25 码保持原规则，避免抖动。真人打法就是守在吉安娜的冰墙前等小怪过来。

## g219c（ws-hor-1209g：逃亡中离吉安娜 >25 码就跟上，18:27–18:52）：1/8

| realm | 结果 | 时长 | 卡点 |
|---|---|---|---|
| 1 | 团灭 | 713 s | 刷波（Marwyn 前） |
| 2 | 团灭 | 833 s | 刷波，法师/萨满 660 s 时 2%/1% 蓝 |
| 3 | 团灭 | 1291 s | 逃亡第 4 墙 |
| 4 | 团灭 | 871 s | 刷波 |
| 5 | 团灭 | 1339 s | 逃亡第 4 墙 |
| 6 | **击杀** | 1469 s | 刷波阶段萨满死 1 次（651 s，781 s 又记一次） |
| 7 | 团灭 | 1298 s | 逃亡第 4 墙 |
| 8 | 团灭 | 779 s | 刷波 |

- 刷波阶段从没触发过本批改动（0 次 `hor escape keep up`），4 路刷波团灭属于方差。各批刷波团灭：g219b 4/8、e219 0/7、f219 1/8、g219c 4/8。耐久（约 90%）和消耗品库存都正常。萨满背包里没有法力药水，属于补给范围，没动。
- 逃亡阶段改动生效：第 1–3 墙全队离吉安娜 5–23 码（f219 是 40–135 码），巫妖王再没靠近，第 4 墙之前 0 死亡（f219 是 7 路中 4 路在第 3 墙前后先死人）。现在 4 路逃亡全部打到第 4 墙：1 路击杀，3 路在第 4 墙团灭。
- 第 4 墙（3 憎恶、4 巫医、2 批食尸鬼）：伤害主要来自巫医暗影箭雨和憎恶；realm 3 法师 1170 s 时 0% 蓝。法师的回蓝手段都在正常轮转（宝石约 2 分钟、药水 1–2 分钟、唤醒 6–8 分钟），火法暴风雪逃亡阶段放 56–78 次。
- 暗影箭雨（70184，每个巫医每 9 s 一次，30 码内有玩家才放）每路落地 27–69 发，每发打全队。巫医身上的打断每路只有 6–12 次：职业打断只看自己当前目标，大家多半在打憎恶或食尸鬼。冷却能提供的次数：脚踢约 25 次、风剪约 40 次、法术反制约 10 次。
- 下一批 h219（ws-hor-1209h）只加一条：30 码内有巫医在读暗影箭雨时，用专用打断技能打断（复用魔导师平台的 `CastInterrupt`，urgency 0 不用昏迷类），优先级 ACTION_INTERRUPT+5，与魔导师平台相同。

## h219（ws-hor-1209h：打断巫医暗影箭雨，18:58–19:19）：2/8

| realm | 结果 | 时长 | 死亡 | 卡点 |
|---|---|---|---|---|
| 1 | 团灭 | 1292 s | 6 | 逃亡第 4 墙 |
| 2 | 团灭 | 1358 s | 5 | 逃亡第 4 墙 |
| 3 | 团灭 | 723 s | 6 | 刷波（639 s 法师先死） |
| 4 | **击杀** | 1389 s | 2 | 732 s 法师（刷波）、1302 s 盗贼（第 4 墙） |
| 5 | 团灭 | 1303 s | 6 | 逃亡第 4 墙 |
| 6 | 团灭 | 757 s | 6 | 刷波 |
| 7 | 团灭 | 1262 s | 6 | 逃亡第 4 墙 |
| 8 | **击杀** | 1325 s | 1 | 1267 s 盗贼（第 4 墙） |

- 打断生效：巫医身上的打断每路 18–22 次（f219/g219c 3–12 次），落地箭雨 18–40 发（27–69 发），箭雨伤害 63–102k（67–254k）。动作 OK 次数：盗贼 4、法师 4、萨满 7；FAILED 多为冷却或射程（读条期间触发器一直亮），失败后引擎继续执行下一个动作。
- 逃亡：6 路进入，2 路击杀，4 路团灭全在第 4 墙。首个死者都不是坦克，死前 10 s 的伤害：憎恶顺劈/呕吐打非坦克 7–15k、巫医厄运诅咒 70183（8.4k）、箭雨。
- 刷波（汇总 f219/3、g219c/1/2/4/8、h219/3/6）：6 路刷波团灭里 4 路首个死者是法师（570–751 s），死时有蓝。幽灵步兵 38173（13.2 万血）两只同时打法师，19.4k 血 2–3 s 打空，危急血线 25% 只剩一下的余量，寒冰屏障来不及。全员抱团 10 码内，坦克离步兵 2–3 码。
  - 脚本：幽魂激活 `SetInCombatWithZone` 后打最远的玩家。
  - 仇恨表（g219c/8 步兵 40）：564 s 坦克 6141 领先，565 s 法师 8619 反超，568 s 法师 22259；坦克的正义防御 561.5 s 刚给过法师（冷却 8 s），清算之手 562.3 s 嘲讽的是另一只。
  - 法师的仇恨来自 AoE（暴风雪、烈焰风暴）。playerbots 有 `threat` 策略（AoE 仇恨 ≥50% 坦克、或怪还没被坦克碰过时不放 AoE；当前目标 ≥80% 不放单体），但战斗中没有任何 bot 加这个策略。
- 下一批 i219（ws-hor-1209i）只加一条：HoR 策略给非坦克非治疗挂 `ThreatMultiplier`（治疗的群疗是 AoE 类型，排除）。预计也影响逃亡第 4 墙憎恶打非坦克。风险：DPS 的 AoE 受限、波次变慢、蓝更紧。

## i219（ws-hor-1209i：HoR 里 DPS 遵守仇恨，19:27–19:46）：1/8，已撤回

| realm | 结果 | 时长 | 卡点 |
|---|---|---|---|
| 1 | **击杀** | 1432 s | 2 死（法师 1315 s、盗贼 1354 s，逃亡第 4 墙） |
| 2、3、6、7、8 | 团灭 | 1324–1405 s | 逃亡第 4 墙（2、3、8 刷波阶段各先死 1 人） |
| 4、5 | 团灭 | 866、878 s | 刷波（首死盗贼 593 s、萨满 642 s） |

- 刷波变慢：Marwyn 开打 796–862 s（h219 761–807 s）；刷波时非坦克承伤 265–579k（h219 259–436k）、坦克 519–710k（329–504k）。刷波团灭 2/8，与 h219 相同。法师蓝量更宽裕，但总承伤上升。
- 逃亡：憎恶打非坦克的伤害 106–285k（h219 95–194k）；仇恨表采样中憎恶在坦克手上的比例 71–90%（h219 66–79%），其余时间在法师、萨满、牧师手上。没有改善。
- 按规则撤回（`run219-i219/hor-dps-threat-multiplier-reverted.diff`）；撤回后 playerbots diff sha 与 1209h 冻结值一致（52673b8a…）。
- 附带测量：逃亡阶段厄运诅咒（70183）伤害每路 0–62k，法师解诅咒 4–11 次，不是杠杆。

## 现状小结（截至 19:50）

- 当前候选二进制 ws-hor-1209h（h219 2/8）。五个改动均未提交：逃亡开始判据（巫妖王 boss 状态）、路线 gossip 距离、raidtest 击杀清零卡住时钟、逃亡跟上（>25 码）、打断巫医箭雨；另有早先的 AoeHealValues、刷波抱团、路线、219 名单与场景。MovementActions.cpp 的诊断 trace 提交前要撤回。
- 剩余卡点：刷波第 6–9 波（每批 2–4/8 团灭，首死多为被两只幽灵步兵秒的法师）和逃亡第 4 墙（逃亡场次大多在这里团灭）。两处都是总承伤和输出跟不上，单点改动（仇恨、诅咒、位置）已经覆盖了能量化到的机制。

## j219（ws-hor-1209j：刷波远程站到走廊，22:18–22:43）：2/8，保留

起因：自己看 h219 realm 3 回放（639 s）——抱团让全队站进怪堆，全员挂敌方冰霜陷阱光环（13810，半径 10），法师 0.7 s 内被步兵和烈焰风暴打死。毁灭之环（72323）以被选中的玩家为中心、半径 10 码（Spell.dbc），全队抱团时平均一次打 2.8 人。
改动：刷波时坦克和近战照旧（营地、3 码环）；法师、萨满、牧师站营地背离大厅中心 12 码的走廊里，横向相隔 5 码、牧师居中。`.raidtest los` 实测三点到营地及营地周围 10 码 16 个点视线全通。

| realm | 结果 | 时长 | 死亡 |
|---|---|---|---|
| 5 | **击杀** | 1413 s | **0** |
| 8 | **击杀** | 1297 s | 1（盗贼，逃亡） |
| 1 | 团灭 | 797 s | 刷波（法师 725 s 被寒冰射击 9.0k + 火球 9.9k 打死，站在自己的点上） |
| 2、3、4、6、7 | 团灭 | 1247–1337 s | 逃亡第 4 墙，刷波零死亡 |

| 指标（刷波段，非坦克） | h219 | j219 |
|---|---|---|
| 刷波团灭 | 2/8 | 1/8 |
| 刷波中死亡（非坦克）合计 | 11 | 5（全在 realm 1） |
| 毁灭之环人均命中 / 次 | 2.4–3.2 | 1.8–2.25 |
| 毁灭之环伤害 | 33–65k | 14–40k |
| 烈焰风暴伤害 | 21–59k | 13–35k |
| 刷波非坦克总承伤 | 259–436k | 235–440k（realm 1 外 235–323k） |

结论：刷波段改善，保留。剩下的主阻塞是逃亡第 4 墙（5/8）。

## k219（ws-hor-1209k：逃亡时输出先打巫医，22:45–23:10）：0/8，已撤回

依据：最后一道墙巫医伤害 175–199k，高于憎恶 113–146k，血量只有憎恶一半（94.5k / 189k），单体输出却大多打在憎恶上（约 2.57M 对 1.32M）。改动：非坦非治疗、当前目标不是巫医时切到 30 码内血最少的战斗中巫医。
结果：8 路全灭（realm 6 1425 s 逃亡），4 路倒在第 3 道墙（j219 为 0 路）；巫医存活最长 91 s（j219 52 s），憎恶最长 110 s（j219 68 s）；两路被巫妖王追上。realm 5 盗贼在第 3 道墙离坦克平均 15.4 码，牧师被憎恶近战打死。
判断：输出追着巫医跑，队伍拉散、换目标成本高，憎恶活得更久、打到治疗。撤回（`run219-k219/hor-witch-doctor-focus-reverted.full.diff` 为当时 HoR 目录全量 diff）；源码 diff sha 回到 j219（9ca9f0c2…），run.py 指回 ws-hor-1209j。

### 回放页"AI 空转"会把引导和公共冷却算进去

j219 realm 4/6 团灭卡写牧师崩盘前 15 s "AI 空转 13–14 秒"，核对 spell 行：同期护盾 ×5、苦修、愈合祷言 ×2、痛苦压制、全神贯注、恩赐，一直在出手。空转按每秒一次的 heal_actions 采样里 "no actions executed" 计数，引导（苦修）和公共冷却里的采样都会记成空转。看这一项要先核对 spell 行。坦克的"空转 7–8 秒"同理未核实；"嘲讽全在冷却 12–15 秒"是冷却表读数，可信。

## l219 — escape wall formation (ws-hor-1209l, kept)

Change: while Jaina stands at a wall the tank waits 12 yd back along her way (towards where the summons come from), the
others 2 yd behind her, spread 4 yd across; once summons are engaged, ranged and healer hold within 8 yd of their spot.
Why: JustSummoned gives each summon 1000 threat on the nearest player; with everyone on a ring around Jaina that was
usually a non-tank (user saw it in the replay).

Result: **6/8 kills** (j219 2/8). Deaths all at the last wall (5341,1773): kills had 1-2 deaths each (rogue 6/8),
realms 3 and 8 wiped there.

| metric (escape) | j219 | l219 |
|---|---|---|
| first summon hit on the tank, walls 1/2/3/4 | 4/7, 2/7, 5/7, 0/7 | 3/8, 4/8, 7/8, 2/8 |
| Cleave hits on priest+mage+shaman | 207 | 129 |
| Cleave hits on rogue | 148 | 202 |
| Vomit hits on priest+mage+shaman / rogue | 28 / 16 | 10 / 27 |
| last wall non-tank damage/s (median) | 3.8k | 2.9k |

Last wall still wrong: its summons rise 1-5 s after Jaina stops (first seen ~(5396,1837), 70 yd back), while the group
trails her by ~22 yd on the run (keep-up leash 15/25 yd; the priest stood wanding 1220-1224 s in realm 1) and is still
walking in, 25-45 yd behind her, between the summons and her. Next (m219): keep the formation while she runs.
Rogue in front of abominations (Cleave 202) is the variable after that.

Rogue Cleave (l219, all lanes): of 202 Cleave hits on the rogue, 185 had it in front of the abomination (by the 1 s
samples), 181 of those with the abomination on the tank. The rogue was hitting a witch doctor 112 times, a ghoul 35, another
abomination 29, the one cleaving it 9. "set behind" (shared, melee DPS) puts it behind its own target only: 683 OK,
4521 FAILED, 5204 PREREQ over the batch. So the fix is to keep it out of the front of abominations it is not
attacking, not to repair set behind.

## m219 — formation kept while Jaina runs (ws-hor-1210m, kept)

Change: the wall formation spot (tank 12 yd back, others 2 yd back) is used while Jaina runs too; the keep-up action
goes to the same spot. Result **6/8 kills** (realm 5 zero deaths; wipes realms 3, 7 at the last wall).

| metric | l219 | m219 |
|---|---|---|
| first summon hit on the tank, walls 1/2/3/4 | 3/8, 4/8, 7/8, 2/8 (16/32) | 7/8, 8/8, 3/8, 5/8 (23/32) |
| Cleave on priest+mage+shaman / rogue | 129 / 202 | 126 / 199 |
| last wall non-tank damage/s (median) | 2.9k | 2.75k |
| rogue deaths | 6/8 lanes | 7/8 lanes |

First contact improved overall (wall 3 worse: the rogue was first 3 times); last-wall damage unchanged. The rogue's
Cleave is now the largest non-tank item. Next (n219): melee in front of an abomination they are not attacking switch to
it, so "set behind" takes them behind it.

m219 wipes reviewed in the replay (realms 3, 7, both last wall): collapse window damage 61-64% witch doctors, 36-37%
abominations; 3-4 summon groups opened in the last 30 s, 2-3 of them overlapping; realm 7 had a full-health abomination
on the shaman. The last wall's problem is also total witch doctor damage and overlap, not only first contact.
Last wall schedule (halls_of_reflection.cpp EVENT_LK_SUMMON, currentWall 3): abomination 0 s, witch doctor 0.1 s, ghouls
1.2 s, witch doctor 5.3 s and 6.4 s, ghouls 12.5 s, abomination 16.5 s, witch doctor 16.6 s, abomination 17.7 s. The
overlap is scripted: the second half arrives while the first is still up.

## n219 — melee switch to an abomination they stand in front of (ws-hor-1210n, reverted)

Result **4/8 kills** (m219 6/8): realm 3 wiped in the waves (739 s, before any abomination), realms 1, 2, 7 at the last
wall. Rogue Cleave 199 -> 143 only, rogue still died in all 7 lanes that reached the last wall; last wall non-tank
damage/s median 3.0k (m219 2.75k). "hor attack abomination" OK 628 times (~80 a run): the rogue kept being pulled off
it again and switched back. Reverted; the diff with the interrupt work on top is in
run219-n219/playerbots-n219-plus-interrupt-wip.full.diff.

Witch doctor damage by spell (m219, per run): volley 55-127k, Shadow Bolt 43-102k, Curse of Doom 8-60k, melee 29-55k.
Curse of Doom (70183) is a curse (dispel 2), 10 s, one 9000 tick at the end, instant cast; the mage already removes
21-31 a run, 1-9 land. Volley and Shadow Bolt: 2 s casts, interruptible. At 108 last-wall volley starts (1 s samples)
the rogue's Kick was on cooldown 46, short of energy 28, out of melee 28, able 6; the mage's Counterspell on cooldown 63,
self casting 12, able 32; the shaman's Wind Shear on cooldown 66, self casting 18, out of reach 8, able 16. Interrupts
on the same caster within 1.5 s: 1 in 8 runs.

## o219 — one interrupter a volley (ws-hor-1210o)

Change: class interrupts (kick / wind shear / counterspell and "on enemy healer" variants) are off during the escape;
each volley goes to the first of shaman, rogue, mage with its interrupt ready and the doctor in reach, not casting
itself; the others hold theirs unless the cast is under 800 ms from landing. Debug line hor-volley-interrupt logs each
attempt (cast, time left, distance, self casting). Base is m219 (n219 reverted).

n219 realm 3 wave wipe, reviewed in the replay: Marwyn's waves at the door corridor, mage died first at 628 s to a
Tortured Rifleman's shots, tank at 690 s, collapse 11:30-12:18; damage in the window wizard 29%, rifleman 22%, ghostly
priest 15%, mercenary 14%, non-tank 78%. Unrelated to the escape changes; wave wipes stay at ~1 in 8 batches (j219 1/8).

o219 result: **3/8 kills** (realm 6 zero deaths); realm 1 wiped in the waves (708 s), realms 3, 4, 5, 8 at the last wall.
Volleys landed a run (median) ~11 -> ~7; volley damage on the party ~110k -> ~59k; Shadow Bolt not higher (~64k -> ~50k);
doubles 0. Last wall, first 90 s, per lane: non-tank damage 194k -> 159k, tank 177k -> 119k; yet the first death came
earlier (26-40 s after Jaina stopped, m219 31-43 s). Bug: the readiness check skipped channels, so a mage channelling
Blizzard was assigned and failed every tick ("has current channeled spell": 20-44 a run) while the shaman and rogue
held theirs until 800 ms before the volley landed. Replays (realms 4, 5): up to 4 / 8 summons on non-tanks at the
collapse, an abomination on the shaman while the tank was on a witch doctor; damage split ~50/50 witch doctors and
abominations. The kill drop (6/8 -> 3/7 escape-reaching) is within the batch-to-batch spread but not explained by the
witch doctor numbers, which all went down.

## o219b — channels count as busy (ws-hor-1210o2)

Fix only: GetHoRVolleyInterrupter treats a member channelling (Blizzard) as not ready, so the volley goes to the next.

o219b result: **3/8 kills** (realm 3 zero deaths; 1 two deaths, 4 one death); realm 6 wiped in the waves (rogue 669 s
to Tortured Riflemen, mage 735 s to Phantom Mage and footmen, replay checked), realms 2, 5, 7, 8 at the last walls.
Volleys landed 6-15 a run, about as o219. o219 + o219b = 6/16 kills against l219 + m219 12/16: the interrupt
assignment cut the volley damage but not the wipes. **Reverted** (`run219-o219b/playerbots-o219b-interrupt-reverted.full.diff`);
the playerbots diff sha after the revert is m219's (1f7cc89f...).

### Why the tank loses the last-wall summons (m219 + o219, 120 s after Jaina stops)

Samples with a summon on a non-tank: 68% had been on the tank before; the tank within 10 yd in 49%; the victim
first on the threat list in 88%, the tank second at 50-90% of it in most of the rest. Both taunts on cooldown in 66%
(the failures are "not has cooldown", not targeting). Damage on the summons: abominations tank 19% / shaman 45% /
mage 28%, witch doctors 21/32/32, ghouls 21/18/31 (+ rogue); half the tank's is Consecration, Hammer of the
Righteous 0-3 casts in 120 s (last in the default rotation). All 149 summons of the first 11 s opened on the tank;
62 of 136 later ones opened on a non-tank, while the tank held the earlier groups.

## p219 — escape Hammer of the Righteous (ws-hor-1210p, m219 base)

Paladin tank in the escape, hammer ready, target in melee and another attacker within 8 yd of it: class
"hammer of the righteous" at 51 (under Consecration 52, over tank assist 50). Metrics: hammer casts at the last
wall, tank share of damage on the summons, summon samples on non-tanks, Consecration casts (must not drop: the
2026-09-17 Anub'arak try at 51 cost Consecration 11%), kills and deaths.

p219 result: **2/8 kills** (realm 5 one death, realm 8 three); realm 3 wiped in the waves (mage 666 s to a Phantom
Mage in the melee pack, tank 777 s; replay checked), the other five at the last walls. Escape casts per run, m219 ->
p219: hammer 5-10 -> 15-19, Consecration 15-22 -> 13-16, Holy Shield 21-27 -> 18-23, Shield of Righteousness 10-19
-> 6-9; summon samples on non-tanks 5-9% -> 8-19%. The hammer took the GCD the other three needed, as at Anub'arak in
September: the tank's GCD is the limit, not the rotation order. **Reverted**
(`run219-p219/playerbots-p219-hammer-reverted.full.diff`); playerbots diff sha back to m219's (1f7cc89f...).

## m219b — m219 binary again (ws-hor-1210m), baseline check

o219, o219b and p219 got 3, 3 and 2 kills; l219 and m219 6 each. Same binary and source as m219, to see whether
6/8 is the baseline or a good draw before the next change is judged against it.

m219b result: **6/8 kills**, as m219 (realm 6 zero deaths; 2, 7 one death; 4, 5 two; 8 three). m219 + m219b = 12/16:
the baseline holds, and o219 (3), o219b (3) and p219 (2) were worse than it, not a bad draw. Deaths: all escape ones
at the last two stops (wall 5 = (5341,1773) in escape.py's count, realm 8 at wall 4); rogue in 6 of 8 lanes, shaman
in 6; the two wave deaths were the mage (realms 2, 7, 644-690 s). Wipes: realms 1 and 3, both at the last wall.

### m219b realm 1 last-wall wipe (user's replay read, data checked)

The priest stood still at (5347,1778), 14.6k/19.9k. 1292-1294 s the tank fought 16 yd in front with three
abominations on it (15-17 yd from the priest); at 1293.4 its "hor escape keep up" ran (it had chased to ~25 yd
from Jaina / the Lich King's side) and it walked back toward its spot: 8.4 yd from the priest at 1295, 3.8 at 1296,
the abominations 5-6 yd from her. Cleave 4.2k (1295.0), volley 4.2k (1295.2), Cleave 3.9k (1295.6): dead; the rogue
0.9 s before. Over l219 + m219 + m219b (24 last walls): Cleave on non-tanks rogue 700k, mage 333k, shaman 287k,
priest 203k, 78% of it within 10 yd of the tank; the priest within 10 yd of the tank 20% of the last wall and over
8 yd off her spot 40%. The formation (tank 12 yd back, the rest 2, same line, 8 yd fight slack) leaves 10 yd.

My earlier "summons on non-tanks" metric counted only the summons' own victims, so splash Cleave on the back row,
with the abomination on the tank, never showed in it.

## q219 — tank 16 yd back, back row 3 yd fight slack (ws-hor-1210q, m219 base)

One idea (separate the tank from the back row at the walls), two constants. Metrics: last-wall Cleave on mage,
shaman and priest (24-run baseline 823k, ~34k a run), priest-tank distance under 10 yd share (20%), kills, deaths.

### q219 result: 5/8 (realms 1, 2, 3, 6, 7; realms 2 and 3 zero deaths)

| batch | kills | last walls | Cleave on mage+shaman+priest | per run | priest within 10 yd of tank | deaths after 900 s / runs |
|---|---|---|---|---|---|---|
| m219 | 6/8 | 8 | 251k | 31.4k | 27% | 21 / 8 |
| m219b | 6/8 | 8 | 158k | 19.7k | 26% | 20 / 8 |
| q219 | 5/8 | 7 | 180k | 25.7k | 7% | 14 / 7 |

(Window: from the priest first within 20 yd of Jaina's last stop to the end; scratchpad lastwall.py.)
The change did what it says (priest near the tank 26% -> 7%) but Cleave on the back row did not drop: it does not
come mainly from the tank standing near the priest. Wipes (wipe_trace.py + replay, each checked):
- realm 8, wave (763 s): the mage at 670 s (Frostbite DOT, two Ice Shots 6k each from Tortured Riflemen aimed at
  him), then the tank at 763 s; unrelated to the change.
- realm 4, last wall: an abomination and two witch doctors peeled onto the shaman (1265-1267 s, the tank on ghouls);
  righteous defense at 1268, then the tank walked 12 yd to them ("reach melee", 1269-1277), bringing the pack onto
  the shaman; dead at 1277.6 to Curse of Doom 15.9k (DOT), Shadow Bolt cast at him 8.8k, melee 7.9k.
- realm 5, last wall: the tank died first (1292 s) under three abominations and four witch doctors, all hits
  targeted (Shadow Bolt 13.8k, Vomit Spray 12.5k, Cleave 8.6k); the priest 19-21 yd away cast without pause
  (shield, abolish disease, Penance, Flash Heal), 36k healing on the tank in the 15 s, mana 67%.
Decision: kept as the base for now (not worse, removes the m219b realm 1 mechanism); an independent read of the four
last-wall wipes (m219b 1, 3; q219 4, 5) is running before the next change.
wipe_trace.py now labels hits from Spell.dbc: DOT, TARGETED, SPLASH (area/chained), CAST (single-target at him).

## r219 — q219 rerun with a formation-trigger trace (ws-hor-1210r, no behaviour change)

Independent read (subagent, four last-wall wipes) and my check: in the three wipes I looked at (q219 r4, m219b r1, r3)
the mage's last "hor escape formation" execution is thousands of log lines before the end; in the four clean last walls
it runs to the end. q219 r4: the mage stopped at (5373.9,1797.0) at 1249 s while Jaina walked on to her stop
(5340.6,1772.8) at 1252, and stood there 41 yd from her until the wipe, casting Flamestrike/Blizzard; neither
"hor escape formation" nor "hor escape keep up" appears among its fired triggers again although the witch-doctor
volley trigger of the same strategy does. Code reading does not explain it (the priest's formation keeps firing), so
this batch logs, once a second per non-tank, why the formation trigger returned what it did (Lich King and leader
distances, boss state, spot distance, slack, engaged). Doubles as a second q219 sample.

### r219 result: 1/8 (realm 8), and the cause of the stranded mage

Same behaviour as q219, server tick unchanged (1.34-1.39 ms average per realm, as m219b/q219). q219 + r219 = 6/16
against m219 + m219b = 12/16; first death after 1150 s: tank 4 and priest 2 of 13 with the tank 16 yd back, never the
tank in l219/m219/m219b (24 runs). The tank alone in front takes everything. q219 reverted (constants back to 12 and
8; archived run219-r219/HoRTriggers-q219-reverted.h).

The trace answers the stranded mage. r219 realm 3: from 1226 to 1258 s the mage's formation trigger returned
"no-escape" with the Lich King 201-219 yd away (GetHoREscape found him with a 200 yd FindNearestCreature), the leader
40.5 yd off; at 1261 he came within 200 yd, the trigger fired, and the mage walked 36 yd to her spot in 5 s. Bots up
front lose formation and keep-up at the last wall whenever he trails by over 200 yd.

## s219 — escape Lich King by instance guid (ws-hor-1210s, m219 base)

One change: GetHoREscape takes the Lich King from the instance (GetGuidData(DATA_LICH_KING), registered in its
ObjectData) instead of a 200 yd search. Expected: no stranded non-tank at the last wall. Metrics: non-tank median
distance to Jaina's last stop over the first 25 s (lastwall: mage 25+ yd in 11 of 16 m219/m219b walls), kills, deaths,
first death role. The trace was removed with the revert.

### s219 3/8, s219b 7/8 (same binary ws-hor-1210s)

| batch | kills | wave wipes | escape wipes | back-row Cleave /run | deaths after 900 s |
|---|---|---|---|---|---|
| m219 + m219b | 12/16 | 0 | 4 | 31.4k / 19.7k | 41 |
| s219 + s219b | 10/16 | 3 | 3 | 24.7k / 9.9k | see below |

Escape walls won 10 of 13 (m219 12 of 16). s219's three wave wipes (679-770 s) never ran an escape action (identical
code path to m219; realm 3: two Marwyn waves overlapped, a mercenary shadowstepped the priest). Last-wall non-tank
median distance to Jaina's stop: mage 4-6 yd in all 13 (m219/m219b: over 25 yd in 11 of 16). Kept.

Remaining deaths (s219b): the rogue in 6 of 8 runs at the escape (1180-1322 s), every one splash from abominations
attacking the tank: realm 1 Cleave 26k (100%), realm 8 Cleave 35.7k + volley 12.9k, realms 2, 4, 6, 7 Cleave/Vomit
Spray 60-100%. Realm 5 (the wipe): the tank walked 18.5 yd onto the priest with an abomination, Vomit Spray 15.8k +
Curse of Doom 8.4k. Cleave/Vomit hits on the rogue by angle from the abomination's facing: 0-30 deg 69, 30-60 39,
60-90 54, beyond 90 16 (s219b; m219b alike); the rogue stands inside an abomination's front half within 8 yd 24% of
the escape's last part. "set behind" works only off the rogue's own target (a ghoul or doctor) and fails 85%.

## t219 — melee steps behind an abomination facing it (ws-hor-1210t, s219 base)

One change: "hor abomination front" (a melee non-tank within 10 yd inside the front half of an in-combat abomination
not attacking it) -> "hor abomination behind" (ACTION_RAID + 2, forced move to its back in melee contact; nothing when
the clipped spot is under 1 yd away). Metrics: Cleave/Vomit Spray on the rogue and its angle histogram, rogue share
inside an abomination's front half (24%), rogue deaths (6 of 8), kills, deaths; "hor abomination behind" OK count per
run and rogue movement (n219's jitter).

### t219 result: 7/8, four with zero deaths (realms 1, 4, 5, 6)

Rogue deaths 6 of 8 (s219b) -> 1 of 8. Abomination Cleave/Vomit hits on the rogue within 90 deg of its facing 162 -> 52;
the rogue inside an abomination's front half 24% -> 10% of samples after 1100 s. "hor abomination behind" OK 28-46
logged a run (the tick log is sampled), no jitter seen in the rogue's track. Other deaths: realm 3 rogue (1232 s, ran
16.6 yd in onto the tank's pack: Cleave/Vomit splash), realm 8 shaman (1226 s, volley 17.7k + Curse of Doom 10.4k),
realm 7 mage in the waves (728 s, Phantom Footman). Wipe realm 2 at the last wall (1388 s): the wall's summons went
straight to the back row, 8 on non-tanks at 1381 (replay), three abominations on mage/shaman/priest; the mage died
to a targeted Cleave 18.4k. Kept; t219b reruns the binary.

### t219b result: 7/8, four with zero deaths (realms 1, 2, 6, 7) — t219 + t219b 14/16, 8 zero-death

Deaths (wipe_trace on each): realm 3 wipe at the last wall (shaman 1291 with Reincarnation, again 1293, priest 1293,
rogue 1294, tank 1304, mage 1305); realm 4 shaman (1295, 1312) and rogue (1308); realm 5 rogue (1325); realm 8 mage
(1255). Of the 11, 9 are mostly abomination Cleave/Vomit Spray splash, now on the ranged and the priest as much as the
rogue: they stand ~10 yd behind the tank, in line with abominations that face it (Vomit Spray 70176/70181: cone,
radius 10; Cleave 40505 chains to a second target). Twice the tank walked onto them (+6.0, +16.8 yd).

## u219 — ranged and healers step out of an abomination's front (ws-hor-1210u, t219 base)

One change: the t219 trigger also covers ranged and healers within 12 yd of an abomination's front half (not its
victim); they move straight away from it to 13 yd (forced). Metrics: Cleave/Vomit Spray on mage, shaman, priest;
their deaths; kills; zero-death runs; healer casting time lost to the moves (heals on the tank).
t219 sources archived in run219-t219b/ (HoRTriggers.t219.*, HoRActions.t219.cpp).

### u219 result: 5/8 — all five escapes won, three wave wipes

Escape: 5 of 5 won (t219 7 of 8, t219b 7 of 8). Abomination damage on mage/shaman/priest after 1100 s: t219 309k,
t219b 415k (8 escapes each), u219 106k (5). Escape deaths: one (realm 8 mage, 1331 s). Zero-death runs: 2, 3, 6.
Wave wipes (the change never runs there: abominations only): realm 1 tank first (751 s, footmen/priest/mage melee and
casts all on him), realm 4 priest (672 s, Phantom Footman melee 24.4k), realm 7 priest (678 s, footman melee 9.6k +
rifleman Ice Shot 5.7k); realm 5's mage died at 630 s to footman melee 16k. Phantom Footmen on the healer or mage are
now the leading cause (also s219's three wave wipes and t219 realm 7's mage).

### u219b result: 7/8, all seven kills with zero deaths — u219 + u219b: 12/16, escapes 12 of 13

Wipe realm 7 at the last wall: the tank cast Divine Shield at 1257 s; at 1258 two abominations and four witch doctors
were on the mage (dead 1264.9: Cleave 17k, doctor melee 6.9k, volleys 9.2k), the collapse followed. A tank's immunity
suppresses its threat (ThreatReference::ShouldBeSuppressed: victim immune to the owner's melee school), so everything on
it turns to the group. Tank Divine Shield by run: none in m219/m219b; s219 r3 (646 s), r7 (1267); t219 r2 (1379);
t219b r3 (1284); u219 r4 (658), r7 (662); u219b r7 (1257) — 7 of 7 wiped, 7 of the 10 wipes in those 48 runs, each
time the first non-tank death 8-16 s after the shield (waves and escape alike).

## v219 — tank paladin in a group: Divine Protection, not Divine Shield (ws-hor-1210v, u219 base)

Shared paladin layer: CastDivineShieldAction::isUseful is false for a tank in a group of 2+; TankPaladinStrategy adds
"critical health" -> "divine protection" (ACTION_EMERGENCY). Lay on Hands (EMERGENCY + 1) is unchanged. Needs a
cross-dungeon regression before merging (every paladin tank). Metrics: tank Divine Shield casts (0 expected), Divine
Protection casts, tank deaths, wipes, zero-death runs.

### v219 result: 6/8 — tank Divine Shield 0 casts (Divine Protection 9), escapes 6 of 7

Kills 1, 2, 3, 5, 7, 8 (zero deaths: 1, 2, 7, 8). Deaths, each traced:
- realm 6 escape wipe: the priest died at 1269.4 (Cleave/Vomit splash 18.9k, volley 4.3k). The u219 ranged step
  ("hor abomination behind", forced) moved her away from an abomination tanked by the tank, again each time it followed
  him; "hor escape formation" (combat priority) was refused each tick behind the forced move (dist to her spot 9 -> 22
  yd), so she ended 20 yd off the stop, in the next summons. Only run of 21 escapes since u219 with a back-row bot
  >18 yd off the stop for longer than the post-kill run-out (20 s vs 0-8 s).
- realm 3 rogue (1266): Cleave splash 15.5k + volley + Curse of Doom, at the last wall (kill).
- realm 4 wave wipe at Falric (589-631): the priest out of mana (2-6k of 23k from 560 s), heals impossible; shaman
  sat at 6.2k hp for 15 s and died to Defiling Horror.
- realm 5 mage (700, waves): rifleman Ice Shot 9.4k + Phantom Priest melee 9.3k (kill).

## w219 — ranged abomination step stays inside the escape leash (ws-hor-1210w, v219 base)

One change: the ranged/healer abomination step is skipped when its destination is more than HOR_ESCAPE_FIGHT_LEAVE (8
yd) from the bot's escape spot. Metrics: back-row seconds >18 yd off the last-wall stop, abomination damage on the back
row, escape deaths, kills, zero-death runs.

### w219 result: 8/8 kills — first full batch; six with zero deaths

Tank Divine Shield 0 (Divine Protection 11). Back-row seconds >18 yd off the stop: only the post-kill run-out (6-8 s
per bot, as every kill run); abomination damage on the back row after 1100 s 137k. Deaths:
- realm 3 rogue (1263.7, last wall): Cleave splash 23.8k + volley 8.8k. Three abominations on the tank; the rogue
  oscillated 2-8 yd every other second between "hor abomination behind" (destination 5.5-14.7 yd off, one abomination's
  back) and his melee target in front of another, inside the pack.
- realm 4 shaman (633, waves): Phantom Footman #42 on him 627-632 (10.6k) plus Ghostly Mage Frostbolt/Frostbite 16k;
  the tank's Righteous Defense at 628 went on another member (footman #41 left the mage, #42 stayed on the shaman).

### w219b result (same binary): 7/8, six with zero deaths — w219 + w219b 15/16, 12 zero-death

- realm 5 escape wipe at the last wall: mage first (1312.2: Vomit Spray splash 9.6k, volleys 13.2k, Cleave splash
  5.0k); the tank closed 21.8 yd onto him in the 15 s before. Not yet stepped through on the replay.
- realm 6 rogue (1324.2, kill): Vomit Spray/Cleave splash 18.9k; he closed 11.7 yd on the tank's pack.
Paused here at the user's request (laptop lid). Next candidates: tank walking onto the back row at the last wall
(t219b realm 3/4, w219b realm 5), melee jitter between several abominations (w219 realm 3), wave taunt capacity.

## Cleave reaches 10 yd round its victim, not 5 yd from the abomination (12-10 evening, user: no Cleave on ranged)

User requirement: whatever the positions, Abomination Cleave must not reach ranged or healers (metric: zero hits).
Abomination hits on mage/shaman/priest in w219 + w219b escapes: abomination on the tank and the tank closed the gap 53
hits (163k), on the bot itself 14 (37k), the bot closed 13 (34k), splash while it was on another back-row bot 7 (22k).
Many Cleave hits landed with the abomination 8-23 yd from the bot. Cleave 40505 is DmgClass 2 (melee) with 2 chain
targets: Spell::SearchChainTargets takes the second within 10 yd of the first target (its victim), in the caster's front
half, however far from the caster. Over t219-w219b, Cleave hits on the back row with the abomination on someone else:
96% in its front half, 5-12 yd from its victim (peak 8-11). The formation keeps them 10 yd from the tank's spot, inside
that reach. The u219 ranged rule measured from the abomination itself (12 yd), the wrong centre.

## x219 — ranged/healers keep 12.5 yd off an abomination's victim (ws-hor-1210x, w219 base)

One change: the ranged/healer branch of "hor abomination front" fires when an abomination (not on them) has them in its
front half and its victim within 12.5 yd of them; they step straight away from the victim to 14 yd (forced, still
within the 8 yd escape leash, collision clipped from their own position). Melee unchanged. Metrics: Cleave/Vomit hits on
mage/shaman/priest by class (target 0), escape deaths, kills, zero-death runs.

### x219 result: 8/8 kills, seven with zero deaths — Cleave on the back row not reduced

The controller died at ~1250 s on one read-only query (5 retries, 1 s apart; MySQL logged nothing, 66/151 connections
used); the servers ran on. recover_close.py (this directory) closed every realm with run.py's own steps (finished_at,
pmon, server exit, logs/events/rosters, config and pmon restore); CLOSED lines appended to run219-x219.log.
Deaths, realm 4 only: shaman 1313.8 (the tank closed 17.5 yd onto him: Cleave/Vomit splash 19k, Curse of Doom 9.7k,
doctor melee 9.2k), rogue 1336.6 (Cleave splash 40k, walked 5.9 yd in), shaman again 1342.1 (Cleave splash, standing
8.7 yd from the tank for 30 s). Cleave hits on the back row in escapes: w219 52 (137k), w219b 33 (101k), x219 42 (137k).
By cause in x219: tank closed 27 (97k), on the bot 7, bot closed 7, on another back-row bot 3. The ranged step fired,
but in realms 4-6 most attempts were refused silently by the 8 yd leash (realm 4: 129 of 144 failures): with the tank
on top of the back row, 14 yd off him is out of the leash.

## y219 — escape tank does not reach melee onto ranged/healers (ws-hor-1210y, x219 base)

One change, the user's "tank does not walk to the ranged": HoRTankKeepOffRangedMultiplier zeroes "reach melee" for the
tank at an escape wall (summons engaged) when his current target is within 12.5 yd of a live ranged/healer. Taunts and
Avenger's Shield bring those over. Metrics: Cleave/Vomit hits on the back row by cause (target 0), time mobs spend on
non-tanks, kills, zero-death runs.

### y219 result: 8/8 kills, seven with zero deaths — Cleave on the back row 42 -> 14 hits

Escape Cleave hits on mage/shaman/priest: w219 52 (137k), w219b 33 (101k), x219 42 (137k), y219 14 (53k): tank closed 8
(35k), on the bot 3, on another back-row bot 2, bot closed 1. One death: realm 1 rogue 1306.6 (Cleave splash 13.9k +
Vomit Spray 10k), moving 4-8 yd every second among the tank's pack (as w219 realm 3).
Rogue deaths since t219b: t219b r4, r5; v219 r3; w219 r3; w219b r6; x219 r4; y219 r1 — the most common death left.

## z219 — escape melee do not reach into another abomination's Cleave jump (ws-hor-1210z, y219 base)

One change: HoRMeleeKeepOutOfCleaveMultiplier zeroes "reach melee" for non-tank melee at an escape wall when their
target stands within 12.5 yd of another abomination's victim and in that abomination's front half (HoRInCleaveJump).
Metrics: rogue Cleave/Vomit damage and deaths, rogue movement per second at the walls, back-row Cleave hits, kills.

### z219 result: 8/8 kills, six with zero deaths

Abomination damage on the rogue in escapes: y219 107 hits (423k), z219 80 (282k). Back-row Cleave: 14 -> 22 hits
(on the bot 9, tank closed 9, bot closed 3). Deaths: realm 1 rogue 1299.2 (volley 19k, Curse of Doom 17k, Cleave 4k),
realm 7 rogue 1342.9 (Cleave/Vomit splash 20k, volley 7.8k; he closed 13.4 yd), realm 7 mage 715 (waves: Phantom
Priest and Spectral Mercenary melee). The rogue still moved 6-8 yd every second: the mover is "hor abomination behind"
itself (destinations 6-16 yd away): its melee trigger is "in front of an abomination within 10 yd", in or out of the
Cleave jump, and the back it runs to can be in another one's front.

## aa219 — melee abomination step on the Cleave-jump geometry (ws-hor-1210aa, z219 base)

One change: melee use the same trigger as ranged (an abomination's victim within 12.5 yd and the bot in its front
half); they go to the nearest abomination back (within 15 yd) outside every Cleave jump, else step 14 yd off the
victim like ranged (leashed). Metrics: rogue moves per second at walls, abomination damage on the rogue, deaths.

### aa219 result: 8/8 kills, five with zero deaths — abomination damage on the rogue 423k -> 282k -> 211k

Back-row Cleave in escapes: 18 hits (on the bot 9, tank closed 9). Deaths:
- realm 2 mage 706.7 and realm 6 mage 716.6 (waves; also z219 realm 7 mage 715): a Phantom Footman on the mage 7 s
  (16-24k melee); the tank's Righteous Defense went to the shaman, Hand of Reckoning to a mercenary, and the tank
  moved 6-7 yd every second between "hor wave stack" and his targets. The mage was casting Blizzard.
- realm 2 rogue 1319.7: walked 19.7 yd in; volleys 25.6k, Vomit Spray/Cleave targeted 13.7k.
- realm 8 shaman 1233.2: an abomination on him (Cleave 3.6k), volley 10k, Curse of Doom 8.7k, 19 yd from the tank.

## ab219 — meleed ranged/healers walk to the tank (ws-hor-1211ab, aa219 base)

The user's "被打的远程走向T": "hor meleed ranged" (waves and escape) fires for a ranged/healer with a live attacker in
melee range on them and the tank alive 5-40 yd away; "hor ranged to tank" (ACTION_RAID + 3.5: over formation, wave
stack and the abomination step, under keep up) drops their cast and walks to 2.5 yd from the tank on their side, forced.
Coupled: the tank keep-off multiplier no longer applies to a target within 8 yd of the tank. Metrics: seconds an add
melees a ranged/healer, deaths of mage/shaman/priest in waves and escape, back-row Cleave hits, kills.

### ab219 result: 6/8 kills, two escape wipes — waves fixed, escape made worse

Waves: zero deaths (aa219 2, z219 1, all mages ~710 s). Escape: back-row abomination hits "on him" 9 -> 32,
"tank closed" 9 -> 33. Realm 2: the tank died at 1338 under three Witch Doctors (Shadow Bolt 14k, volley 10.7k) and two
abominations, the shaman walking to him 12 times in its last minute. Realm 6: the shaman stood 10.7 yd from the tank
for 14 s out of mana (4.5k/21.9k), taking 27.7k Cleave splash: "hor abomination behind" failed 64 times on the
formation leash, the tank standing on his spot. Both escape parts backfire: walking to a tank who stands in Cleave puts
them in it, and letting the tank take targets within 8 yd of himself lets him creep onto the ranged.

## ac219 — meleed ranged/healers walk to the tank in the waves only (ws-hor-1211ac, aa219 base)

ab219 without its escape half: "hor meleed ranged" needs a wave boss state; the tank keep-off coupling is removed.
Metrics: wave deaths, escape numbers back to aa219 (back-row Cleave 18), kills.

### ac219 result: 7/8 kills, one escape wipe; zero wave deaths again

Waves: zero deaths in ab219 and ac219 (mage ~710 s in z219, aa219 x2) — the wave half of "walk to the tank" holds.
Escape: "hor ranged to tank" never fired there (last line before the escape began). Back-row abomination hits "on him"
35, 25 of them the realm 3 shaman; other realms as aa219. Abomination damage on the rogue 148k (aa219 211k).
Deaths: realm 5 wipe from the priest (1265, volley 15.5k + Curse of Doom 8.4k at 23.7 yd from the tank), then the tank
(Witch Doctor Shadow Bolt 14k, Cleave 9.8k); realm 3 tank 1336 (Witch Doctor Shadow Bolt 29k, Curse 13k, Cleave 11.8k);
rogues realms 1 and 6 (Cleave/Vomit splash plus volleys).

Witch Doctors are now the larger killer: escape damage on the group by spell (aa219 / ac219, eight runs): Shadow Bolt
Volley 1056k / 933k, Vomit Spray 794k / 830k, Cleave 708k / 704k, Curse of Doom 572k / 540k, Witch Doctor melee
275k / 310k, Shadow Bolt 244k / 255k: Witch Doctors 2.1M, abominations 1.5M. A doctor lives a median 31-32 s (volley
every 9 s, so three each; 8-16 land per run); abominations 42-44 s. Interrupts cannot keep up: kick 10 s, wind shear
6 s, counterspell 24 s against three or four doctors casting every 9 s ("hor interrupt volley" 13 OK, 339 failed in
realm 5). Damage split: abominations 47%, doctors 34%, ghouls 19%. Mage 84% Blizzard/Flamestrike (priority cannot move
it); shaman about half single-target, Lightning Bolt 79% and Lava Burst 81% on abominations; the rogue a little.

## ad219 — the tank skulls the weakest Witch Doctor in the escape (ws-hor-1211ad, ac219 base)

As players kill Witch Doctors first. The tank (one bot, so one marker) puts the skull on the lowest-health in-combat
Witch Doctor within 40 yd while the skull is not on a living one (sticky, no switching); "dps target" takes the skull
(RtiTargetValue), so "dps assist" moves the damage dealers with it; the tank's own target takes the skull only when that
doctor hits a non-tank. Priority ACTION_INTERRUPT + 4. Metrics: doctor lifetime, landed volleys per run, Witch Doctor
damage on the group, abomination lifetime (cost), rogue standing idle on an unreachable skull, deaths, kills.

### ad219 result: 8/8 kills, seven with zero deaths, zero escape deaths

Witch Doctor median life 32 s -> 16 s; landed volleys per run 8-15 -> 3-14; Witch Doctor damage on the group in
escapes 2.04M -> 1.11M. Cost: abomination median life 42 s -> 46 s. The tank marked 9 doctors per run. Back-row Cleave
in escapes: 22 hits (tank closed 9, on him 6, he closed 5, on others 2), no death from it. One death: realm 7 mage at
678.6 s in the waves, 12.2k to 0 in 0.3 s (Phantom Mage Frostbolt 5.7k, Phantom Footman melee 5.2k as it reached her,
Frostbite 2k); no melee on her before, so "hor ranged to tank" could not fire. One wave death in 24 runs (ab-ad).

## ad219b — same binary, rerun

### ad219b result: 8/8 kills, six with zero deaths

Witch Doctor median life 18 s (ad219 16, ac219 32). Back-row Cleave in escapes: 25 hits (tank closed 18, on him 5,
he closed 2). Deaths: realm 1 rogue 1338 (the tank came 11.1 yd onto him; Cleave/Vomit splash 23.7k, volley 6.2k);
realm 7 mage 611 in the waves (Phantom Priest melee 15.5k, Tortured Rifleman Ice Shot 8.5k, mercenary melee 8.5k):
she walked to the tank (4.4 yd) but at 605 the tank (34% health) spent Hand of Protection and Righteous Defense on the
rogue at 29% (one melee each; the priest was his current target), Hand of Reckoning took the priest, the rifleman
stayed on her: wave pressure, not the pick.

Tank-closed hits: tank actions in the 5 s before: tank assist 11, tank face 8, keep up 5. The formation itself: the
tank's spot 12 yd behind the leader, the others 2 yd behind spread 4-8 across: 10-12.8 yd apart, at the Cleave jump's
edge for an abomination on the tank (they come from behind and face her side).

## ae219 — escape ranged/healer spot 3 yd ahead of the leader (ws-hor-1211ae, ad219 base)

HOR_ESCAPE_PARTY_BACK 2 -> -3: 15-17 yd from the tank's spot. The tank is not moved back: his keep-up fires at 25 yd
from her and would walk him through them. Metrics: back-row Cleave hits, tank-to-ranged gap at walls, deaths, kills.

### ae219 result: 8/8 kills, all eight with zero deaths

Back-row Cleave in escapes: 25 -> 4 hits (10k + 4k: tank closed 3, on him 1). Rogue abomination damage 148k (ac219 148k).
Witch Doctor median life 17 s. First batch at the standard; ae219b reruns the same binary.

## ae219b — same binary, rerun (second batch for the standard)

### ae219b result: 8/8 kills, five with zero deaths — the standard is not met

Deaths: realm 2 mage 1239.3 (escape: Witch Doctor melee 14.6k, volley 8.9k, Vomit Spray 5.9k; the tank came 10.8 yd);
realm 3 mage 662 (waves: footman Spectral Strike 7.1k + melee 4.7k, mercenary 4.6k, Phantom Mage melee 4.6k); realm 6
shaman 606.8 and mage 608.9 (waves: Hallucination 9.7k, mercenary melee 7.5k, Flamestrike 6.1k, Ice Shot 5.8k; then
Phantom Priest 10.7k and mercenary 9.5k melee on the mage). Back-row Cleave in escapes 20 (ae219: 4) — same binary.

Every wave death since z219 is in Marwyn's waves (6-9, five spirits each, 600-720 s): 607, 609, 611, 662, 679, 707,
715, 717. Wave damage on mage/shaman/priest by spell, Marwyn's waves, eight runs (ad219 / ad219b / ae219 / ae219b, k):
rifleman Ice Shot 253/255/199/298, Phantom Mage Frostbite 200/306/150/204 and Frostbolt 168/178/100/157, mercenary
Shadowstep 163/124/109/178 and melee 105/97/94/103, footman melee 81/110/75/60. Script: Ice Shot and Frostbolt pick a
random player in 40 yd (every 8 s, 9 s), Shadowstep a random player with 5000 threat after a threat reset; on engage
each spirit attacks the player furthest from it (the tank still took 72-78% of their first hits). Spirit median lives
30-38 s, damage spread evenly by type (AoE); riflemen longest (37-38 s): they stand off the tank's pile.

## af219 — the tank also skulls the weakest rifleman/Phantom Mage in the waves (ws-hor-1211af, ae219 base)

"hor mark witch doctor" becomes "hor mark caster": escape as before; waves (a wave boss alive) riflemen and Phantom
Mages in combat and not immune. Metrics: rifleman/Phantom Mage lifetime, Ice Shot/Frostbolt damage on ranged in
Marwyn's waves, wave deaths, escape unchanged, kills.

### af219 result: 8/8 kills, all eight with zero deaths

The tank marked 21 casters per run. Marwyn's waves: rifleman median life 37 s -> 25 s, Phantom Mage 34 s -> 28 s;
mercenary 32 -> 44 s and Phantom Priest 33 -> 44 s (the cost). Rifleman/Phantom Mage damage on mage/shaman/priest:
ae219 249k/287k, ae219b 353k/406k, af219 197k/321k. Back-row Cleave in escapes: 3 hits (8k), all from an abomination on
the mage itself; none from the tank closing.

## af219b — same binary, rerun (second batch for the standard)

### af219b result: 7/8 kills, six with zero deaths; one escape wipe

Waves: zero deaths again (af219, af219b). Realm 3 wipe from the mage at 1312.1 (14.3k to 0 in one second: Cleave
5.1k, volley 8.8k, Witch Doctor melee): a wall's fresh summons (abomination, two ghouls, a doctor) first hit the tank
at 1303-1308; the mage's Blizzard and Living Bomb made her their top threat (abomination at 1305: mage 4292, tank 4165;
all four at 1307, the tank's ~1500 on each), and all four turned on her. Replay built (realm3/replay.html). Realm 8
rogue 1266.5: walked 17.6 yd into Cleave/Vomit splash (25.6k). Back-row Cleave in escapes 19.

Escape add-seconds with a non-tank as top threat (sampled each second; mage / shaman / priest / rogue): ae219
356/156/37/11, ae219b 432/167/69/5, af219 358/165/42/1, af219b 354/172/67/19.

## ag219 — escape area spells wait for the tank (ws-hor-1211ag, af219 base)

The user's point (tank AoE threat first) from the other side, as players do: no area spell (Blizzard, Flamestrike,
Living Bomb, Chain Lightning, Thunderstorm, Fan of Knives, ...) while any in-combat add within 40 yd has our threat at
80% of the tank's or more (an add he has not touched counts). Metrics: non-tank top-threat add-seconds, mage/shaman
damage and wall durations (cost), deaths, kills.

### ag219 result: 8/8 kills, seven with zero deaths; zero escape deaths

Escape add-seconds with a non-tank top threat: mage 354 -> 251, shaman 172 -> 157, priest 45, rogue 7. Median kill run
1386 s (af219 1376, af219b 1435): no slower. Back-row Cleave in escapes 11. One death: realm 7 mage at 388.4 in
Falric's waves, full health at 387 to dead in 1.4 s (two footmen: melee 9.4k, Spectral Strike 9.7k). Her Blizzard ran
the whole wave: top threat on all three spirits from 386 (Phantom Priest: mage 18.2k, tank 12.9k), then they turned.

## ah219 — area spells wait for the tank in the waves too (ws-hor-1211ah, ag219 base)

Same rule with the wave spirits (mage, footman, priest, rifleman, mercenary; in combat, not immune) while a wave boss
lives. Metrics: wave top-threat add-seconds on non-tanks, wave deaths, wave durations (cost), kills.

### ah219 result: 7/8 kills, five with zero deaths; one wave wipe

Wave top-threat add-seconds on non-tanks (ag219 -> ah219): mage 816 -> 370, shaman 393 -> 371 (her single-target
spells), priest 147 -> 127, rogue 78 -> 45. Median kill run 1420 s (ag219 1386).
- Realm 8 wave wipe: Falric reset. At 498-501 s his health stood at 66051 (10%) under fire, then rose by a third of his
  maximum every 2 s (66k -> 277k -> 488k): Creature::RegenerateHealth's maxValue / 3, which runs in combat only when
  IsNotReachableAndNeedRegen; the tank stood 3.3 yd off him. Defiling Horror roots him 4 s (boss_falric). The fight ran
  435-695 s against 65-95 s in every other run, and the group, low on health and mana, died to Defiling Horror's
  damage over time. Once in 40 Falric fights; not followed up here.
- Escape: realm 4 rogue (Cleave/Vomit splash 28.6k in the pile); realm 5 shaman 1188.5 (a fresh abomination on him:
  his 5.4k single-target hit at 1185 put him at 3915 threat to the tank's 1941 after 6 s) and mage 1289 (volley,
  Vomit Spray and Cleave on her).

The shared "threat" strategy (ThreatMultiplier: no single-target action at 80% of the tank's threat, no area spell at
50%) is never added to these bots' combat engines (AiFactory removes it for random bots and never adds it).

## ai219 — single-target damage also waits for the tank (ws-hor-1211ai, ah219 base)

"hor hold aoe for tank" becomes "hor hold threat for tank": damage dealers' single-target actions (threat type Single,
not interrupts) on a non-skull wave spirit or escape add hold while their threat on it is 80% of the tank's or more.
Metrics: top-threat add-seconds on non-tanks (waves, escape), deaths, durations (cost), kills.

### ai219 result: 8/8 kills, seven with zero deaths

Top-threat add-seconds on non-tanks (ah219 -> ai219): waves mage 370 -> 527, shaman 371 -> 353; escape mage 133 ->
115, shaman 142 -> 174, priest 161 -> 39. Median kill run 1441 s (ah219 1420). The single-target hold moved nothing
measurable. One death: realm 4 mage 788.1 in Marwyn's waves, full to dead in 2 s under two footmen (16.3k melee, 4.7k
Spectral Strike). Her Flamestrike at 780.6 (threat 0 on footman #16, tank 949) put her at 2648 to his 1806; her
Blizzard channel started at 783.3 at 75% of his threat (allowed) and its ticks with a Pyroblast took both footmen at
785 (9581 / 7878 to his 4274 / 4623). The 80% gate is checked as a cast starts: one area spell overshoots it. The tank
has Righteous Fury on throughout; his threat on fresh spirits is 2-5k after five seconds.

## aj219 — area spells need 10k threat room under the tank (ws-hor-1211aj, ai219 base)

An area spell waits until, on every add in reach, our threat + 10000 stays under 80% of the tank's. Metrics: top-threat
add-seconds on non-tanks, wave and escape durations (cost), deaths, kills.

### aj219 result: 8/8 kills, zero deaths

Top-threat add-seconds on non-tanks (ai219 -> aj219): waves mage 527 -> 358, shaman 353 -> 336; escape mage 115 ->
127, shaman 174 -> 102. Median kill run 1458 s (ai219 1441). Back-row Cleave hits (abomhits): ai219 14 (ON_HIM 6,
TANK_CLOSED 7, HE_CLOSED 1), aj219 7 (TANK_CLOSED 5, HE_CLOSED 2), all in the escape. aj219b reruns the same binary.

### aj219b result: 8/8 kills, zero deaths — standard met on ws-hor-1211aj

aj219 and aj219b, same binary (sha cc862d5e…, playerbots diff d9baf08b…): 16/16 kills, 0 deaths. Median kill run
1473 s (aj219 1458). Back-row Cleave hits: 3 (HE_CLOSED 2, TANK_CLOSED 1; 3-5k each, none fatal), aj219 7. Not yet
zero: every remaining hit is in the escape's moving stretches between walls, where 1 s position samples lag the
abominations by 6-8 yd. Cleave 40505 (melee, 2 chain targets) searches 10 yd around its victim in the caster's front
half and never jumps further (Spell::SearchChainTargets), so these hits are within ~11 yd of the tank at cast time.

## Falric/Marwyn heal back to full under the tank: core "cannot reach" (ak219, diagnostic)

ah219 realm 8: from 496.7 s every party hit on Falric dealt 0 (attacks evaded) while he kept meleeing the tank 3.3 yd
away; from 502 s he regenerated a third of his health every 2 s (10% -> 43% -> 77%). That is Creature::Update's
in-combat RegenerateHealth under IsNotReachableAndNeedRegen: ChaseMovementGenerator flagged the tank unreachable
(SetCannotReachTarget), CombatManager's 10 s evade timer started, regen from its last 5 s, and IsEvadingAttacks()
made every incoming hit miss. Across run219 batches (bossevade2.py) the 8-10 s zero-damage streak appears 30 times on
Falric/Marwyn, mostly in the first seconds of the fight (97% -> 100%, harmless), three times near the end: g219b r7 5%
-> 71%, v219 r4 6% -> 99%, ah219 r8 10% -> 77%. The tank stood 2-3.3 yd away each time. Falric and Marwyn have no
CREATURE_FLAG_EXTRA_DUNGEON_BOSS (flags_extra 0).

ak219 (ws-hor-1211ak = aj219 + a core DIAGNOSTIC LOG_ERROR at both ChaseMovementGenerator cannot-reach sites for
entries 38112/38113: positions, distance, path type) is run to find which branch flags him.

### ak219 result: 8/8 kills, zero deaths; the diagnostic caught three flags

Realm 1 Marwyn 902.4-910.1 s at 41% -> 100%; realm 4 Falric twice (one at 96% -> 100%). All three from the path
branch: tank 1.65-2.18 yd away, the chase destination 0.14-0.25 yd from the boss, path type 0x0A (SHORTCUT|NOPATH).
That is PathGenerator::BuildPointPath: start and end lie on two polygons, FindSmoothPath starts and ends on their shared
border, the step is under SMOOTH_PATH_SLOP (0.3) and collapses to one point, and the "very close" special case only
covered _polyLength == 1, so the one-point path is reported as no path.

## al219 — one-point path across a polygon border kept as a path (ws-hor-1211al, core fix + the diagnostic)

The special case also takes start and end within SMOOTH_PATH_STEP_SIZE (4 yd) on different polygons. Shared core
pathing: needs the cross-dungeon regression. Metric: zero-damage streaks on Falric/Marwyn (bossevade2.py) and DIAG
lines, kills, deaths.

### al219 result: 8/8 kills, zero deaths; no cannot-reach flag on Falric/Marwyn

No DIAG line in any realm, no zero-damage streak on either boss (ak219 had three). Median kill run 1462 s. al219b reruns
the same binary.

### al219b result: 8/8 kills, zero deaths — standard met on ws-hor-1211al

al219 + al219b, same binary (sha 4a469ce2…): 16/16 kills, 0 deaths, no cannot-reach DIAG line, no zero-damage streak
on Falric or Marwyn. Median kill run 1463 s. Next: both diagnostics reverted (diag-*.patch here), comments wrapped,
cross-dungeon regression on ws-regress-1211 (docs/investigations/regress-2026-12-11).
