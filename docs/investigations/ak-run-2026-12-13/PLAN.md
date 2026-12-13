# 英雄安卡赫特整本（ak-2026-12-13，本机）

目标：入口整本连续 16 场全击杀、零死亡、无中止（ilvl 200 档 h5g）。

## a1：基线（ws-ak-1213a = main，干净工作区）

依据：57 场历史 AK 整本（12-05..12-12，二进制混杂）6 次团灭、多数场次有死亡；接近 HEAD 的只有 6 场。
先用 HEAD 二进制拿 8 场基线，同时按段倒推历史死亡（segments：pack 1280 12 场/28 人次、Taldaram 8 场、1182 6、262 5、708 5、439 4、1897 3）。

计数：`python3 tools/runlab/segments.py --route azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/619-ahnkahet.route docs/investigations/ak-run-2026-12-13/a1`

## b1：火焰球读条时就躲（ws-ak-1213b，playerbots AK 层 2 个文件）

依据（三行对照）：
1. 真人：看到 Conjure Flame Sphere 读条（3 s）就往他背后（相对坦克）走；球出生后原地停 3 s 才开始烧（boss_prince_taldaram.cpp moveTimer 3000），Sear Beam 59509 半径 18 码、每 0.2 s 一跳（Spell.dbc）。治疗先走位再加血。
2. bot：球出现后才算安全点（少 3 s）；躲避优先级 ACTION_MOVE+5=35，被 flee（39）、blink back（35）、reach party member to heal（40）逐 tick 抢走。gd r2 realm4 牧师：flee/走近治疗交替，停在离球 7 码处，2 s 内被三颗球烧死；r6 realm6 法师：读火球错过第 1 秒，横穿出生点 22 码，到 11 码处被 blink back 闪回球里；r7 realm6 法师：blink back 进球后残血被拥抱吸死。
3. 差距：反应晚 3 s；躲避不是最高优先级。

改动：FlameSphereCastLayout（读条中用读条开始时坦克位置定第一颗球方向，安全点与原来相同）；avoid flame sphere 提到 ACTION_EMERGENCY+1。

计数（只有本改动会动）：`python3 docs/investigations/ak-run-2026-12-13/tools/sear.py <batch>/realm*`
- Sear Beam 命中玩家次数：历史 57 场 1285（22.5/场）
- ≥2 颗球同时烧同一人的人·秒：138（2.4/场，41/57 场 ≥1）
- 火球致死 6/57 场；拥抱致死 4/57 场（拥抱不是本改动目标，只记）
风险：塔达拉姆段治疗在躲避期间（读条起约 4–6 s）不加血；坦克历史上此段 0 死。

## a1 结果（ws-ak-1213a，HEAD 基线）

7/8 击杀，1 团灭（realm2 暮光信徒区），11 人次死亡：暮光连带团灭 5、720 坦克 1、拥抱 2、耶戈达 Cyclone Strike 暴击 1、两只 Forgotten One 同时 Shadow Crash 1、1876 盗贼 1。火焰球致死 0，但 Sear Beam 命中 212 次（realm5 148）。

## b2：合批（ws-ak-1213c = A + E + 临时诊断；路线 F 待视线探针）

- **E 拥抱看 100 码**（AK 层）：脚本 Shadowstep 到 100 码内随机目标；a1 realm3 坦克/盗贼躲完火球在 45 码外看不见，萨满被吸满 20 s 死。
  计数：`python3 docs/investigations/ak-run-2026-12-13/tools/embrace.py <batch>/realm*` → 开始时有人 >40 码的拥抱及其持续时间。
  基线 65 场 186 次：13 次有人 >40 码，平均 9.3 s（其余 5.6 s）；a1 24 次中 2 次（20 s、8 s，各死 1）。
