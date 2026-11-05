# 英雄岩石大厅整本通关（本机，2026-10-07/08）

## 2026-11-06 边界侧移（00:14已收尾，安全散开未验收）

playerbots bba8a50f只在原12个直线散开候选均无改善时，把越界方向投影回原范围内侧寻找弧向侧移；保留地板/当前间距/活动spline/MoveTo守卫。580个真实函数体检查、-j4构建、CPP linter/改动行格式通过，core162f697b6、raidtest cfc87ac未改，未推送。原法师两次死亡分别有“能移动却无候选”与“地刺低血后冰箱不能移动”，没有强行取消保命技能或修改核心。

P1原正常规则单bosskill/0死，35条arc接受、28条后续观测距请求≤1码；最终同源码/binary N1固定入口整本 **1 kill/4 wipe**（前置1、Krystallus1、Tribunal2），唯一通关零死亡。四场Krystallus暴露、三场完成，法师直接碎裂死亡0/4，治疗仍1/4，最高同次14,105；不是安全散开或胜率收益结论。N1接受110条arc，85条之后2秒执行观测距请求≤1码，坦克散开接受0；不混算P1/旧N3或替换失败。

下一明确候选是导航真实终点参与评分/准入：治疗失败现场请求(978.78,804.35)，spline终点(981.83,802.97)，差3.348码；原生路径虽NORMAL仍复现3.4码差，不能仅检查路径标签。首轮准备间距不足和Tribunal护卫/Gaze失败另列。11-06 00:14:59全部自然收尾，八库未闭合0、端口/world/helper停，30份快照valid/cheat0匹配基线、32原配置及冻结输入不变、无睡眠中断，MySQL保留。[固定协议、逐次死亡与剩余边界](../../../investigations/hos-shatter-arc-2026-11-05/README.md)。

## 2026-11-05 实际散开/移动窗口（23:04已收尾）

playerbots eec60cb6提前准备散开，最终f5822ae5补Ground Slam清victim后的角色坦克保持及当前/活动终点一致评分，候选仍须改善实际间距，保留地板/圈外/步长和正常技能。469个实际函数体检查、-j4构建/规范通过，core162f697b6、raidtest cfc87ac未改，未推送。

最终固定N3原入口整本 **3 kill/2 wipe**（前置、Tribunal各一），四场完成Krystallus、治疗碎裂死亡0/4，一场零死亡整本通关；两场法师仍被坦克碎裂击杀，治疗最高同次14,809，不能宣布全体安全。实际117条准备移动接受、306条victim为空的角色坦克保持、坦克散开接受0、9条新评分准入；请求接受不保证到达。下一项法师实际安全间距/石化窗口，再处理Tribunal护卫压力。

第一阶段N1旧eec60cb6独立2/5；P1/P2单boss检查点各0死，均不入整本。最终版N2因合盖睡眠/约1077秒world停顿整批失效，五条入口aborted原记录保留、有效验收0；用户确认保持开盖后另开N3，不替换其正常失败。各批原Heroic/heroic5gear-n5talents-v2/cheat0/路线不变、不人工干预。23:04:44全部自然收尾，八库未闭合0、端口/world/helper停，85份快照匹配基线、冻结输入不变，MySQL保留。详见[固定协议、逐场死亡与限制](../../../investigations/hos-spread-window-2026-11-05/README.md)。

## 2026-11-05 火元素召唤门禁（18:51已收尾）

playerbots 8c8d5e27仅让七种既有召唤动作同时识别当前选中的活Krystallus。D0证实萨满本人威胁表为空/combat=false、但战斗引擎已选中boss，旧find target空即放行，随后火元素召唤OK；不是动作别名漏配。39个实际旧/新函数体断言/-j4/CPP linter/改动行格式通过，未改共享选敌、职业/散开/地形/配置，未推送。

固定F1正常规则房间单boss **5/5 kill**；26次相同识别缺口全部阻断，boss交战后火元素施法0、元素碎裂0，普通前置召唤3次仍允许。D0执行观测独立排除效果分母，不与旧S1单boss4/5或旧N1整本3/5混算、不宣称胜率提升。治疗仍三场死于队友叠加碎裂，安全散开未验收；下一项实际安全间距与运动窗口，未选中boss前/已有宠物不在新分支覆盖。

30份快照valid/cheat0、规范指纹匹配基线，八套配置及冻结输入不变；18:51:15全部自然闭合、服务/helper停，八库未闭合0。版本、逐场终态、召唤时序与剩余死亡见[本轮调查](../../../investigations/hos-summon-gate-2026-11-05/README.md)。

## 2026-11-05 碎裂实际散开（18:19已收尾）

playerbots e72ee064修复两处已证实阻塞：击退圈外原35码门禁拒绝全部候选，以及同时移动的队友选择同一终点。保留地板/高度安全，圈外只准不更远，评分复用队友当前点和活动spline终点。18个真实函数体断言/-j4/linter/改动行格式通过，core/raidtest未改，未推送。

