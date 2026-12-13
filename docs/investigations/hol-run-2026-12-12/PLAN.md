# hol_base：Windows WSL 6 路英雄闪电大厅基线（2026-12-12）

- 依据：HoL 是未稳定副本里最差的（11-17–12-04 五批 2/5–3/5；12-06 同步后 100 ms 8/8、1160 走廊拉 8/8，但都有死亡）。Windows 新环境第一批，先量当前 main 的基线。
- 改动：无。二进制 ws-hol-base = fork main（core b852136f6、playerbots d29fdfec、raidtest 4875f35），干净工作区。
- 输入：场景 heroic-hol-run-h5g、路线 602-halls-of-lightning.route、roster heroic5gear-n5talents-v2、CombatReactDelayWithoutMaster=100、DynamicReactDelay=0。
- 指标：击杀率、死亡人次及位置（segments.py 按路线段）、anomalies.py 标记；与 hol-react100 / hol-corridor1160 对比。
- 风险：本机首批，环境差异（Linux、MySQL 8.0）可能单独造成不同；6 路是内存上限（可用 ~1.7 GB）。

# hol_wait：坡道脚下加 wait（同一二进制）

- 依据：hol_base realm 4 在 549 码坡道下坑底来回 5 分钟中止（见 FINDINGS.md）。
- 改动：只改 HoL 路线，`wait 550 1340.6 -207.6 26.4 ms=1000`（坡道脚下，历史上有人站过），领队须在其 3 码内才算到；同步写进 overrides。无编译。
- 指标：549–583 段无进展/拒绝次数（Playerbots.log `refused dest=(1340.8,-228.4,38.7)`）；整本击杀与死亡不应变差；579 段死亡与连带。
- 风险：wait 点挡在 579 拉怪流程前，若领队走不上去会在这里停；ms 只 1 秒。卡住本身 1/28 场，单批看不出修复效果，只能确认无副作用、拒绝不再出现。

# hol_spread：艾欧纳分开站、洛肯新星跑到 23 码外（ws-hol-1212b，含 wait 550）

- 依据：12 场 4 死全在这两个 boss。艾欧纳：全队叠在 (1161,-261)，5 个火花（Arcing Burn 5 码最近敌人）一起烧，盗贼 4 秒死。洛肯：两死都停在 19.0 码（新星 20 码）；MoveAway 偏转方向不补距离，另一次 3 秒才起跑。
- 改动（只在 HoLActions）：分散点按队伍槽位分 5 个，y -258、x 1130–1174，相隔 11 码；新星躲避取洛肯 23 码圆上离正后方最近的可走点，被墙截到 21 码内跳过，FORCED 优先级。
- 指标：艾欧纳、洛肯段死亡；Arcing Burn 每人承伤（59834）、新星命中人数（59835）；整本不变差。
- 风险：分散点是写死坐标（只在 HoL）；23 码点若都被墙截短，退回无动作。

# hol_novatrace：洛肯新星躲避取证（ws-hol-1212c = 1212b + 临时诊断日志）

- 依据：hol_spread 新星 5 次命中全是贴身法师，avoid lightning nova 30 次 FAILED 26 次，Playerbots.log 看不出原因。
- 改动：只在 AvoidLightningNovaAction::Execute 加 LOG_TRACE（playerbots.tribunaltaunt → TribunalTaunt.log），
  每次执行记录距离、boss 读条剩余、自身读条、cast_blocks_move、can_move、waiting_forced、每个候选点结果。行为不变。
- 指标：贴身法师 FAILED 时的结果分类；顺带再看一批艾欧纳、洛肯、坡顶 602–635 的死亡。

# hol_novafix：洛肯新星打断读条 + 落点必须整条可达（ws-hol-1212d，保留临时诊断）

- 依据：hol_novatrace 诊断：法师/元素萨满读条期间动作不执行，起跑时新星只剩 2.1–3.0 s（r6 被打中）；
  r3 法师的落点路径只到 15 码就停下，之后被 FORCED 锁拒绝至新星打死。
- 改动（只在 HoL/洛肯）：AllSpellScript OnSpellPrepare 52960/59835（Loken 28923）对 21 码内在读条的 bot RequestSpellInterrupt；
  候选点先算 PathGenerator，NORMAL 且终点 2 码内才用；不在移动时清掉上次移动的锁、在移动中直接返回。
- 指标：新星命中次数（前四批 6/4/5/2）、首次躲避时剩余读条（施法职业应回到 ≥3.4 s）、nopath 出现次数、洛肯段死亡。

# hol_final：最终候选（ws-hol-1212e）

- 内容：路线 wait 550 + 洛肯新星（开读打断读条、23 码可达落点、停住时清锁）。撤掉艾欧纳分散站位（hol_spread 证明无效）和临时诊断。
- 用户口径：这一批没有问题（全击杀、零死亡、无中止）即算闪电大厅通关。

# hol_passfix：pass 段离队且挨打的队员按"战斗中"处理（ws-hol-1212f = 1212e + DungeonRunActions GroupReady）