- **F 1180 巡逻只在西南端拉**（路线）：巡逻 waypoint 1320520 经 (474,-769) 离 1182 组 12 码；拉怪点 (470,-800) 到巡逻东北段起点也只 21 码，pull=28 区分不开。
  58 场中巡逻在离 1182 ≤14 码处被拉 9 场 → 1182 全部加入，2 团灭（a1 realm2 即此）；≥21 码 49 场加入 3 场。
  计数：`python3 docs/investigations/ak-run-2026-12-13/tools/patrol1180.py <batch>/realm*` → 被拉时到 1182 的距离、1182 是否 40 s 内加入。
- **诊断（临时，批后撤回）**：MovementActions.cpp 两处 tribunal-heal trace 加上地图 619，取 708/712 段牧师"reach party member to heal - FAILED"的原因（a1 realm4 坦克在装置台被打死，牧师在坡顶 6 s 无一次治疗）。
- **D/J 躲落点（AK 层，新动作 `ak dodge area cast`，ACTION_EMERGENCY+1）**：非坦克在无面者 Shadow Crash（导弹落点 = 法术 dst，10 码 → 13 码外安全）和耶戈达 Cyclone Strike（以她为中心 6 码，英雄 1.5 s 读条 → 10 码外）的范围里时，直线走出（撞墙改 ±45°/±90°）。旧 avoid shadow crash 的“离怪物当前目标远一点”分支删掉（a1 realm4 牧师被两发同时砸死，回避方向是坦克）。
  计数：`python3 docs/investigations/ak-run-2026-12-13/tools/areacast.py <batch>/realm*`。基线 65 场：非坦克 Cyclone 命中 3.14/场、Crash 1.28/场；致死 Cyclone 4、Crash 2。
- **G 1897 不闷棍（路线 cc=0）**：盗贼潜行去闷使徒，29/56 场先被元素发现（潜行后 2–4 s 开战，从未闷成），2 次被风元素秒（a1 realm7 14.5k 近战）。真人见到会识破潜行的怪就让坦克直接拉。
  计数：`python3 docs/investigations/ak-run-2026-12-13/tools/first_engager.py 132014,132019,132024,132054 <batch>/realm*` → 盗贼(1093)先被打的场数；基线 29/56。

## b1 结果（ws-ak-1213b，A 火焰球）

6/8 击杀，2 团灭（realm7、realm8）都是 1180 巡逻北段被拉（离 1182 12 码）连带 1182/1280；realm2 同样连带死 1 人。火焰球：Sear 命中 57/8 场=7.1/场（a1 26.5、历史 22.5），多球 9，致死 0 → A 按机制验收通过。
其余死亡：708/712 坦克 3 次（r1、r5、r7）、Jedoga Cyclone 盗贼 1、twilight 牧师/盗贼（r5，连带后）、第一大厅盗贼/法师各 1。

## b2 追加

- **F 视线探针（realm 8，ws-ak-1213c）**：(468,-812,-23.35) 对南段 (451.6,-792.1)/(449,-800)/(447,-805)/(445.2,-811.3) 地面 -31.6 视线全通（22–26 码），对北段 (457,-786)/(464,-779) 不通。路线改 `pull=24 from=468.0,-812.0,-23.4 spotwait=120`。
- **K 眼睛反制（AK 层乘数 eye counterspell）**：塔达拉姆之眼 smart_scripts 30285 event 13 = 它的当前目标在读条就放 Dark Counterspell 59111（打断+锁 8 s）。708/712 历史 141 场：坦克从未把它们拉到坡下（100% 平台上打，走到拉怪点时视线一开就被 20 码仇恨拉上），35 场有人被反制、其中 7 场死人；未反制 106 场 2 场死人。眼睛盯上谁，谁就只用瞬发（读条/引导乘 0）。
  计数：`python3 docs/investigations/ak-run-2026-12-13/tools/platform708.py <batch>/realm*` → counterspell>0 的场数与 deaths。基线 35/141、死亡 9。
  根因（没有视线拉怪）未修：hold 点四只怪都看不见（探针），但坦克一上坡就被近距离仇恨，推进动作在战斗中不运行，Pull() 也不处理已开战的目标；要修得改共享层，先看 K 的效果。

