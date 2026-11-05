# HoS实际安全间距与移动窗口（2026-11-05）

## 最终结算：N3完整五场已闭合（23:04）

最终playerbots **f5822ae5**，前一提交eec60cb6提前散开；最终修正坦克角色早退及当前/活动终点一致评分。core162f697b6、raidtest cfc87ac未改；四线程构建、469个实际函数体检查、CPP linter及改动行格式通过，整文件既有警告保留。没有更改装备、难度、cheat、路线或核心击退/减速/石化，没有人工战中移动/策略干预。

用户确认保持开盖后启动的独立N3，原入口整本固定5场，**3 kill / 2 wipe，失败未替换**。四场实际完成Krystallus，治疗碎裂死亡**0/4**；第五场前置失败，不能算作Krystallus成功样本。P1/P2检查点、eec60cb6的N1整本2/5各自独立；N2全5条合盖睡眠中断原记录保留、有效验收样本0，不并入N3胜败。

| realm / run / attempt | 自然终态（本地时间） | duration秒 | deaths字段 / 原始人物death事件 | 结果说明 |
|---|---|---:|---:|---|
| 1 / 2489 / 1788429712 | 23:04:33 kill | 2450.686 | 2 / 3 | 法师碎裂、盗贼boss技能、Tribunal法师死亡；自行恢复后通关 |
| 2 / 2481 / 1788429704 | 22:54:39 wipe | 1842.877 | 5 / 7 | 法师碎裂后恢复，最终Tribunal治疗先死并崩盘 |
| 3 / 2495 / 1788429718 | 22:30:21 wipe | 371.698 | 5 / 5 | Krystallus前置Theurgist/Warrior压垮队伍，无本轮散开执行 |
| 4 / 2497 / 1788429721 | 22:59:12 kill | 2089.013 | 0 / 0 | 零死亡整本通关 |
| 5 / 2459 / 1788429682 | 22:57:56 kill | 1999.585 | 2 / 2 | 前置坦克死亡后恢复、Sjonnir盗贼死亡，通关 |

deaths字段不是原始death事件总数，不能用alive=5/5或字段2声称没有此前死亡。逐条时间、技能、来源、死亡精确坐标见[evidence/n3-summary.json](evidence/n3-summary.json)，完整重算见[evidence/analyze_window.py](evidence/analyze_window.py)与[evidence/analysis.json](evidence/analysis.json)。N3中间boss完成另有[evidence/n3-progress.jsonl](evidence/n3-progress.jsonl)只读实例保存状态，事件订阅过滤限制见[evidence/observation-limits.md](evidence/observation-limits.md)。

### 已验证行为与剩余风险

- 四场共117条准备阶段MoveTo接受，306条角色坦克在victim已空时保持记录，坦克散开MoveTo接受0；这只证明不再由本Action发出坦克散开请求，正常击退和其他运动照常生效，不保证坦克物理坐标不动。
- 9条实际新评分准入（另P2一条）同时通过当前间距改善门禁；moved=true不等于已经抵达或达到免伤距离。函数体矩阵432状态中，331个旧接受目标保留，新增29个合法改善；专项复现见incoming-before.cpp/.txt，469检查原输出见p2-checks.json。
- 四场治疗收到的最大250ms合并碎裂分别14,809 / 1,264 / 13,522 / 2,544，均存活；**不能据此验收全体安全散开**。realm1法师877597ms被坦克61547=10,276击杀（死亡精确平面距约13.76码），realm2法师744135ms被坦克61547=10,518击杀（约17.69码）。realm1盗贼900939ms最后伤害是boss59744=4,556，不误记成碎裂。下一项优先核查这两次法师在准备/减速/石化窗口的实际移动、施法取舍与坦克相对距离，再处理Tribunal护卫压力；不通过扩大无地板候选或改核心技能规避。
- realm2 Tribunal治疗1803223ms被27983的42724=6,127击杀，随后其他角色死亡，坦克1842873ms被27984的59863=2,805击杀；原始7条death含萨满再次死亡，全部保留。realm3前置坦克先被27963的35010击杀，随后Warrior42724及Theurgist59152击倒输出，治疗最后被Warrior普攻击杀；没有Krystallus暴露，不据此推断本轮散开退化。
- N3元素来源61547事件0；min map599 z为184.72–195.04（含正常低层通道），未出现旧z≈0形态，不构成历史落层链根治证明。20码仍只是准备阈值，约1Hz采样和估计Ground Slam起点不能代替逐毫秒移动证据。
- pmon Action 2,397次/51,989微秒，调用加权均值21.689微秒、最大2,229微秒，包含早退及日志；realm3未执行，标为observed=false、均值/最大值null，不伪造0耗时。不同cohort阶段组成不同，不宣称性能或胜率收益。

23:04:44控制器全部自然收尾，23:05:43最终核对八库未闭合0、八端口及world/helper无残留，MySQL保留；85份开场快照有效且指纹匹配原基线，八套32个原配置、冻结源码/路线/binary均未变。P1/N1源码逐blob对应eec60cb6，P2/N2/N3对应f5822ae5且三者binary SHA完全相同；最终区间无睡眠/唤醒转换。见[evidence/final-verification.json](evidence/final-verification.json)、n3-closure.json及n3-power-events.txt。管理库既有混合改动保留，未推送。以下为按时间保留的阶段协议及历史，均已由此终态覆盖。