- 依据：hol_final r5 萨满死亡；36 场 pass 段都有 >35 码分开，6 场 ≥20 s，都是 "Swhekcenfive NN yd away progress=532"，
  Slag 免疫自然、萨满打不死也脱不了战；"yd away" 的补救都排除战斗中队员，"走向被打队员"不认 pass 分支。
- 改动：GroupReady pass 分支，>35 码且有攻击者的队员设为 fighting（原因 "in combat NN yd away"），领队走过去。
- 指标：pass 段队员 >35 码的最长持续秒数（前六批 2–55 s）、领队日志 "in combat .. yd away" 次数、熔渣坑死亡；整批零死亡即通关。

# hol_kite：艾欧纳分散阶段按火花位置跑开（ws-hol-1212g = 1212f + DispersePositionAction 重写）

- 依据：火花追人 4.9 码/秒（模板 speed_run 0.7，实测 p99 5.0），玩家 7 码/秒；固定点站着必被追上（每场 Arcing Burn 58–98 次、约每批 1 死）。
- 改动：最近火花 <14 码时，16 个方向各 10 码，取离所有火花最远且整条路径可达的点，FORCED；火花未出现时以艾欧纳为威胁点。
- 指标：Arcing Burn 每场次数与单人最高承伤（前几批 58–98 次、21–31k）、艾欧纳段死亡；整批全击杀零死亡无中止即通关。

# hol_bound：ws-hol-1212h = 1212g + 合并 fork main（魔环 b5bb1150、raidtest 557d7a3）+ 审查修正 + 火花躲避避开未开怪

- 火花：跑开的落点离任何未进战斗的敌对单位 ≥30 码（hol_kite r3 萨满跑进南侧 28825/28826 组死亡）；火花消失后不再躲隐身的艾欧纳。
- 洛肯：落点最多偏离正背向 90°、无可达点时退回 MoveAway；监听与动作统一 22 码；钩子只挂 OnSpellPrepare。
- 段指标：艾欧纳段 Arcing Burn 次数与死亡、离开艾欧纳大厅 >40 码的人次；洛肯新星命中；其余段不应变差。
- 已知未处理：熔渣坑萨满被免疫自然的 Slag 缠住（r1 两死）、1160 先锋巡逻毒矛（r6 两死）、r1 坦克 20 瓶茶喝光后等回蓝 300 s 中止。


# hol_hole：ws-hol-1212i = 1212h + 三项（不同段、各自计数，按 dungeon-run 技能合批）

| 项 | 段 | 计数（命令在管理库 scratch：under.py / drinkloop.py / healgap.py / arcdist.py） | 基线 |
|---|---|---|---|
| node 500 东移 4.8 码离开熔渣坑地面洞（路线） | pass 420–575 | under.py：成员在地板下（z<21.5）秒数 | 48 场中 8 场 >0，合计 1,396 人·秒 |
| 喝水与"被叫起"一致：IsGroupJumped 时不喝（共享层，已审查） | 全程 | drinkloop.py：同一 bot 3 s 内再开一瓶的次数 | 每批 0–22；≥6 的 3 场 |
| 火花躲避 25 码拴在艾欧纳身边，拉回时不靠近火花，无候选时放开拴绳 | 艾欧纳 | healgap.py：艾欧纳战治疗距坦克 >40 码秒数；arcdist.py 火花命中 | hol_kite 28–85 s / 命中 0–9；passfix 5–22 s / 66–80 |

审查（只读子 agent）结论与处理：喝水判据与站起判据保持同一条（审查提的"被钉住成员使全队无法喝水→mana low 卡住"在补丁前同条件下喝了也被叫起，不是退化，记为风险）；拴绳拉回改为不靠近火花、无候选时放开（已改）；wait 方案改为直接移 node 500（节点是领队的移动目标，wait 挡不住 node 500 贴洞）。

# hol_rest：ws-hol-1212j = 1212i + 三项（不同段、各自计数，合批）

| 项 | 层 | 段 | 只有它会动的计数 | 基线（9 批 54 场） |
|---|---|---|---|---|
| 开怪前先休息：下一个普通 pack（无 hold/fight/from、非 boss/波次/派兵）的空闲怪在 aggro+10 码内、同层，且有未在战斗的队员法力 <HighMana(65%) 或血量 <MediumHealth 时，GroupReady 判"没就绪"，领队在圈外停下、全队在那里喝 | 共享层 DungeonRunActions（已过两轮只读子 agent 审查） | 全程 | pack 203 由非坦克先接触：13/54；drinknear.py：开喝时 25 码内有空闲敌对怪 | 13/54；hol_bound 每场 0–9 次 |
| pack 1160 拉怪点北移 10 码：from=1070.0,-216.0,61.2（原 1072,-226） | 路线 | 1160 | 坦克在拉怪点等待秒数；≥180 s（等满走过去）场数 | 中位 98 s；5/51 |
| pack 627 从坡顶看得见的位置拉、等 655 巡逻往北走远（clear=126955:20）、退到坡道中段 1348.5,-221.0,41.7 打并让全队留在那里（stay=1）；655 同一战场 | 路线 | 579–671 | 655 与 627 同场：38/53；627 拉怪点等满 120 s：48/48 | 38/53；48/48 |