## b3 待合（路线，b2 冻结中不能改）

- **H 199 不闷棍（cc=0，3xDeep Crawler 那一行）**：盗贼潜行靠近被识破，73 场里 41 场盗贼先被打；死 2（1208d r6、b1 r5 147–150 s，三只爬行者 1.5 s 打掉 17.8k）。
  计数：`python3 docs/investigations/ak-run-2026-12-13/tools/first_engager.py 131895,131896,131897 <batch>/realm*`，基线盗贼 41/73。

## b3：合批（ws-ak-1213d = b2 + L − 诊断；路线 + H）

- **L 等待时停下领队自己的走路**（共享层，DungeonRunActions.cpp，过子 agent 审查）：b2 realm5/8 领队在队员捡东西/喝水时照走 110 码进 760/796，4 人次死亡。
  计数：`python3 docs/investigations/ak-run-2026-12-13/tools/leftbehind.py <route> <batch>/realm*` → 开怪时最远队员 >60 码的次数与 30 s 内死亡。基线 78 场 117 次 / 死 11；b2 8 场 16 次，其中 realm5、8 的 760/796/752 连环 6 次 → 4 人次死亡。
  风险：领队走走停停变慢（时长看中位数）；停下后起步受 MaxWaitForMove 拦——已清 lastdelayTime。
- **H 199、221 不闷棍（路线 cc=0，两行爬行者）**：计数 `first_engager.py 131895,131896,131897` 与 `131889,131890,131891,131893`；基线盗贼 41/73、16/81。
- 诊断已撤回（MovementActions 恢复只看 599）。
- **L 子 agent 审查（只读）与处理**：
  1. issuer 不能证明"现在的移动是我们的"：重力下落/浮上水面/回导航网格、follow、chase、击退都不写 issuer → 只停 POINT_MOTION_TYPE 且 CONTROLLED 槽为空的移动。已改。
  2. 只清 lastdelayTime 时，5 s 内重发同一终点会被 IsDuplicateMove 拒绝，掉进卡住兜底链（中间节点 / StepTowards / 拉怪退回 MoveTo 怪本身）→ 同时清 lastMoveShort。已改。
  3. 有人死/交战但本 tick 没走向他时，原来的走路照走（与修前相同，不是退化）→ 未改，记遗留。
  4–7. 死/交战状态解除后停下、35 码边缘走走停停（每次重新寻路，开销可接受）、回溯/波次超时/护送/pass/拉怪/载具：无问题或不生效。

## b4（ws-ak-1213e = b3 + M 治疗绕到能看见的地方 + 拉怪结束诊断）
- **M**：计数 `python3 docs/investigations/ak-run-2026-12-13/tools/device_block.py <batch>/realm*` → 挡住秒数与"挡住且坦克 <50%"的秒数，以及平台坦克死亡。基线 89 场 1087 s / 374 s，死 9；b3 8 场 100 s / 51 s，死 1。
  风险：所有副本的治疗在视线被挡时多一种走法（只在直接走不动时）；看跨副本回归。
- **诊断（临时）**：PullTriggers.cpp `ak-pull-end` 只在地图 619 打印 why/victim/casting/dist；批后撤回。
  计数：`gzcat b4/realm*/Playerbots.txt.gz | grep ak-pull-end | grep -o "why=[a-z_]*" | sort | uniq -c`，另外看 1182 那一次。
- 连带：`python3 docs/investigations/ak-run-2026-12-13/tools/chain1182.py <batch>/realm*`；基线 56/82。