固定S1五场正常规则房间单boss **4/5（1wipe）**；S0独立观测排除效果分母，不与旧N1整本3/5混算。全范围拒绝/100ms内同时同终点/16,727单击未再记录，实际队友已相距13–18码，但五场都有碎裂减员、治疗仍两场死亡，**安全间距未验收**。唯一wipe治疗遭萨满2411+法师10756+既有火元素15400=28,567；另一治疗同次21,190。下一项先处理召唤门禁漏过，再验证实际安全间距与固定版整本，不能仅据“不是16,727”判定根治。

30份快照valid/cheat0、匹配既有装备天赋基线；18:19:42全部自然终态、八库未闭合0、worldserver/helper已停，输入指纹不变。固定版本、逐场终态和原始伤害/位置见[本轮调查](../../../investigations/hos-shatter-spread-2026-11-05/README.md)。

## 2026-11-05 地板外快捷路径判据（17:49已收尾）

playerbots ddca2ff6仅修复SearchForBestPath深层地板fallback：0x11是未使用navmesh的快捷路，不能用它证明无碰撞地板上的请求高度可达。旧flee目标只读重放确认该形态，核心collision从平台内会截回边缘，保留核心正常击退。13个实际源码体断言、-j4构建、linter/改动行格式通过；raidtest cfc87ac只加只读探针。

固定N1候选五场 **3/5（2wipe）**，C2旧e7f8a2c0独立一场 **0/1**，全部自然闭合、不替换/混算、不从n=1对照量化改善。两次候选失败均由Krystallus碎裂起始（治疗单次16,727；一场随后领队恢复冻结）。六场完整map599位置审计最低z均≥184.65，未记录旧地下存活形态，但不能称原整条落层机制已现场验收。40份快照valid/cheat=0、匹配原基线；17:49:17八库未闭合0、全部测试服务/helper停。下一项Shatter实际散开，兼顾既有召唤物碎裂，不取消地形防护。版本、坐标输出与逐场死亡窗口见[本轮调查](../../../investigations/hos-knockback-floor-2026-11-05/README.md)。

## 2026-11-05 视线外持有者准入修复

原终态engine=1是非战斗AI引擎、combat=true是角色标记；可攻击列表因LOS为空，原始getAttackers却同时挡住路线Trigger/isUseful。c1be01d8统一两处门禁读已有缓存，保留GroupReady等待、攻击LOS与既有15秒步行恢复；最终e7f8a2c0仅再用RefGet避免向量复制，结果/刷新语义等价。H1固定c1be01d8五场 **2/5（3wipe）**；旧46c6c853独立C1一场 **0/1 Krystallus wipe**，均原Heroic/heroic5gear-n5talents-v2/cheat=0入口、无人工干预、自然闭合，不混同上轮B1/B2。H1失败为Krystallus两场（含领队死亡恢复冻结）与Tribunal一场；未从小样本断言胜率改善。

已有恢复段尝试在现场出现，但原49%HP/近距视线外Shaper点未复现，不能宣布异常几何已解除。D1 realm7/run2475设置未达门槛、临时设置已精确恢复；D2 realm7/run2476十二分钟未获合格快照、未改策略或移动，15:43:02软停止。二者永久排除整本统计，不追加候选；15:45:09八库未闭合0、全部测试服务/helper已停。下一步保留异常持有者形成前后的NPC移动/技能及真实合法视线恢复覆盖，不能预设击退根因。固定版本、前后源码断言与几何证据见[本轮调查](../../../investigations/hos-combat-holder-2026-11-05/README.md)。

三场H1失败细化：realm1/run2483治疗被同次Shatter18,626伤害瞬杀；realm3/run2489法师先死于碎裂，治疗随后以EFFECT运动降到z≈0，余四人死亡、治疗地下存活，最后按领队死亡/路线冻结记wipe；realm2/run2475护卫反复攻击输出和治疗，末120秒护卫伤害占58.1%。坦克有嘲讽与奉献，不能说完全无接怪动作；治疗有蓝，不能归缺蓝。下一步分别核查技能击退落点、散开实际距离、护卫接手后转目标。逐次命中、动作/位置、确认与推断边界见[失败分析](../../../investigations/hos-combat-holder-2026-11-05/WIPE-ANALYSIS.md)。本次仅只读归因，无新场次或行为改动。

## 2026-11-05 共享停滞修复（本轮五场已闭合）

core162f697b6 / raidtest ab1ce4e固定；Heroic、heroic5gear-n5talents-v2、cheat=0、原入口整本，无人工聊天/走位干预。聊天已修而饮食未修的B1（ws-chatfixdiagb-1105）**1/5**：3 wipe、1 aborted；饮食修正B2（ws-foodfixdiag-1105、尚无导航修改）五场已于13:40:04全部自然闭合，结果同为 **1/5、3 wipe、1 aborted**，不与旧0/4或B1混算。