审查记录：
- 第一版"不在空闲怪仇恨范围内吃喝"（FoodActions）被否：开放世界随机 bot 低蓝连刷（喝水 4.2 被禁后刷怪 4.0 接手）、战后 25–31 码休息点变禁喝区、VH 笼中 boss 等 NON_ATTACKABLE 误报、WalkToTankFirst 照样把人带进圈。已撤，未上。
- 第二版"领队退回上一节点再等"被否：魔环可能退到隔空平台、5 码余量被 stopWalk 截停、MoveTo 重复被拒漏给喝水、掉队者边界来回摆动后跳过 pack、魔枢 hold 点误伤。已撤，未上。
- 采用审查建议的第三版（只改 ready 判定，不发起移动；法力/血量单调回升不摆动）；复查两条必改已改：跳过在战斗的队员（熔渣坑 pass 段不卡）、不要求视线（拐角后的怪进视线时已太近）。
- 627 改法的依据：子 agent 统计 627 开怪时 655 巡逻相位在 41–54/1 s 的 15 场 0 场同场；坡顶看得见 627 的点离巡逻环都只有 15–20 码，所以按时机拉、拉回坡道中段打。拉怪点视线开跑前在空闲 realm 实测（见 FINDINGS）。

# hol_norest：ws-hol-1212k = 1212j 撤掉“开怪前先休息”（hol_rest 中目标计数没动：203 非坦克先被盯上 2/6→3/6、近怪开喝 14→26）。
路线保留 1160 拉怪点与 627/655 改法。判据：6/6 击杀、0 死亡、0 中止；对照 hol_rest 的 1160/627 计数应持平。

# hol_spot：同 ws-hol-1212k，只改路线 pack 627 from=(1346,-206,50.3)（离 Firestorm 游走观测位置 ≥20.6 码，对其出生点有视线 21 码）。
计数（基线 18 场）：627 由 Firestorm 先盯上坦克 18/18；坦克打 627 时在坡道中段（y≤-210）0/18；655 在 627 打完前进场 4/6；蒸汽爆裂打非坦克约 50/批；死亡。

# hol_ring：ws-hol-1212l = 1212k + 火花躲避边界改为"治疗守在艾欧纳 25 码内，其余人守在治疗 35 码内"（原来全员离艾欧纳 25 码）。路线同 hol_spot。
计数：Arcing Burn 每批命中与单人最高（基线 无拴绳 9/13、25 码拴绳 121–232）；艾欧纳段死亡；艾欧纳战中新进战的非艾欧纳怪；627 计数沿用 hol_spot。

# hol_579：同 ws-hol-1212l，只改路线 pack 579 from=(1332,-229,37.8)（离 579 游走范围 ≥22.6 码、离 571 22.8 码，对 126946 中心 27 码有视线；原拉怪点 12 码看不见怪）。
计数（基线约 78 场）：skip item=25 24 次；579 由坦克远程拉（复仇者之盾）0/30；拉怪点等待 trace 7–12 条/场；579 段死亡。

# hol_spotover：ws-hol-1212m = 1212l + 共享层：拉怪点等满后走过去拉，不再被送回拉怪点；离开拉怪点超 5 s（打架/休息）回来重新计时（审查必改①）。路线同 hol_579。审查结论与反例（Nexus 1640 每场会多拉一次 Crystalline Protector、HoL 1160 旧点等满会追巡逻）记在 FINDINGS，跨副本回归时核对。
计数：579 Firestorm 126958 被 skip（基线 6/6）、被坦克拉到并打死；"spot wait over" 行数；拉怪点等满后走出去时 2 码内有别组怪进战；死亡。

# reg_a：跨副本回归，最终二进制 ws-hol-1212m。共享层改动：①GroupReady pass 段（只有 HoL 路线有 pass，其他副本不受影响）②队伍挨打时不喝水（IsGroupJumped，全副本）③拉怪点等满后走过去拉+5 s 间隔重新计时（带 from= 的路线：DTK 20、AK 14、GD 13、魔枢 5、HoS 5、UP 4）。
计划 1:nexus 2:dtk 3:ak 4:gd 5:hos 6:up。看：击杀/死亡/中止；"spot wait over" 行与随后 2 码内进战的别组怪；魔枢 1640 是否拉到 Crystalline Protector 126618、有无连带；喝水被打断次数。

# reg_b：跨副本回归第二批，同二进制 ws-hol-1212m。计划 1:nexus 2:uk 3:vh 4:cos 5:fos 6:toc。看点同 reg_a。

# reg_c：ws-hol-1212n = 1212m + 拉怪点等待只在推进动作 >10 s 没跑（领队打架）时重置（reg_b 魔枢 1676 卡死的修正，只读审查：可以上）。计划 1-3:nexus 4-5:hol 6:ak。看：魔枢 item 39 是否 spot wait over 并拉到/跳过、"restarted after" 次数、HoL 是否保持零死亡。