## b5（ws-ak-1213f = b4 + N 拉怪只在怪有目标时判"在打别人" + 697 移动诊断）
- **N（共享层 PullTriggers）**：b4 诊断 `ak-pull-end` 显示 1182/1815/1830 的拉怪都在怪进战、还没选目标（victim=none）的那个 tick 结束，坦克不退回集合点。改成 victim 非空且不是自己才结束；被动反应（REACT_PASSIVE）的怪仍立即结束。
  - 子 agent 审查：可合入，建议加被动怪例外（已加）。核心里施法怪 SmartAI::AttackStart 仍调用 Attack，victim 不会长期为空，紫罗兰监狱原场景不受影响；最坏情况是挂到 15 s 上限，与原有上限同类。变形目标的反例没处理（很少见）。
  - 计数：`for f in b5/realm*/Playerbots.txt.gz; do gzcat $f; done | grep ak-pull-end | grep -c "why=victim target=[^ ]* victim=none"` → 应为 0（b4 两路：3）。
  - 连带：`python3 tools/chain1182.py b5/realm*`；基线 56/82 连带。
- **697 卡住诊断（临时）**：MovementActions.cpp `ak-navstep`，只在地图 619 打印离网格恢复的分支与落点，以及 697 附近普通寻路的终点。b4 realm3、12-12 regress-gd q1 realm3 两次。批后撤回。
- M、L、H 计数沿用 b4。

## b6（ws-ak-1213g = b4 代码 + 697 移动诊断；N 撤回）
- 目的：确认撤回 N 后 1280 连带回到 b4 水平（≤5/8）、245 处盗贼不再死；继续采 697 来回跳的诊断。
- 计数同 b4/b5：`python3 tools/chain1182.py b6/realm*`；`python3 tools/device_block.py b6/realm*`；deaths.py。

## b7：R 盗贼低血先开暗影斗篷（职业层，ws-ak-1213h = b6 + R）
- GenericRogueStrategy 的 "low health"（<45%）节点加 cloak of shadows ACTION_HIGH+10，排在闪避前。
- 审查（子 agent）：原有 "low health attacked" 已在被攻击时先开斗篷，所以实际新增的只有"没人打我"（溅射/AoE/流血）这一种；原先写的近战过滤是多余的，按建议简化为一行。风险：物理溅射下斗篷白交、进 90 s 冷却，可能挤占 ToC 死亡标记、PoS Hoarfrost 自救时的斗篷——原有 +10 节点已有同类提前消耗，增量小；跨副本回归看 ToC/PoS。
- 计数：盗贼死于暗影之怒（deaths.py 第 7 列含 61463 的盗贼行；b4 1、b5 1）；盗贼施放 31224 次数。

## b9（ws-ak-1213i = b7 + P 拉怪真正引回集合点；用户 12-13 白天确认做这项大改）
- P1 PullEndTrigger：怪有目标且不是坦克才判"在打别人"，被动怪照旧立即结束（同 N）。
- P2 ReachPullAction：目标已进战就不再"走到拉怪射程"——它比"退回拉怪点"优先，b5 realm2 坦克因此往返 13 s（审查推断，b9 带 `ak-pull-move` 诊断核实）。
- P3 IsChaseLeashed：主坦克拉怪进行中（HasPullStarted），非坦克不接近离坦克 >8 码+体型的敌人；正在打自己、或贴身打其他非坦克队友的除外。放在"自己不在战斗就放行"之前。
- 审查（子 agent）：P1 风险有上限（无目标非被动的目标最多多挂 15 s，boss 项要回归）；P3 原版会挡住近战去救被打的治疗，按建议加了"贴身打队友"例外；拴绳只在 reach melee/spell 里，狂暴战拦截、猫德野性冲锋、RtiAction 的 MoveNear 会绕过（本队伍无这些职业，记限制）。
- 计数：`python3 tools/chain1182.py b9/realm*`（基线 b4/b6/b7 1280 连带 5/8、b5 8/8）；1182 的 `ak-pull-end` why 分布（应多为 back/standing_back）；`pull-wait-leash` 次数；245/262 处盗贼死亡；`ak-pull-move` 的 issuer 分布。
- **b9 改版（12:40，与 UK 线对齐）**：P1/P2 换成 home-mbp UK 线 uk-2026-12-13 的 F5/F8/F9 原样补丁（`scratchpad/uk-pull.diff`；同一基线文件 sha 一致）：F5 = 怪有目标才算"在打别人"，无目标时只在 1.5 s 宽限内不结束（宽限后被动怪照旧结束）；F8 = 拉回点到达阈值对齐 FollowDistance；F9 = 目标进战后 PullAction 不再推 reach pull（与 P2 同一根因，UK 实测 previous_move_pending 658→0）。P3 不变。二进制 ws-ak-1213j。我原来的 P1/P2 diff 留在 `scratchpad/ak-pull-mine-b9.diff`。拉怪结束原因看 UK 的 `pull end ... reason=` 行（替代 ak-pull-end）。
- 批后把 `pull end ... reason=` 分布与 chain1182 结果发给 home-mbp-uk 会话（UK FINDINGS 的 F5/F9 跨副本证据）。