## 起点与现场证据

管理库106ab68、core main162f697b6、playerbots codex/post-merge-stalls-1105/8c8d5e27、raidtest codex/hos-knockback-floor-1105/cfc87ac。三个源码库起点tracked clean，管理库原混合改动保留；沿用户继续优化授权增量worldserver -j4，不同步上游、不改装备/cheat/难度/怪物/控制效果，不由raidtest代打。

上轮F1单boss五场均kill，但realm2/run2478、realm4/run2494、realm5/run2456治疗分别死于同次队友碎裂15,844/18,225/20,376。三场约1Hz位置均显示击退前治疗位于(985,750)附近、击退落到(971,744)附近，再实际走向另一分支约(988,754)或(989,740)，最终中心间距仅十几码。既有散开不是完全未执行，moved=true也不代表安全。

核心boss_krystallus.cpp在开战15秒Ground Slam，8秒后开始Shatter；事件显示两秒后50833、再5秒左右50812石化，50836每秒叠加、达到5层石化（SpellAuras.cpp）。三次治疗在最后约2秒位置已不变。只靠击退后的减速窗口不能把初始同点队伍充分分开；不放宽地板规则或修改正常击退/石化。

## P1候选与检查点协议（启动前固定）

复用原ground slam Trigger与shatter spread Action：沿引擎已有getHandlers接口，Ground Slam期间仍ACTION_RAID+5=65，平时已交战Krystallus的远程/治疗为ACTION_NORMAL+1=11，低于中度/危急治疗；近战平时不提前离开攻击范围。Action平时最近队友达到20码即停止准备散开，技能期间保留原40码判断；20码是提前分开方向的准备阈值，不宣称其已免疫30码碎裂。原5码步长、12方向、圈内35码/圈外不得更远、地板上下限及队友活动轨迹评分全部保留。

无新动作/Trigger名、配置或状态；原ground slam注册不变，HoSStrategy不再固定写65，按Trigger当前阶段提供唯一handler。引擎在Trigger Check后读取getHandlers；minimal模式静态getFirstRelevance由65变为-1，两者均低于100而跳过，准入不变。只增加已有执行INFO中的slammed、实际跑速与CanMove读数，不改变运动许可。

33个实际函数体断言覆盖原散开边界/准备阈值/远程与治疗角色/非战斗和坦克/动态11与65优先级；-j4/linter/改动行格式通过。

固定P1 realm7一场既有heroic-hos-krystallus-evidenced-room-h5g：Heroic/heroic5gear-n5talents-v2/cheat0、20个原前置正常战斗、原480秒及前置门禁，不人工走位/策略、不替换失败，等待自然finished_at后停服/helper；此检查点永久排除整本分母。临时pmon同口径启停，原配置不变，源码/binary/配置/路线冻结。重点核对首次Ground Slam前真实间距、后的50833→50812窗口、实际碎裂/治疗减员及是否影响治疗和近战。