playerbots `60756398` 两处饮食判据加入NOT_SEATED，排除坐姿下的被动恢复；现场常驻42115/47821等interrupt=0，真实饮水43183包含该位。B2已记录满资源被动 `seat_interrupt=false` 与真实饮水 `true`；源码条件断言通过。此项机制闭合不代表HoS已稳定。B1团灭可归到Krystallus/Tribunal；B2 realm3/run2488为0死的独立战斗停滞，Dark Rune Shaper距坦克5.5码、LOS=false、path=0x04（INCOMPLETE），不能归为假饮食。

固定清单、逐场终态/死亡窗口、版本及下一步见[共享停滞记录](../../../investigations/post-merge-stalls-2026-11-05/README.md)；运行中最新位置有落库延迟，缺失/未到点判断须等终态flush复核。

## 2026-11-05 上游同步后补回归

固定 ws-sync1104b / core162f697b6 / playerbots e0f7c0e0 / raidtest ab1ce4e，Heroic、heroic5gear-n5talents-v2、cheat=0、入口整本；新四场 **0/4 通关**：realm6/run2474、realm8/run2475 在 Krystallus 段团灭，realm5/run2447 在 Tribunal 段崩盘（末次怪物伤害为27983；领队离场后延后记 wipe），realm7/run2470 在 along128 满资源仍等待萨满吃喝，644.511秒、0死卡死中止。11-04 的单场 0/1 来自更早的 ws-sync1104，尚无 DTK 共享层修复，因此只作历史对照，**不能合并成 0/5**。当前新基线未验收，不得继续标为“正常、无退化”。没有由这些结果证明具体上游提交造成回归。

开场快照全部 valid/cheat=0；满资源卡死与已定位的交易中自身附魔缺陷是两种形态，待读取具体坐姿/恢复光环（BACKLOG #26）。首个启动器中断批次永久排除。逐场结果、事件和日志见 [11-05 实施记录](../../../investigations/upstream-sync-2026-11/IMPLEMENTATION-2026-11-05.md)。下方“未合并 backlog/vh”为10月历史分支状态，相关代码现已进入主干。

> 场景 `heroic-hos-run-h5g`（ilvl 200 档），检查点 `heroic-hos-run-from-brann-h5g`；路线 `599-halls-of-stone.route` 由 `tools/route-gen/overrides/599-halls-of-stone.{txt,skeleton}` 生成（骨架手拼：旅行节点路径 + Maiden 直线 + Brann 护送路径 280701）。playerbots `backlog/vh`（未合并），raidtest `backlog/vh`。

## 结果

整本通关 **7 次**：2339、2345、2363、2364、2365、2369、2370（2276–2750 秒）。最近两批（2360–2370，改完 Krystallus 后）11 次有效 5 次通关；进入 Tribunal 的 5 次全部打过。失败：Krystallus 偶发多人 Shatter（2360、2368）、开局走廊/大厅多拉（2361、2362、2367）、北侧 (1001,862) 掉出地图（2366）。

## 打法与修正

- **Brann 四次对话**用路线条目 `gossip`（对话不可用时在他身边等）：护送 → 开 Tribunal → 离开 → Sjonnir 门口开门。Tribunal 的波次用 `summoned repeat=1`。
- **护送前先清护送路线上的 Construct**：Brann 护送中进战斗后脱战，脚本清掉他的路点移动（`brann_bronzebeard.cpp` EnterEvadeMode），他停在原地，护送永远走不完（2331、2332）。
- **入口第一组**在门口远拉（等巡逻 Theurgist 走开），否则巡逻与两只 Construct 一起来（2336）。
- **走廊两组**（Giant 组、Warrior 组）去程就清（2344）。
- **中央大厅三组巡逻**：先 Construct/Shardling，再东走廊拉东西走的一对，再从 (1048,668) 拉南组、(1038,668) 拉北组（2330、2342、2361）。
- **Krystallus**（`HoS` 策略）：
  - 散开限定在他 35 码内、不往低处也不往高处走、主坦克不散（无界散开把人推下平台、坦克爬上岩坡掉出地图：2333、2334、2343、2350、2341）；
  - 禁用召唤帮手（火元素/镜像等会被石化并对全队 Shatter 8–25k：2347、2351、2352）。
  - 带房间隔离 `heroic-hos-krystallus-evidenced-room-h5g` 5/5（每场 1–3 死）。

## 遗留

- Tribunal 仍是装等压线点（整本里约一半能过）。
- Krystallus 偶发 2 人同时被 Shatter（2360）。
- 中央大厅北/南组偶发一起来；2361 后改为先南后北（待验证）。