## b10 候选（b9 结束后套用；b9 跑着不改冻结输入）
- **S：pack 1182/1185 加 `stay=1`**（`route-b10.route.pending`，只改这两行）。
  - 真人：坦克一个人去拉怪点开怪，其他人留在集合点，怪被引过来再打（攻略通行拉法；与 b9 的"拉回集合点"一致）。
  - bot：Pull() 对无 stay 的条目 ReleaseGroup，队员跟着坦克走到拉怪点 (483,-787)；坦克拉完退回集合点 (497,-806)，跟过去的人被留在拉怪点，冲来的怪先打到他们（b8 realm5 牧师 1 秒内被膜拜者 9k+8.5k 打死；b7 realm2 盗贼死在 483.7,-787.8）。
  - 差距：队员不该离开集合点。stay=1 正是为此存在（PoS pos_drk2 同一机制）。
  - 计数（只有它会动）：离 (483,-787) 15 码内的死亡，`python3 <scratchpad>/tools/deaths.py <批次>/realm* | awk` 同 12-13 13:00 那条，基线 a1–b8 共 14 人次。
- 遗留：pack 1020（刷新点 565,-878）的织网者在 along≈593 处 (622,-879) Web Grab 拽走牧师，b6r3、b8r1 各 1 次；怪是怎么跑到 57 码外的还没查。
- **W：pack 1020 的巡逻队改成主动拉**（同一个 `route-b10.route.pending`）。
  - 机制：131868（织网者，MovementType 2，path 1318680）带 131875/131884 成编队巡逻，东端点 (630.7,-874.5,22.4)，离路线节点 577/593 只有 13–17 码；队伍路过时撞上它折返，b6r3、b8r1 两次被 Web Grab（59106）把牧师拽进怪堆（engage 位置都是 622,-879）。
  - 真人：在门口等巡逻走到近端再拉回去打，和 1180 同一种写法。
  - 改法：新增 `pack 570 … spawns=131868,131875,131884 hold=节点560 pull=24 from=节点577 spotwait=120`，从 1020 去掉这三个 spawn。routecheck 标 ASSIST 1020，用的是刷新点（巡逻误报，1180 同样）。
  - 计数：Web Grab 命中次数 `gzcat events | awk '$2=="spell" && $5==59106'` 在 along 560–620 段的场次，以及 570 是否按计划在节点 560 开打（`pull item=… along=570` 行）。风险：节点 577 看不见端点（静态视线未量），那就会等满 120 s 再走过去，可在 trace 的 `waiting at the pull spot` 里看到。
  - W 基线：131868 施放 Web Grab 的场次 a1–b8 共 24/72（命令：`for r in <批>/realm*; do gzcat $r/events.tsv.gz | awk -F'\t' '$2=="spell" && $5==59106 && $8 ~ /spawn_id=131868/' | wc -l; done`）。主动拉后它仍会放 Web Grab，但应打在坦克/近战身上：看目标是否为牧师（1092）。

