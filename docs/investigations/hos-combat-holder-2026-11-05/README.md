# HoS 视线外战斗持有者（2026-11-05）

## 本轮结论（15:43全部收尾）

**已修复两处恢复准入条件冲突；原近距Shaper异常几何的脱困尚未验收。** 最终playerbots `e7f8a2c0`（同一codex分支，tracked clean），局部源码仅两处门禁使用已有只读attackers缓存；保留GroupReady、真实攻击LOS及15秒普通MoveTo恢复。前后门禁断言、实际缓存刷新/复制断言、C++ linter、改动行格式与worldserver -j4构建通过，未推送。

- 完整场次固定c1be01d8版H1 **2/5（3wipe）**，旧46c6c853独立C1 **0/1**；六场全部自然终态。H1失败为Krystallus两场（含领队死亡恢复冻结）及Tribunal一场。最终e7f8a2c0只改缓存引用读取，有单独构建/等价断言与诊断，不能把H1直接写为最终binary的五场成绩。
- D1 realm7/run2475：接管晚于自然资格窗口，未确认旧点起始状态；六次普通go后未进行第二程，15:22:35软停止，原始策略/持久化设置已精确恢复。它是控制设置失败，不能据此判原几何通过或失败。
- D2 realm7/run2476：同最终binary，12分钟内未取得合格的实际快照，15:43:02按预设软停止（721.742秒、deaths字段1）。只读快照拒绝了SQL预筛出的战斗中/已离开位置角色；**没有执行NC、go或持久化写入，没有进行几何探测**。D1/D2永久排除整本统计，不追加D3。
- 15:45:09核对：八库未闭合均0、八个worldserver端口无监听，本轮relay/caffeinate已停；MySQL保留。两处源码、最终binary及原六场24份配置哈希均未改变，D1/D2另10份开场快照valid/cheat=0且与C1/H1指纹一致。见 evidence/final-round-verification.json；较早final-verification.json只对应C1/H1收尾。

三场H1失败已补充[逐场死因分析](WIPE-ANALYSIS.md)：realm1治疗被英雄碎裂三源合计18,626瞬杀；realm3先碎裂减员，随后治疗以技能效果运动落入z≈0并无法有效治疗/复活，四名成员死亡后等待469.229秒才记路线冻结wipe；realm2护卫持续压非坦克，末120秒占NPC伤害58.1%。后续战斗修复优先核查治疗异常落点（不能仅凭last_move=flee归因）、Shatter实际散开，再单查护卫接手链。此为只读分析，没有修改代码、编译或新开场次。

下一步是从原异常持有者形成前后的NPC位置/移动/技能事件找正常规则下可复现的几何条件；现有证据不能确定击退根因，不能为获得结果清战斗、移怪或选无地板的LOS点。原近距形态现场覆盖、实际恢复至合法视线位置与HoS整体稳定性仍留在BACKLOG #28；本轮不再扩展候选。Krystallus/Tribunal崩盘单独处理。

## 任务与基线

继续BACKLOG #28，沿已有 `codex/post-merge-stalls-1105` 分支；管理库73f380e、core main162f697b6、playerbots46c6c853、raidtest devab1ce4e。playerbots起点tracked clean，管理库既有混合文档/脚本改动保留。编译沿用户继续实施授权、仅worldserver增量-j4，不同步上游，不改装备/难度/cheat/怪物/战斗标记。

上轮B2 realm3/run2488/attempt1788429711在1070.9,672.1,202.6停滞，0死；Shaper27965/spawn126719 HP49%、LOS=false、path=INCOMPLETE，角色combat=true/victim=0。注意源码枚举 `BOT_STATE_COMBAT=0`、`BOT_STATE_NON_COMBAT=1`：日志engine=1表示非战斗AI引擎，不能把角色战斗标记等同于AI引擎状态。原始终态见[上轮状态](../post-merge-stalls-2026-11-05/evidence/b2-hos-realm3-last-states.tsv)。

## 调查与最小候选

- AttackersValue从队伍威胁表收集，再由IsValidTarget的LOS条件过滤；TankTarget等复用该缓存。视线外持有者不会成为可攻击目标，符合当前选择器定义，不全局放宽它或AttackAction的LOS安全检查。
- DungeonRunTrigger与DungeonRunAdvanceAction::isUseful却用原始getAttackers决定是否允许路线动作；原始攻击者非空、可攻击缓存为空时，两处都拒绝，已有15秒后走向持有者的恢复段无法运行。
- 候选仅将这两处门禁改用已有缓存attackers；GroupReady仍按原始攻击者保持队伍等待，恢复段仍通过普通MoveTo取得视线，真实可见战斗仍由战斗AI处理。保留死亡、资源、等待计时、pass与移动安全限制，不新建动作/配置/全图扫描。

## 预声明验证（在跑前固定）