若检查点支持机制，再固定五场原heroic-hos-run-h5g入口整本并行回归（原4500秒上限，常见40分钟），等五场全部自然终态，不换失败或混入单boss分母；此处为计划，尚未启动整本。每个cohort的run/attempt和输入以evidence/*-runs.json、*-inputs.json为准。

## P1自然闭合与N1整本固定清单

P1 realm7/run2481/attempt1788429704在19:44:25自然kill，177.228秒、0死；5次Ground Slam中治疗收到的3组碎裂总伤分别7000/3229/0。执行日志确实有11/65两种实际队列优先级与减速前分向移动，不据单场称稳定。19:44控制器全部服务/helper停、八库未闭合0，源码/binary/配置/路线指纹不变。检查点源码与候选提交逐blob匹配见p1-source-mapping.json。

**N1启动前固定**：realm1–5各一场heroic-hos-run-h5g入口整本，共5场；同Heroic/heroic5gear-n5talents-v2/cheat0、原路线/原4500秒超时，不改场景或人工干预、失败保留、不替换。使用P1同一源码/同一构建binary的冻结副本，必要的源码提交不改变文件内容。自然finished_at后逐realm停服，最后核对八库/服务/helper/指纹与开场快照；MySQL保留。pmon临时同口径启停，不改原配置。完整结果独立计数，不与P1或历史批次混算。

N1事件导出保留所有非boss_hp事件；boss_hp是每伤害产生的重复HP采样，本轮不整份归档该大表字段，原DB不删改。人物位置/技能/伤害/死亡/路线状态完整导出，足以逐次核对Krystallus/其他段减员，不能用未闭合占位aborted作终态。

## N1已闭合边界记录

realm4/run2495在20:01:27自然wipe，duration902190/deaths5，失败保留；最终全批2/5 kill、3wipe，所有finished_at非NULL，20:27:22控制器已收尾。该场治疗后期同次受坦克9662+法师9311=18,973击杀，先前盗贼和法师也有碎裂死亡。检查点零死不能外推整本安全；最终全批结算前不补样本、不改冻结版本。

该场坦克有18条slammed=true/moved=true散开执行，原守卫只跳过boss当前victim，而核心Ground Slam主动AttackStop清空victim。此为明确后续候选，不把它当成已证明的唯一wipe原因，也未在本批热改。证据见n1-realm4-tank-moves.txt与完整事件；召唤/窗口修复不代表地形和所有角色移动冲突已根治。

完整场景不采中间boss死亡或无订阅目标的50827，已改用只读实例保存状态和标注估计起点的窗口分析，见[evidence/observation-limits.md](evidence/observation-limits.md)。不能用缺失NPC death或尸体位置推断击杀/安全。

## N1完整结算（eec60cb6）

| realm / run / attempt | 终态 | duration秒 | deaths字段 | 直接失败段 |
|---|---|---:|---:|---|
| 1 / 2487 / 1788429710 | kill | 2493.835 | 1 | Mage两次死亡事件，通关 |
| 2 / 2479 / 1788429702 | wipe | 1792.389 | 5 | Tribunal |
| 3 / 2493 / 1788429716 | kill | 2164.731 | 0 | 零死亡通关 |
| 4 / 2495 / 1788429719 | wipe | 902.190 | 5 | Krystallus碎裂起始 |
| 5 / 2457 / 1788429680 | wipe | 1836.327 | 5 | 前置Mage死亡后恢复，最终Tribunal |

四场的实例保存状态确认完成Krystallus/Maiden，一场Krystallus失败；治疗有一场死于该段碎裂。此不是最终版胜率对照，不与P1或旧批次混算。首条进度只看alive=5/5曾遗漏前置死亡，后已逐条补核全部死亡并保留原始记录。

## P2修正与固定协议（启动前）

1. 坦克准入按PlayerbotAI::IsTank保留位置，仍保留非坦克当前victim不散开的旧行为；不再依赖Ground Slam已被AttackStop清空的victim。只记录只读tank-hold INFO，不移动或改boss。
2. 比较基准也使用队友当前点与活动spline终点；同时候选仍必须严格改善当前实际最近间距，避免朝正在接近的队友走。真实函数体已复现旧错误：当前12.20、计入队友即将到达点的现状分0，可行候选分5，旧函数却返回false。469个检查覆盖33基础、4专项、432有限坐标矩阵；矩阵保留331个旧接受目标，新增29个同时改善间距的准入，未放宽地形。

固定P2 realm7一场同一正常规则房间检查点，原Heroic/h5gear-n5talents-v2/cheat0/20前置/480秒，失败保留不替换，等自然终态并停服/helper；永久排除整本分母。P2通过后固定N2 realm1–5每realm一场原入口整本，原4500秒/路线/装备不变，五场全闭合后再结算；不混算N1/P1/P2。临时pmon同口径启停，原配置不改，不人工走位/策略。新评分准入和tank-hold须由实际日志/位置/伤害验收，单测不当作实际到达。

## P2闭合与N2固定版本

P2 realm7/run2482/attempt1788429705于20:35:23自然kill、175.450秒、0死，已停服/helper并复核八库未闭合0。评分/角色修正最终提交f5822ae5，源码逐blob映射见p2-source-mapping.json；N2使用P2完全相同binary副本。

**N2启动前冻结**：realm1–5各一场原heroic-hos-run-h5g入口整本，原Heroic/h5gear-n5talents-v2/cheat0/4500秒/路线/配置，失败不替换，五场全部自然终态后清服务/helper、核对指纹和快照。N1为eec60cb6独立2/5，N2单独结算，不混算；P1/P2始终排除整本分母。

## N2环境中断与N3新完整批次（启动前固定）

最终f5822ae5的N2五场全部于20:59:15 aborted/0死，停在入口64–112码，尚无Krystallus覆盖。电源日志证实20:39:40 Clamshell Sleep、20:41:16 Maintenance Sleep持续1079秒，20:59:15 DarkWake后所有world记录约1077128ms更新间隔并同秒中止；当时caffeinate PID67258的防睡断言存在。后续再次睡眠拖延控制器清理，22:06:31已确认八库未闭合0、端口及本轮helper停、输入指纹不变。全5条原始失败保留于N2，整批环境失效、有效验收样本0，不算最终版本的五场有效结果，也不将其当作新的入口AI退化。

用户22点后明确确认现在可保持开盖/唤醒约45分钟，授权继续完整五场。**N3是新独立整批**：realm1–5各一场原heroic-hos-run-h5g，源码仍f5822ae5，复制P2/N2完全相同binary；原Heroic/heroic5gear-n5talents-v2/cheat0、4500秒/路线/配置不变。全部自然终态、失败不替换，不与N1/N2或P1/P2混算；N2不删除、不偷换其run。临时pmon/caffeinate同口径启停，不改系统长期电源设置；收尾核对所有端口/八库/进程/指纹/快照。仍以实际碎裂伤害/死亡、角色保持和评分准入为验收证据，不以请求移动或单场击杀声明安全。