## b10（ws-ak-1213k，13:55 开跑）——b9 结论与改向
- b9（UK F5/F8/F9 + P3）：7/8 击杀、1 中止、5 死。拉怪结束原因：暮光施法者 16/16、施法怪 8/8 都是 not-coming —— 集合点看得见它们，施法怪不会过来，"引回集合点"在 AK 做不到；1280 连带 4/8（原 5/8，没降）。新增三种失败：
  - realm6 卡死 300 s：1280 的施法者站在自己刷新点打坦克 37 码；坦克的追击上限以治疗为锚（38.8 > 38.5）而治疗跟着坦克 → 互等；远程被 TwilightLedgeMultiplier 挡住不下平台。
  - realm2/4 盗贼死在 262 怪堆：跟随坦克到拉怪点去闷棍，坦克退回集合点后 not-coming 结束拉怪，盗贼独自 reach melee 进 262。
- 改向：F5/F8/F9 终归要合进 fork，AK 必须在它们之下站稳，所以保留；撤掉 P3（没降连带、每场拒绝 100–300 次追击）；施法怪 pack 改为在拉怪点开打：245/262/273/1180/1182/1185 加 `fight=<from>`，行为回到 b6–b8（三批 24/24 击杀）。S 因此不需要，删除；W（巡逻 570）保留。临时诊断 ak-pull-move 已撤；ak-navstep 仍在（697）。
- 计数：not-coming 结束且坦克离目标 >40 码的次数（应为 0）；245/262 的死亡（b9 2 次）；W 同上；chain1182 回到 ~5/8 且 0 死。
- 遗留（不在本批修）：坦克以治疗为锚的追击上限在"怪打坦克、两人都站着"时会互等，b9r6 第一次出现；本批 fight= 让坦克留在怪附近，应不再触发。

## b11 候选（ws-ak-1213l，已编译：b10 代码 + T）
- **T：火焰球躲避点按坦克选，不按自己选**（AK 层 `FlameSphereSafePoint`：代价从"自己到点的距离"改成"塔达拉姆目标到点的距离"，过出生点、无地面的惩罚不变）。
  - 真人：躲球往同一侧，队伍不散；塔达拉姆跟着坦克走。
  - bot：每人选离自己最近的点。b9r8 四人去 (557.3,-833.6)、萨满去 (514.3,-816.2)，相距 45 码；b9r3 法师在坡道上，最近的点在坡下 (521.8,-783.9)。随后的吸血拥抱落在落单者身上，全队 40 码外，18 s 只打 11k，被吸死（3 死）。
  - 计数：`python3 tools/embrace.py <批>/realm*` 里 far40≥2 的次数（历史 47 次中 2 次，都在 b9）和拥抱致死；`flame-sphere bot=` 同一次读条里出现两个以上不同 `to=` 的次数（应为 0）。
  - sha：ws-ak-1213l d5865006…，playerbots diff 13be83b0…。

## b12 候选：1182 真正的断视线拉（只动 1182 一行）
- 证据（`tools/chain1280_who.py`，b6–b10 共 28 次连带）：每次都是 1280 的施法者 131940 在自己刷新点 (471,-750) 先进战，1182 开打后 5–22 s，最近的队员（坦克或盗贼）离它 19–25 码；1182 的施法者站在自己刷新点 (461.9,-762.7)，离 131940 只有 15.9 码。打 1182 施法者 = 进 131940 的仇恨半径。
- 真人：一人开怪，全队在施法怪射程和视线外等，施法怪自己走过来（断视线拉）。
- b9 为什么没成：没有 stay，队员跟坦克到拉怪点 (483,-787)，离施法者刷新点 32 码，施法者在射程里有目标，原地读条（not-coming）。
- 改法：1182 去掉 `fight=`、加 `stay=1`（拉回集合点 497.3,-806.1：离施法者刷新点 56 码、离 131940 64 码）。全队在集合点时，原有追击上限（38.5 码，以主坦克为锚）会拦住盗贼，P3 不需要。
- 计数：chain1280（b10 7/8）；1182 的 `pull end reason=` 分布（希望 reached/other-victim，而不是 not-coming 且距离 >40）；暮光厅 90 s 内死亡。
- 风险：施法者走到 ~40 码有视线处停下读条 → not-coming → 坦克去打它，位置约 (472,-775)，离 131940 约 25 码，接近仇恨边缘；看 pull end 的 dist。
- **b12 实际内容（ws-ak-1213m，15:20 开跑）**：b11 + 上面的 1182 断视线拉 + **E：盗贼在将死的塔达拉姆之眼旁开斗篷/佯攻**（AK 层：10 码内的眼血量 <25% → cloak of shadows EMERGENCY+2，冷却中就 feint EMERGENCY+1）。眼死亡时放暗影之怒（smart_scripts 30285 事件 6，61463），两只同时死在盗贼旁一次 15k，b4r8/b5r6/b10r2/b11r8 共 4 死。计数：暗影之怒（61463）打到盗贼的次数和致死（`gzcat events | awk '$5==61463 && $4==1093 && $2=="damage"'`），与 1182 的计数互不相干。