1. 编译实际源码两处门禁的小断言：旧门禁拒绝“角色战斗中/raw非空/可选空”，新门禁放行；有可选目标仍拒绝、非战斗/无攻击者/死亡/无路线及pass保持原规则。断言验证准入条件，不能冒充真实绕行执行。
2. 构建与规范检查通过后，H1 realm1–5各一场原版 `heroic-hos-run-h5g`，共五场，候选包含上轮聊天/饮食/导航修复及这两处门禁修改；C1 realm6一场相同入口/装备场景但固定旧46c6c853 binary，独立对照，不与上轮foodfixdiag或H1混分母。
3. Heroic / heroic5gear-n5talents-v2 / cheat=0，所有完整场景不人工聊天、移动、改策略，不清怪/战斗标记；只读inspect/事件查询可用。全部观察自然finished_at，保留失败，不替换、不补胜率。特定恢复段应由既有debug日志与终态前后事件证明；未捕获则记执行未覆盖，不由“没卡死”宣称机制通过。
4. 每realm的固定run/attempt、binary/源码/路线/配置指纹及开场快照保存到evidence；实时SQL位置可能延迟，失败或未到点判断须等终态flush。
5. 全部闭合后停止本轮worldserver/relay/caffeinate，保留MySQL与用户既有改动；更新遭遇/台账/下一步，完整阶段再提交，未授权推送。

## 只读几何探针（14:20，运行中旁路观测）

旧卡点至旧Shaper点双向均为0x04部分路径；前向包含原生中间点1068.62,675.39,202.57，从卡点到该中间点为NORMAL。静态LOS仍受遮挡，目标点vmap_floor_to=INVALID_HEIGHT；不能把路径数组附加的末点等同于可走地板。北侧某点有LOS却同样无vmap地板，故不能据LOS alone作为安全落点。探针只计算几何、没有移动角色；新门禁的实际恢复仍须现场日志/终态前后动作证明，未放宽地形或移动限制。见 evidence/readonly-probe-commands.txt / readonly-probe-output.txt。

## 源码准入修复阶段（14:35）

两处准入条件已通过实际源码断言、构建、linter与改动行格式，独立提交为playerbots `c1be01d8`；tracked clean、未推送。H1在飞二进制仍为构建时46c6c853+candidate.patch，对应源码内容在提交后逐文件SHA复核不变，binary SHA亦不变；映射见 evidence/source-commit.json。此提交只闭合准入条件缺陷，不将尚未捕获的异常地形脱困宣称为完成；完整六场继续观察自然终态。

## 收尾读取优化与D1几何检查（预声明）

源码复核确认Value::Get按值返回向量，已有AI_VALUE_REF/RefGet在同样刷新条件下按引用返回。`check_cache_reference.py`编译实际Get/RefGet方法验证刷新/空列表结果一致、6次缓存读取复制降为0；只会在C1/H1全部自然闭合且原服务恢复停止后，将两处门禁改用该只读引用接口。H1始终归属c1be01d8/2f890884原binary，不把后续优化后的binary混入它的分母。

D1另开realm7一场原入口HoS作**排除整本统计的几何诊断**，最终候选不改其他规则。自然清过中央大厅后，选一名存活/脱战的跟随者，以现有nc/go普通指令暂去follow/stay/loot/gather，正常走到旧坦克点(1070.9,672.1,202.6)，再请求向旧Shaper点(1068.2,680.1,203.7)走，读取实际位置处的静态LOS/地板；不传送、不改NPC/仇恨/血量、不清怪。每程最多6次普通继续请求、旧点后的运动观察至多45秒；如12分钟内无法自然到达设置条件，记未达门槛并软停止，不追加替换。

目的仅检查既有MoveTo在该静态几何能否取得合法视线，不冒充真实Shaper战斗复现。成功须在清理动作前、实际合法地板上取得LOS；终态flush后复核。恢复四项临时策略的原始开关后软停止，等finished_at，再停止该realm/helper；失败同样保留，不把诊断算通关或靠强制坐标凑结果。

## C1/H1自然终态（全部闭合，14:55:52）

| 批次 | realm/run | 结果 | 时长秒 | deaths字段（不同阵容成员） | 失败范围 |
|---|---|---|---:|---:|---|
| C1旧46c6c853 | 6/2479 | wipe | 959.335 | 5 | Krystallus |
| H1 c1be01d8 | 1/2483 | wipe | 1007.759 | 5 | Krystallus |
| H1 c1be01d8 | 2/2475 | wipe | 1728.189 | 5 | Tribunal |
| H1 c1be01d8 | 3/2489 | wipe | 1404.185 | 4 | Krystallus后领队死亡/路线冻结；依现有规则判wipe |
| H1 c1be01d8 | 4/2491 | kill | 2302.256 | 4 | boss state completion |
| H1 c1be01d8 | 5/2453 | kill | 2236.919 | 2 | boss state completion |