## b12 结果与 b13（ws-ak-1213n，16:10 开跑）
- b12：7/8 击杀、1 团灭（realm1，pack 1721），死 10。**1182 断视线拉：1280 连带 0/8**（b10 7/8、b11 7/8），1182 拉怪结束原因 b12–b14 共 24 场全是 not-coming（dist 约 52，此前写的 reached 是看错了行）。E：暗影之怒每场仍打到盗贼 1–5 次、斗篷 2–4 次，0 死。
- realm4 三人同一秒被火焰球烧死：T 让大家按坦克选侧，坦克正往坡下走，侧每 tick 翻转，大家在出生点 9 码处原地来回 → b13 加粘滞：选定的点保留 12 s，8 码内有候选就继续用（跨出生点/无地面仍可改）。
- realm1 团灭：1721 两只膜拜者 0.3 s 内各一发烈焰风暴打牧师（4.1k+7.3k+火焰 2k）。烈焰风暴读条约 2 s、落点固定，AK 躲读条只覆盖暗影冲击和旋风打击 → b13 加膜拜者烈焰风暴（56858/61568，落点 9 码）。历史死亡中烈焰风暴位列前三伤害的 7 次。
- 计数：烈焰风暴打到非坦克的次数/致死（`awk '$2=="damage" && ($5==61568) && $4!=1091'`）；火焰球（59509）致死；`flame-sphere bot=` 同一 bot 连续 `to=` 翻转次数。
  - 烈焰风暴打到非坦克的基线：b11 每场 26/6/17/22/15/4/15/8（均 14），b12 18/6/4/7/10/20/6/4（均 9）。

## b15（ws-ak-1213p）
- F 佯攻改成对近战目标施放（CastMeleeSpellAction，共享层职业代码，子 agent 审查中）。计数：佯攻施放次数（0 → >0），盗贼被暗影之怒打到的伤害/致死。
- 1280 加 stay=1（路线）。计数：`python3 tools/pull1280_drift.py bN/realm*` 非坦克离集合点最远距离（b11–b14 30–70 码 → 期望 <20）；1280 的 `pull end` 原因（not-coming 次数）。
- 审查结论（只读子 agent）：无阻断。佯攻在 dungeon-run 里不会去开没进战斗的怪（CanAssistTarget 挡住非坦克）；不破控制（无伤害）；会破潜行 → 已加"潜行中不放"；低血量时每 10 s 一次、约损 15% 输出；78 级以下佯攻没有减范围伤害；要求当前目标在近战内比必要的严（AK 眼死前目标不在近战时放不出），接受。

## b16（ws-ak-1213p，与 b15 同二进制，攒样本）

## b17（ws-ak-1213q：b15 + 样条入坑拦截）
- G MoveTo 寻路分支下发点移动后：样条终点在 30 码内、比请求点和自身都低 8 码以上 → 清空 MotionMaster、停下、本次不走（`floor-guard ... spline into pit refused`）。
- 审查（只读子 agent）：同步发射成立；施法/定身时不发射 → 拦不住（不误伤）；只 StopMoving 会留下点移动生成器、变速时重新发射进坑 → 已改为先 Clear；floor-direct 分支是为导航网格缺桥面而直线走，加拦截会把坠落变成卡死（魔枢桥）→ 已去掉该处；运输工具上坐标系不同 → 已跳过；被拒后每 tick 重试、无兜底，若请求点长期不可达会站死（与"队伍跨层领队冻死"同型）→ 接受，用计数盯。
- 计数：697 平台沿坠落（fall_detect prev_z≈-2.5 → <-7，x 640–675、y -820..-785；历史 b5r8、b9r3、b15r4、b4r3 约 4/120 场）→ 0；`spline into pit refused` 每场次数与位置（若在别处大量出现要查）；中止数。
- H 暮光黑暗法师对峙（AK 层）：坦克在集合点 25 码内、战斗中、攻击者只剩站着不动且 ≥30 码的黑暗法师 → 回集合点断视线（`ak-darkcaster-standoff` 日志）。b16 realm1/5 卡死 300 s；`tools/dc1182.py` 显示 39 场中 9 场 1182 黑暗法师 60 s 不离出生点。计数：中止数（暮光厅）、`dc1182.py` 站桩场次的处理时长、standoff 触发次数。

## 合并顺序（19:2x 更新）
- fork main 已有 UK（playerbots e4031b7d）和 HoL（2165996f，管理库 5851b7f9）。HoL 的共享层在 DungeonRunActions.cpp/.h、FoodActions.cpp、PlayerbotAI.cpp/.h（GroupReady pass 段、被打时不吃喝、拉怪点 spotWait 后走过去拉/_spotLastMs、SPOT_GAP_MS）。
- AK 结项后：把 AK 的 diff 接到 2165996f 之上（UK 的 F5/F8/F9 已在其中，AK 里同样的三处应变为无差异），用合并后的二进制重跑 AK 一批确认，再用它做跨副本回归（regress-ak-2026-12-13 的 HEADS/sha 届时改）。HoL 跨副本回归里 AK 暮光厅 1 场团灭（判为连带开怪），见 hol-run-2026-12-12/FINDINGS.md。

## b17 结果与 b18（ws-ak-1213r 同二进制，仅路线）
- b17：8/8 击杀、0 中止、死 1（realm2 329 s 法师）。拦截 0 次触发、697 平台沿坠落 0；standoff 在 2 场触发（realm3 7 次、realm5 17 次），这两场黑暗法师都站桩，都正常击杀。
- realm2 死因：打 245 时坦克追到 (543,-1006)（fight 点 522.5 前 20 码），织网者网缚把法师拉到 542,-1007，离 273 的切碎者 22 码 → 273 整组上来，法师又被 273 的织网者网缚、爆法者暗影冲击 9.9k。245 打着时 273 连带：a1–b12 104 场 10 次、b13–b17 40 场 6 次（约 12%，基线就有）；网缚致死 8/130 场，4 次在这里。
- I 245 的 fight 点后移到 512,-1013（273 的 hold，平台西口）。计数：`245→273 连带`（273 首次交战距 245 <60 s）12% → 0；网缚致死。
- 20:5x Nexus 线通报：fork main 2165996f（HoL）拉怪点等待有潜在卡死——领队打完架（间隔 >10 s）就把 _spotItem 重置、120 s 等待重来，from= 附近反复有怪时永不结束，且该分支早于 StuckWithoutProgress 返回 → route stalled。修法（离 from= 40 码外才重置；死亡时清 _spotItem）在 ws-nexus-1213c 测试，未推。AK 接到 2165996f 后的那一批要 grep "pull spot wait of item=.* restarted after" 看是否循环；AK 有 spotwait=120 的条目（1180）。