H1 **2/5（3wipe）**，C1 **0/1**；不与上轮B1/B2各1/5混算，不由n=1对照或小样本证明胜率收益。原始逐场终态和实际死亡窗口见 evidence/{c1,h1}-terminal.tsv / closed-summary.json / *-closed-window.txt。长等待的失败用最后阵容死亡前120秒定位崩盘，而非只截终态前120秒，以免漏掉领队死亡后的恢复等待。

30份开场快照均valid/cheat=0，五职业分别唯一装备/天赋/技能指纹，并与上轮冻结指纹相同；运行配置只保存哈希，未改基线。14:56:15已停六个worldserver及本轮relay/caffeinate，八库未闭合0；见 evidence/final-verification.json（此文件仅对应C1/H1恢复，D1另立运行/恢复记录）。

H1 realm2/5记录了已有“走向视线外持有者”的尝试（Stormcaller/Protector，含13.6–78.2码、LOS=false），选敌缓存为0的上下文另存h1-realm{2,5}-recovery-context.txt。日志只证明进入恢复段并请求移动，不证明原近距Shaper形态被复现，也不单凭这行声称走到了合法视线位置；部分尝试涉及跟随者在远处持有战斗，旧版也可能进入这些分支。

## 最终缓存读取版本

最终playerbots HEAD=`e7f8a2c0`，在c1be01d8门禁修复之上仅将两处Get改为已有AI_VALUE_REF/RefGet，缓存命中时不复制向量；过期刷新与结果等价。门禁断言（含缓存非空滞后时保守等待）、实际Get/RefGet刷新/复制计数断言、C++ linter、改动行clang-format、源码diff-check均通过；-j4构建成功。最终binary SHA=`eeb676b96b8dade68b17e0199e9af8731ec9c8edb1690248cc2a010e4038b958`，构建时c1be01d8+引用读取差异映射到此提交，源码内容不变。

H1始终测试较早c1be01d8/2f890884版，不将它写为最终binary的整本成绩；D1使用最终版本作单独几何/运行检查。GoAction的分号坐标输入在LOS不通时调用同一MoveTo，normal_only=false、exact_waypoint=false、MOVEMENT_NORMAL，与持有者恢复一致；没有重造走位实现。D1没有真实NPC旧状态，因而只验证静态几何中的正常移动，不验证自动选敌或原战斗复现。

## D1设置结果与D2流程修正（15:25预声明，保留D1）

D1于15:08:52自然达到路线item12、跟随者存活脱战，但人工控制输入到15:13:32才开始；此时法师已在北侧房间(1027.5,835.348,185.751)，距旧坦克点约169码且不在同一高度。六次普通go后45秒快照为(996.741,851.046,185.645)，没有确认旧点起始条件，未启动旧点后的45秒几何判定。保留为**设置未达门槛**，不作导航修复失败或通关统计；不能将控制接管延迟归因于服务器修复。临时NC已用普通命令恢复；PlayerbotsDatabase实际为跨realm共享的acore_playerbots，不能猜作acore_playerbots7。停服后已将仅该测试角色guid1144的策略存储精确恢复为修改前0行；终态、快照、恢复记录均保留。

仅补一个独立D2控制流程修正候选，**完全相同最终e7f8a2c0/eeb676b9 binary，不改源码**；D1不撤销、不替换，两个诊断均永久排除完整分母，不再补更多候选。D2在自然到item12后自动选一名存活/脱战的跟随者，要求只读实际快照仍在旧坦克点40码内、高差<6码，立即保存策略/原持久化设置并执行原四项NC临时撤去与普通go，避免人工接管晚到另一房间。12分钟未达该设置条件则软停止；每程最多6次请求/45秒，第一程快照未到旧点则不进行第二程。第二程的成功仍须清理前、合法地板上的真实位置取得静态LOS，终态flush复核。全部在同一脚本里自动推进与恢复，不人工等待后补判成功。

D2结束将恢复被修改跟随者的四项策略，软停止并停服后按启动前快照精确恢复该角色共享playerbots_db_store；不修改其他角色、战斗属性、怪物或数据库终态。此设置恢复不是改变游戏规则获得击杀。

## D2闭合与最终边界

D2固定realm7/run2476/attempt1788429699，15:31:00原入口启动；预筛数据可能延迟，四次实际inspect没有取得非战斗且旧点附近的合格快照，最后记录combat、(1044.04,739.238,198.345)。控制器没有进入策略修改或第一程，12分钟设置预算到期后软停止，15:43:02自然记录请求停止终态，15:43:04服务/helper停止。`strategy_flags_restored=false`表示本轮根本没有改策略；`profile_guid=null`，无恢复写入。原角色真实战斗形态未重建，诊断不构成MoveTo旧点几何的执行覆盖，也不据此否定已验证的准入条件修复。

D1/D2终态flush后已保存全部四名跟随者的位置/资源/teleport/1953施法事件。D1两次早期teleport与正常Blink1953同毫秒、均早于人工go；不能把正常法术或清理后移动当作普通步行机制的成功。本轮无成功几何样本需要认领。控制命令、快照、配置哈希与准确恢复范围均持久化，未将账号配置或凭据归档。
