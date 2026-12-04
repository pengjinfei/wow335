# Boss 验证台账（当前索引）

## 2026-11-13 留存A4对照：原始4/5，电源窗口未通过严格验收

realm1/3/4/5通关，realm2前段151.110秒wipe，五槽均自然闭合，无编译/源码回退/补跑/提交。四个到达Tribunal的槽全部通过，132护卫，第7/8/10批12个完整窗口无玩家死亡；realm5最后一批后仍有Custodian致死及后段/最终减员。前段spawn126700坦克首死与历史A4同型，早于电源转换，说明旧版也有风险。

**23:16:06合盖DarkWake、23:16:11恢复FullWake，四个成功槽当时在飞；原始4/5保留，严格干净对照未接受。** 最大原生事件间隔1024ms，不能写成已证实5秒world停顿，也不能宣称环境等价或已恢复稳定。当前C1最后无电源污染整本仍1/5，各版本/本批分母独立。下一步保持开盖/接电、按新授权做独立A4五槽，不补本批，不先叠加交怪/治疗/权重。[完整结果、分类及下一步](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/FINDINGS.md)

23:35:14独立核对八库/端口/本轮进程收尾，35配置/五个pmon恢复，74输入、产品差异和四库HEAD保留；私有凭据/备份/FIFO已删，25阵容匹配cheat0。本轮五场授权已用完，无在飞场次。下方为各轮当时记录，当前以本节及START-HERE为准。


## 2026-11-13 版本回归审计：暂停叠加，先对照留存4/5版

用户指出4/5→3/5→1/5下降后，已完成[三版源码/配置/阵容审计与下一轮计划](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-version-regression-audit-2026-11-13/README.md)。15/24/24份显式源码指纹全部还原匹配，共有34份基础配置及三批75份同槽阵容一致。A4→B3有20文件变化，包含交怪89/凝视、治疗、全局奉献等；B3→C1仅9文件新增78行（全局清算守卫7行+局部54的71行）。回归信号成立，单项因果未定；交怪OK但无路径构成优先隔离的机制风险，不继续先加恢复分支。

下一步为留存A4完整二进制配旧路线、固定五槽原入口对照，无需先编译或回退工作树；计划已准备，运行待新授权，未启动。当前最新仍1/5，历史4/5与B3的3/5分别保留。本轮仅离线产物/文档，产品源码、配置、四库HEAD和既有证据保留，无构建/数据库/开场/提交。下方各轮“下一步”是当时记录，以本节与START-HERE为准。


## 2026-11-13 第7/8/10护卫批次离线复盘完成

九窗27护卫对照把两类空档分开：realm3第7批生成后1.005秒法师死亡，首击前尚无已观测合法候选；realm5第8批法师至少14条交怪OK，先no_safe_path，死亡前441ms才启动交怪路径；realm1第10批萨满至少13条OK，与坦克约40.48码且无交怪路径启动。交怪源码无坦克LOS/距离>30码等门禁及无安全候选均可返回true，Engine记录OK后结束该轮，不能当作移动成功。对照也有no_safe_path而不减员，不能直接删安全检查。[完整复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-first-contact-review-2026-11-13/README.md)

下一项先评审[交怪受阻后的局部安全恢复](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-first-contact-review-2026-11-13/RECOMMENDATION.md)，保留54/89、RD/治疗权重及凝视/地板/护卫正面安全约束；第7批首次爆发独立验收。第8批死前最后采样RD尚差363ms、HoR6089ms，不误写为技能全空闲。纯离线，无产品修改、数据库/服务器、构建、新场次或提交，原五场198份证据及73冻结输入保持原值，原入口仍独立1/5。

## 2026-11-13 局部清算54同版原入口：1/5，五场已闭合

**最新批次1/5，尚未稳定，无在飞场次。** realm3/run2503击杀2470.676秒、3名角色4次死亡；realm2/run2489前段怪群wipe399.722秒，realm4/run2505 Krystallus wipe829.329秒，realm1/run2511与realm5/run2467 Tribunal wipe2013.636/1922.287秒。与旧版3/5、历史4/5和检查点分母独立，不把五场差异当单项改动回退证明。[结果、逐场证据与下一步](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/FINDINGS.md)

三个Tribunal槽99护卫，新动作14提案、12OK/2USELESS；12OK均有真实62124/67485及后续坦克受害者样本。当前近身目标的高优先级入口未消除首次发现、未入attackers、旧current或LOS空档；下一步先离线对齐第7/8/10波首次减员和阵型/目标选择，不继续盲加权重。前段pack200/202/204的混群与Krystallus碎裂/侧边杂兵独立保留。realm3正常Brann离场，前段同spawn在Tribunal之后无新增正伤害；其余四场返程未覆盖。

本轮复用既有b6df…二进制，无编译、新策略、补跑或提交。八库未闭合0，自启进程/端口退出，35配置/五个pmon恢复，73输入及四库分支/HEAD/产品差异不变，私有凭据/备份/FIFO已删；25阵容匹配、cheat0，无真实睡眠、最大原生间隔819ms。[独立收尾](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/final-verification.json)。五场授权已完成用完，下一项仅离线排查。

## 以下为逐轮历史

下面的“当前”“待授权”“下一步”为各轮当时状态；最新状态以本页上节和docs/START-HERE.md为准。

## 2026-11-13 后段世界状态离线对照完成

run2510后段首死来源精确归入前段pack200/202/204；Brann从1451码加入，跳过前段拉怪节点但世界NPC仍存在。旧原入口三成功场均在前段接战同spawn、正常离场后无新增正伤害。两组施法怪本场仅10.464秒相隔，旧成功场56–79秒；59152为前向锥形Forked Lightning，不能全归嘲讽漏接。先保留策略，建议复用同版做原入口5场，暂不叠加共享治疗修复或改检查点清怪。新批次待授权/未启动，本轮纯离线，产品/73输入不变，旧原入口仍3/5。[完整复盘与下一范围](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-post-exit-review-2026-11-13/README.md)

## 2026-11-13 局部清算54实测：Tribunal通过，后段wipe

38项真实方法边界通过、负对照预期失败，MTHREADS=4构建并冻结ws-hos-pickup-1113。realm1/run2510在804.190秒后段静态怪群自然wipe；Tribunal零死亡且正常离场。新动作2次OK均有真实清算/1312伤害/后续转坦克，但奉献当时仍冷却，严格优先级净收益有限。牧师首死为1.258秒内顺劈及两笔59152共20993；下一步先离线对齐后段拉怪/站位/治疗链。八库/35配置/pmon/73输入已独立收尾，私有运行文件已删，授权用完无补跑/提交，旧原入口3/5不变。[实测与边界](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-pickup-action-2026-11-13/brann-checkpoint/FINDINGS.md)

## 2026-11-13 局部清算54实施，尚未编译

用户同意后已实施局部清算54：仅七份HoS源码新增71行，独立动作名和取目标/执行前重查，正常施法继承原清算；RD55、全局27、奉献52及避险不变。1446份其他源码保持原值，静态范围/规范/独立审查通过，38项真实方法边界夹具与负对照仅准备未编译执行。未构建服务器、未开新场/改配置/提交，旧原入口3/5不变。下一步待明确边界编译、四线程构建与唯一原Brann单场授权。[实施与验证边界](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-pickup-action-2026-11-13/README.md)

## 2026-11-13 清算调度空档离线确认

离线确认run2509首死前清算已由lose aggro以27入队，但该轮先成功奉献52；RD55因chosen=0缺席，接手仍有调度空档。7归档222护卫对照显示RD门槛排除及清算让位也见于成功场，不全算故障。保留RD近战/随机3目标约束；下一变量建议仅HoS当前近身护卫清算54提案，低于RD55/避险。候选待评审、未实施，本轮纯离线，无产品修改/编译/新场次/提交，原入口旧版3/5不变。[完整复盘与候选](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-rd-gap-review-2026-11-13/README.md)

## 2026-11-13 同版重置窗口外单场：Tribunal自然团灭

2026-11-13 重置窗口外复用清算版：realm1/run2509于462.255秒Tribunal自然wipe，5人5死亡；法师409.938秒被三只新护卫1ms内普攻14740击杀。死前嘲讽冷却为0，RD候选outside_melee/current_target、chosen=0、effect_pool=5，首次接手仍有空档；不把本次归因于冷却未好。3次护卫清算均对非坦克，6条USELESS有附近持有样本但缺直接reason时钟。未覆盖Brann离场/后续怪群，旧原入口3/5不变。仅复用同版未编译，八库/35配置/pmon/72输入独立收尾，私有凭据/FIFO已删，单场授权用完无补跑。下一步先离线对照第8波RD门槛/三目标效果池与清算调度，再出单变量候选。[完整证据与边界](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-hor-useful-2026-11-13/brann-after-reset/FINDINGS.md)

当前HoS接手见[11-13交接](../HANDOVER-2026-11-13-HOS.md)：当前冻结版原入口3/5，五场已闭合，尚未稳定；历史4/5另列。

**2026-11-13 HoS清算候选实测收尾：整场重置中断**。四线程构建通过；realm1/run2508原Brann单场Tribunal零死亡并正常离场，后段萨满一次死亡后21169恢复。900.413–900.414秒五人存活同步传出，随后DB记wipe；时刻/次日重置表/源码高度支持本机12:00英雄本全局重置，保留DB原值、整场不计策略胜负。3次护卫清算均对非坦克并有伤害/后续转坦克；5条USELESS中2段与已持有/零冷却吻合，严格reason时钟仍缺。八库/35配置/pmon/72输入已收尾，唯一授权用完无补跑。下一场复用二进制、先只读核对重置余量，再遵循新授权；旧原入口3/5不变。[结果、终态审计与边界](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-hor-useful-2026-11-13/brann-checkpoint/FINDINGS.md)。

**2026-11-13 HoS清算实时守卫实施完成**。用户同意单项候选，PaladinActions.h/cpp新增7行isUseful实时拒绝自身已持有目标，其余走父级；原isPossible/Execute和别名不变。14项实际方法边界测试通过，旧类负对照首项预期失败；1451其他模块源码不变，CPP规范/新增行格式通过。正常pull同样走该动作，无受害者边界放行；实战pull/pmon未测。只编译独立测试，未构建worldserver/开新场次，当前3/5不变；下一项需明确授权四线程构建和一场原Brann定向验证。[实施、独立差异和证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-hor-useful-2026-11-13/README.md)。

**2026-11-13 HoS护卫接手离线对照完成**。159只护卫、44次清算中9次在判定同帧已攻击坦克、无67485仍消耗冷却，五场均有覆盖；嘲讽或交怪确认后再转向也出现在通关场。realm2/314处于此窗口，建议先评审清算动作实时isUseful守卫，拒绝时USELESS而非触发RD替代链；未实施。realm4首次接触过晚独立保留。死亡前坦克伤害由误含死后318的2905更正为2587，原始列表保留。纯离线、无新产品源码/构建/场次，当前3/5不变。[复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-handoff-review-2026-11-13/README.md) · [候选范围与风险](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-handoff-review-2026-11-13/RECOMMENDATION.md)。

**2026-11-13 HoS同版原入口五场3/5**。realm1/3/5通关、realm2/4在Tribunal自然wipe，无补跑。两场wipe先失法师，优先离线对齐护卫首次发现、候选/嘲讽与持续接手，再出单变量方案；不把后置重复目的地当首修。局部治疗22启动/18有到点样本/16后续主坦实际治疗；Krystallus首轮法师4/5死亡及263秒无伤害战斗标志区间另列。八库/配置/pmon/72输入均收尾，无新源码、编译或提交，授权用完。[结果与边界](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-original-full-2026-11-13/FINDINGS.md)。

**2026-11-12 HoS稳定性设计重评**。当前候选尚无同版整本批次；Brann检查点未模拟前段清怪，后段pack96/146接战与原入口状态不等价。下一项先明确代表性验证计划，再按首死选择接手风险排序或治疗补位/输出仲裁；重复目的地是后置问题，不再当主线。主坦子类已去掉LOS过滤，已纠正上一复盘的基类误读。无产品修改、编译或新场次。[评估与优化顺序](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-stability-design-review-2026-11-12/README.md)。

**2026-11-12 HoS run2506后续怪群离线复盘**。pack146/96两组三只相隔7.477秒进入连续战斗，萨满群疗后约1.23秒承伤6,413死亡；后来巨人加入，坦克实际牧师治疗间隔8.106秒，LOS只获单帧直接证据。另确认坦克/法师倒下后，已停步/等待归零的治疗靠近三次被重复目的地拒绝；不能当首死根因。下一项先评审治疗靠近恢复的最小方案，并列明接手/治疗目标LOS必要观测。纯离线、72输入匹配，无源码修改、编译或新场次，固定整本仍4/5。[事实与边界](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-healer-smash-2026-11-12/brann-checkpoint/late-pack-review/README.md)。

**2026-11-12 HoS 治疗落点候选实测run2506**。两份C++测试/四线程构建通过；普通flee3次、治疗靠近3次均到点，后续取得对主坦实际治疗；5次有砸击源的末点最近14.270码，牧师59865命中0。正常离场链获覆盖，后续2137码静态怪群901.354秒wipe，5人6死亡事件。检查点单列，固定整本仍4/5；八库/配置/pmon已收尾，无追加场次。下一项离线复盘后续怪群接战及治疗链，保留候选、苦修/权重/锁。[方案](../specs/2026-11-12-hos-healer-smash-design.md) · [实测与限制](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-healer-smash-2026-11-12/brann-checkpoint/FINDINGS.md)。

**2026-11-12 HoS Tribunal 牧师移动离线复盘**。run2505六次凝视移动阻挡全部吻合Ground Smash基础2秒眩晕窗；四次no_safe_path缺早退细分。48次flee恢复失败前碰撞均false，10次被接受的5码请求被裁为0.025–0.871码，仍距233仅2.7–4.6码、未离基础10码砸击范围。两段凝视启动均到点，不支持苦修阻挡或flee抢占未完成逃离的归因；aura/UnitState仍缺直接实采。下一项HoS局部治疗避砸击落点方案/必要观测，保持奉献、苦修和移动优先级。本轮未改源码、编译或开场，固定整本仍4/5。[复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/brann-checkpoint/priest-movement-review/README.md)。

**2026-11-12 HoS Tribunal 奉献局部修复实测已收尾**。21项真实方法C++边界测试及四线程构建通过，run2505原布莱恩单场31次自身目标奉献实际施放，6次覆盖旧近战拒绝窗口；护卫227受伤后转坦克但同期有嘲讽，独立接手收益待验。无睡眠中断；牧师552.744秒先倒，本场887.783秒原路线看门狗aborted于1861码，3人4死亡事件。八库/32配置/68输入已收尾，固定整本仍4/5；下一项复盘牧师凝视/通用flee拒绝，保留苦修和移动优先级。[实测](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/brann-checkpoint/FINDINGS.md)。

**2026-11-12 HoS Tribunal 奉献局部修复候选**。仅圣骑士奉献动作改为自身目标和自身实际半径内合法敌人判断，保留父级检查、接战守卫/合法起手及近战类型，继承原施法/执行路径。静态范围、CPP规范及新增行格式通过；21项真实方法C++边界测试已准备但未执行，未编译或新增实战。保留苦修和移动优先级；下一项待明确授权四线程构建和一场开盖原布莱恩检查点，固定整本仍4/5。[候选](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/README.md)。

**2026-11-11 HoS Tribunal 奉献/站位实测收尾，终态环境失效**。run2504四线程构建和单场完成；睡眠前3次冷却/GCD均0但因当前目标超近战拒绝奉献，8码内已有护卫打队友。另实测坦克不动时法师背侧点645ms后转为追击护卫正面。20:25:26合盖睡眠、事件断档32.289秒，唤醒后532.102秒wipe不计策略胜负；固定整本仍4/5。八库/32配置/67输入已收尾，下一项局部修奉献门槛，保留苦修及移动优先级，未补跑。[完整边界](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-position-2026-11-11/brann-checkpoint/FINDINGS.md)。

**2026-11-11 HoS Tribunal 奉献/站位观测候选**。run2503交怪选点265ms后坦克移位7.074码，致死时法师仍在两护卫正面；3.24码坦法间距不能替代接手确认。已补奉献实际拒绝/8码覆盖及交怪选点帧朝向/受害者/坦克终点TRACE，原决策体不变、静态检查通过。未编译或追加场次，待明确授权四线程构建和一场原布莱恩检查点；苦修/移动优先级保留，固定整本仍4/5。[候选](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-position-2026-11-11/README.md)。

**2026-11-11 HoS Tribunal 交怪接手复盘完成**。run2503致死时两嘲讽仍差486/1769ms；此前RD已命中两护卫，后续坦克正伤害直到法师死后才接上。奉献52入队却USELESS，源码当前目标近战门槛为首要嫌疑，实际拒绝分支尚未观测。下一步只补同帧判定/自身8码覆盖及父级拒绝，再决定局部修复；保留苦修和移动优先级。本轮未改游戏源码、未编译或追加场次，固定整本仍4/5。[复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-gaze-safe-path-2026-11-11/brann-checkpoint/handoff-review/README.md)。

**2026-11-11 HoS Tribunal 安全路径实测已收尾**。run2503通过C++测试/四线程构建，24次启动均实测到点，最小凝视中心间距11.933码，到点后同一凝视承伤0。牧师等待均在有效逃离中，暂不提高抢占。法师在交怪点被两次主目标顺劈15,229击杀，最终578.462秒Tribunal自然wipe，5人5死亡事件。八库/32配置已收尾，固定整本仍4/5；下一项先复盘法师接手窗口。[实测](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-gaze-safe-path-2026-11-11/brann-checkpoint/FINDINGS.md)。

**2026-11-11 HoS Tribunal 凝视安全路径候选**。仅HoS动作改为16方向正常路径搜索，按实际末点距凝视中心至少6码、逐段碰撞/同层检查派发原路径；不改引导中断和移动抢占。历史三危险短点边界复算拒绝，两有效点保留，静态规范/独立复核通过。未编译、未实测，固定整本仍4/5。[候选](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-gaze-safe-path-2026-11-11/README.md)。

**2026-11-11 HoS Tribunal 凝视移动实测已收尾**。realm1/run2502四线程观测版已覆盖牧师20动作/119候选：治疗靠近锁、苦修阻挡启动、碰撞短落点均获实测。3.4码末点持续承伤12,273，优先修实际落点和侧向出口。Tribunal通过并正常离场，最终后续怪包1,045.186秒自然wipe，5人7次死亡事件。八库/32配置已收尾，固定整本仍4/5。[实测](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-gaze-movement-2026-11-11/brann-checkpoint/FINDINGS.md)。

**2026-11-11 HoS Tribunal 凝视移动观测候选**。已补候选/拒绝原因/施法阻挡/移动锁/spline和实际命中帧TRACE，静态检查通过；未编译、未启动新场次。下一步待授权四线程构建及单场realm1原布莱恩检查点，固定整本仍4/5。[采样边界](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-gaze-movement-2026-11-11/README.md)。

**2026-11-11 HoS Tribunal 牧师凝视离线复核**。run2501牧师先躲至12码外，再因坦克视线不通靠近并返回凝视。苦修主动停止治疗靠近，引导中闪避OK仍承伤5,584；结束后短移1.521码仍未脱离。凝视MoveTo拒绝原因和实际末点尚未采到，下一步补齐观测后再改行为。本轮无新场次，固定整本仍为4/5。[复核](../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-facing-handoff-2026-11-11/brann-checkpoint/healer-gaze-review/README.md)。

**2026-11-11 HoS Tribunal 朝向候选检查点已收尾**。realm1/run2501 20只护卫产生24条实际接手确认，24次移动中20次实测存活到点。法师、萨满顺劈承伤均为0，法师末段有两次免疫判定。牧师先遭18,148凝视伤害再被冲锋击杀，513.058秒自然团灭。八库已收尾，固定五场仍为4/5。下一步核对牧师凝视闪避和治疗读条。[实测](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#朝向筛点候选实测-realm1run25012026-11-11)。

**2026-11-11 HoS Tribunal 朝向筛点候选**。已实现附近护卫正面筛点和跨 tick 的接手等待。四个 run2500 危险落点与九项确认边界的静态核对通过。后续构建及实测见上条。固定五场仍为 4/5。[候选](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#护卫朝向筛点与接手确认候选2026-11-11)。

**2026-11-11 HoS Tribunal 顺劈观测已收尾**。realm1/run2500 采到 35 次顺劈、58 个选中目标，含火元素主目标。法师到点后仍被直接顺劈，萨满距坦克 4 码的落点也受副目标顺劈。两次取消暴风雪及完成后正常离场已覆盖，后续巨人包自然团灭。八库已收尾，固定五场仍为 4/5。下一步改进交怪落点的朝向判据。[实测](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#顺劈观测实测-realm1run25002026-11-11)。

**2026-11-10 HoS Tribunal 远程 DPS 交怪实测**。realm1/run2499 七次派发、六次到点，采到护卫 191 在坦克命中后改打坦克。本场 520.133 秒自然团灭，八库已收尾。复盘确认护卫 178 直接顺劈法师，同场另有顺劈由坦克弹到萨满。致死护卫 177 的同帧朝向及主目标缺失，下一步只补观测。伤害引导取消和完成后离场仍待实测。固定五场仍为 4/5。[顺劈复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#护卫顺劈与法师落点复盘2026-11-10)。

**2026-11-10 HoS Tribunal 法师引导拒绝已确认**。run2498 法师仍在引导暴风雪时，冰箱已入队但因引导被拒。先在 Tribunal 验证非坦克被近战怪追时能及时停输出、往坦克侧面交怪。固定五场仍为 4/5。[复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#dps-与治疗向坦克交怪的边界2026-11-10)。**2026-11-10 HoS Tribunal 离场门禁检查点**。realm1/run2498 实测离场门禁 12 条受节流的暂停日志。原团灭对应波次五人存活，后续法师在距坦克 16.86 码时被护卫击杀，两项嘲讽仍冷却。539.623 秒自然团灭，完成后离场未覆盖，八库已收尾。固定五场仍为 4/5。[检查点证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#布莱恩检查点-realm1run24982026-11-10)。

**2026-11-10 HoS Tribunal 首次减员复盘**。realm1/run2497 坦克与牧师在路线推进、躲凝视期间分开。三只护卫转打牧师，正义防御在 41.73 码报超距。牧师满血进入受击窗口，首笔伤害后约 2.9 秒阵亡，坦克当时仍满血。下一项对照 realm4 在路线 2121 码的自然恢复，核对躲凝视和下一波刷怪时的坦克与治疗间距。[Tribunal 复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#realm1run2497-tribunal-首次减员复盘2026-11-10)。

**2026-11-10 HoS 首轮近距探针原入口实测**。realm1/run2497 五次近距 Boss 查找失败，距队友 1.93–3.98 码，散开均未入队。查找恢复后赶上首轮，权重 56 击退前六次入队、两次派发 5 码，1.25 码为零。牧师首轮有效碎裂伤害为 0。本场在 Tribunal 自然团灭，1,999.538 秒，八库已收尾，固定整本仍为 4/5。[原入口证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#同-tick-原入口实测-realm1run24972026-11-10)。

**2026-11-10 HoS 首轮散开已对齐**。run2495 萨满击退前空目标、距法师 5.02 码，散开以 11 入队。run2496 击退时仍为空目标，最近队友 30.51 码。选中 Boss 后自身威胁列表仍为空，首轮碎裂后才第一次入队。保留当前触发条件。[首轮对齐](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#realm1-两场首轮对齐2026-11-10)。

**2026-11-10 HoS 准备短步候选原入口诊断已收尾**。realm1/run2496 使用冻结候选版从原入口自然通关，2,321.757 秒，前置死亡 1 人。牧师首轮碎裂承伤 8,673 并存活。萨满权重 56 共入队 67 次，均在首轮碎裂后，9 次成功派发均为 5 码。1.25 码派发与到位均为 0。八库已收尾，固定五场仍为 4/5。[原入口证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#原入口诊断-realm1run24962026-11-10)。

**2026-11-10 HoS 准备短步候选检查点已收尾**。realm7/run2502 候选版 182.506 秒零死亡击杀。牧师首轮碎裂承伤 8,356 并存活。权重 56 与 1.25 码派发均为 0，准备短步仍待原入口实测。八库已收尾。[检查点记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#候选检查点-run25022026-11-10)。

**2026-11-10 HoS 召回修复版整本回归**。固定五场原入口 **4/5 通关**。唯一团灭在 Krystallus，四场到达 Tribunal 均通过。普通图腾实测 123 次施放并清空火槽。两次 E1 提前嘲讽实际命中，护卫首击在光环期间打坦克。八库已收尾。[逐场记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回修复后五场原入口回归2026-11-10)。

**2026-11-09 HoS 交接**。最新 H2 整本 **3/5**，瓶颈为 Krystallus。普通图腾召回自身目标及实际清槽已现场验证，活跃火元素保护在同版仍生效。测试已收尾，源码基点、工作树补丁、冻结版本及下一步见 [交接文档](../HANDOVER-2026-11-09-HOS.md)。

**2026-11-09 HoS 普通图腾召回自身目标已验证**。run2499 两次脱战召回均读取 `self target`（萨满 1155），实际施放 36936，随后火槽 GUID 均归零。同版 run2498 的三次活跃 2894 仍被触发器保护。两场检查点独立于整本统计。[实测记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回自身目标实测2026-11-09)。

**2026-11-09 HoS 普通图腾召回空目标已实测**。realm7/run2497 原检查点 159.291 秒零死亡击杀。恢复期 10 次天怒图腾召回均入队，实际 `current target` GUID 为 0，`isUseful()` 全部因 `no_target` 返回 false。36936 无施法事件。下一项验证自身目标与实际清槽。[实测记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#普通图腾脱战召回空目标实测2026-11-09)。

**2026-11-09 HoS 活跃火元素保护已实测**。realm7/run2496 189.665 秒零死亡击杀。恢复期活跃 2894 火图腾 15.41 码，两次明确因保护拒绝召回。召回动作零入队，空目标分支未直接采到。[实测记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回保护实测2026-11-09)。

**HoS 图腾召回动作目标已回放**。四次召回均在清除当前目标后报 `USELESS`，静态对应无目标分支。直接动作日志和活跃火元素保护待编译补采。[召回复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#图腾召回动作目标回放)。

**2026-11-09 HoS Krystallus 原检查点探针已收尾**。realm7/run2495 零死亡击杀，197.270 秒。前置有一例牧师首接战，四次召回触发通过但动作均 `USELESS`。Boss 阶段无同型小怪重叠，无火元素图腾保护样本。八库已收尾。[探针实测](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#krystallus-原检查点探针实测2026-11-09)。

**2026-11-09 HoS Krystallus 两场首轮复盘**。realm2 小怪先压 11,609，碎裂再打 4,008，控制者普攻致死。realm5 首轮前牧师满血，接战前召出的火元素参与正常碎裂，牧师同次承伤 16,658。下次检查点分采小怪接手与脱战召回门禁。[首轮复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#krystallus-两场团灭首轮复盘2026-11-09)。

**2026-11-09 HoS H2 五场整本已收尾**。原入口 3/5，两场 Krystallus 团灭，Tribunal 3/3。E1 九条提前入选全在技能冷却中，实际提前命中未复现。接战前已有火元素单次对萨满打出 12,660，对治疗额外打出 6,286。八库已收尾。[五场回归](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h2-五场入口整本回归2026-11-09)。

**2026-11-09 HoS Tribunal H2 检查点与 E1 首击**。realm7/run2494 在 485.353 秒零死亡通关。H1 同类移动重试七次均因目的地重复被拒，原路径继续。E1 提前嘲讽实际命中护卫 253，目标改为坦克，首次普攻在光环结束后命中坦克。八库已收尾，整本仍为 3/5。[实测记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h2-移动拒绝与提前嘲讽实测2026-11-09)。

**2026-11-09 HoS Tribunal H1 重试与 E1 施法复盘**。两次 H1 重试返回失败后位置继续靠近，实际拒绝分支待采。E1 五次提前选中未施法均已归因，三次冷却、两次昏迷。只读移动诊断已准备，待编译，整本仍为 3/5。[复盘](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h1-重试与-e1-施法门禁复盘2026-11-09)。

**2026-11-09 HoS Tribunal 治疗断档 H1 检查点已验证**。四线程构建通过。realm7/run2493 零死亡通关，462.154 秒。非战斗策略新增触发三次，一次靠近成功，牧师随后对坦克有效治疗 2,671。八库已收尾，整本仍为 3/5。[检查点结果](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h1-检查点结果2026-11-09)。

**2026-11-09 HoS Tribunal 提前接手 E1 检查点未覆盖**。四线程增量构建通过。realm7/run2492 检查点 435.107 秒团灭，511 条护卫候选中提前入选 0。新分支的 31790 和首击转向待验。八库收尾，整本仍为 3/5。[检查点结果](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#e1-检查点结果2026-11-09)。

**2026-11-09 HoS Tribunal 首击漏接 D4**。run2491 检查点 472.541 秒通关，1 人死亡。两只护卫距萨满 6.408 码时严格通过，效果池仅两只，当前目标已接住，备选未入队。198/199ms 后首击萨满共 5,975。唯一死亡另归因顺劈。下一项定向试验近战前接手。八库已收尾，整本仍为 3/5。[实战记录](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d4-备选未触发时的首击漏接2026-11-09)。

**2026-11-09 HoS Tribunal 首击前探针 D3**。run2490 检查点 472.415 秒零死亡。护卫距法师 17.771 码时 31789 严格通过，现有备选同 tick 接住三只，首次普攻都打坦克。另一次 219 在四候选中未被已施放的正义防御覆盖。下一项寻找没有备选覆盖的可施法首击窗口。八库已收尾，整本仍为 3/5。[实战结果](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d3-实战结果2026-11-09)。

**2026-11-09 HoS Tribunal 可施法漏接窗口 D2**。run2489 检查点零死亡通关，473.636 秒。17 次非坦克普攻中 16 次匹配受击者，9 次采样时尚未贴身，7 次嘲讽仍冷却。未验证到可施法漏接。两次清算之手预判通过但实际超距，备选正义防御同 tick 接手。下一项补首击前近战距离和严格施法判定。八库已收尾，整本仍为 3/5。[证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d2-可施法漏接窗口复核2026-11-09)。

**2026-11-09 HoS Tribunal 正义防御零冷却复核**。D1 三次失控门禁在 `Spell::CheckCast` 前返回，时序吻合 Ground Smash 的 2 秒昏迷。恢复后一次正义防御同时命中 226 和 227。更早的 47 是独立视线失败。保留可行动时的漏接窗口待验。[复核](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#正义防御零冷却拒绝复核2026-11-09)。

**2026-11-06 HoS Tribunal 候选诊断 D1**。run2488 原检查点自然通关零死，502.056 秒，诊断样本单列。三次可对齐的非坦克普攻前，护卫已进候选且为当前目标，清算之手均冷却。30 条未进候选的采样未与这三次重合。下一步取正义防御实际失败返回码。原配置与八库收尾已核验。[诊断数据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#逐次候选诊断-d1)。

**2026-11-06 HoS Tribunal 护卫 242 漏接复核**。首击两嘲讽按基础计时均冷却，改打法师时距 34.90 码且静态视线断。最终坦克已选中 242，清算之手仍冷却，29ms 后阵亡。451.944 秒打萨满时静态几何和基础冷却均满足，仍缺逐次候选和实时施法判定。17:10:40 静态探针收尾，下一项补候选、距离/LOS 与冷却观测。[证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#242-的候选冷却距离和视线复核)。

**2026-11-06 HoS Tribunal 护卫嘲讽目标核对**。同冻结版 realm7/run2487 自然团灭，473.880 秒，未计整本。32 次嘲讽命中，首个可见普攻 21 次坦克、4 次非坦克、7 次无采样。两只护卫先打坦克，4.265/5.641 秒后转打盗贼。四次护卫击杀三次发生在对应护卫首次嘲讽前。还有一次嘲讽命中记录后 235ms 击杀萨满，光环和目标切换未证实。16:09:19 收尾，下一项排查漏接候选及嘲讽门禁。[证据](../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md)。

**2026-11-06 HoS 石化前可达点评分**。playerbots 1051c16d 按减速与剩余窗口评分，保留有效的部分路径。P1 自然击杀零死亡，固定整本 **3/5 通关**，前置和 Krystallus 各团灭一次，三场 Tribunal 均通过。38 次按途中可达点评分，13 次可比采样均在预测 1 码内。唯一直接碎裂死亡为治疗，同次 9,806，末步预测与实测相差约 0.01 码。安全散开未验收。15:38:21 自然闭合，下一轮 Tribunal 检查点核对护卫接手后目标。[证据与边界](../../investigations/hos-shatter-reachable-2026-11-06/README.md)。

**2026-11-06 HoS 法师石化窗口回放**。realm1/run2492 法师最后一步距石化仅 1.107 秒，末点至少 5.23 码，减速后预计只能走 1.83 码，与采样一致。死亡时距萨满 23.35 码，碎裂前最后采样 788 血，最终被 7,563 碎裂击杀。安全散开仍未验收，下一项按石化前可达位置比较候选。[时序和复算](../../investigations/hos-shatter-short-step-2026-11-06/README.md#run2492-首轮法师死亡回放)。

**2026-11-06 HoS 首轮碎裂短步**。playerbots a5dd4a4c 在原 5 码候选无改善时尝试 2.5 码，P1 自然击杀零死亡。固定入口整本 **2/5 通关**，另三场在 Tribunal 和 Krystallus 前团灭。三场 Krystallus 均击杀，治疗直接碎裂死亡 0/3，最高同次 13,054，法师一次直接碎裂死亡。短步准备 11 次、击退后 38 次，41/49 在两秒内观测到终点 1 码内。11:52:56 自然全闭合，八库未闭合 0。安全散开未验收，下一项核对实际路径长度和石化前可用时间。[完整证据](../../investigations/hos-shatter-short-step-2026-11-06/README.md)。

**2026-11-06 HoS 实际寻路终点评分**。playerbots 5b2d05e 评分 NORMAL 路径末点并派发所选路径。14 项检查、四线程构建和规范检查通过。P1 自然击杀，法师碎裂死亡一次。固定入口整本 **3 通关、2 次 Tribunal 团灭**，五场 Krystallus 击杀。478 次派发初始终点一致，379 次两秒内观测到终点 1 码内。治疗、法师和萨满各一次直接碎裂死亡，治疗最高同次 20,380。10:30:57 自然闭合，八库未闭合 0，测试服务与 helper 停止。下一项核对 realm1 首轮准备、击退和石化间的实际距离。[完整证据](../../investigations/hos-shatter-endpoint-2026-11-06/README.md)。

**2026-11-06 HoS边界侧移候选已修、整本未验收**：playerbots bba8a50f，仅在原直线候选全无改善时尝试同范围内侧弧向候选，580函数体检查/-j4/规范通过。P1正常规则单boss0死；最终N1固定入口整本 **1/5（前置1、Krystallus1、Tribunal2 wipe）**，唯一通关零死亡，不替换失败、不混算。四场Krystallus暴露、三场完成，法师直接碎裂死亡0/4，治疗仍1/4、最大同次14,105，安全散开未验收。110条arc接受、85条后续2秒执行观测距请求≤1码，坦克散开接受0。下一项导航实际终点参与间距评分：现场及NORMAL路径探针仍偏离请求约3.4码；首轮准备不足与冰箱边界另列。00:14:59自然全闭合，八库未闭合0、测试服务/helper停、30份快照匹配基线、冻结输入不变，无睡眠中断，未推送。[逐场结果与剩余证据](../../investigations/hos-shatter-arc-2026-11-05/README.md)。

**2026-11-05 HoS实际散开最终五场已闭合**：playerbots f5822ae5，提前11/65+角色坦克保持+一致评分，469检查/-j4/规范通过。最终N3入口整本 **3/5（前置/Tribunal各1wipe）**，四场完成Krystallus、治疗碎裂死亡0/4，但最高同次14,809，两场法师仍死于坦克碎裂；安全散开未全面验收，下一项法师实际移动/石化窗口。117条准备移动接受、306条victim为空的坦克保持、坦克散开接受0、新评分准入9。N1为旧阶段独立2/5；N2睡眠整批失效、5条原记录全留且有效验收0；P1/P2检查点不入整本，不混算、不替换失败。23:04:44自然全收尾，八库未闭合0、测试服务/helper停、85份快照匹配基线、冻结输入不变，未推送。[逐场结果、失败与证据](../../investigations/hos-spread-window-2026-11-05/README.md)。

**2026-11-05 HoS火元素召唤门禁已修**：playerbots 8c8d5e27，D0证实本人无威胁/combat=false但选中boss时旧门禁放行；新分支识别当前活Krystallus。39个函数体断言/-j4/CPP linter/改动行格式通过。固定F1正常规则单boss **5/5 kill**，26次旧缺口全部阻断、交战后2894与火元素碎裂均0，前置正常召唤3次保留；不与D0/旧S1/整本混算、不推断胜率改善。治疗仍三场死于队友叠加碎裂，安全间距未验收；下一项实际散开/运动窗口。30份快照有效匹配基线，18:51:15自然全闭合、八库未闭合0、服务/helper停，指纹不变，未推送。[逐场证据与覆盖边界](../../investigations/hos-summon-gate-2026-11-05/README.md)。

**2026-11-05 HoS碎裂散开两处阻塞已修、安全间距未验收**：playerbots e72ee064，18个函数体断言/-j4/linter/改动行格式通过。S0执行观测独立排除效果分母，固定S1正常规则单boss **4/5（1wipe）**，不与整本混算；圈外全候选范围拒绝与同时同终点未再记录，但五场均碎裂减员、治疗两场死亡。实际13–18码仍可叠加致死，唯一wipe治疗还被火元素额外15,400击中，同次28,567；下一步先处理召唤门禁漏过，再验证安全间距/整本。30份快照有效匹配基线，18:19:42自然全闭合，八库未闭合0、服务/helper停，指纹不变，未推送。[逐场结果与边界](../../investigations/hos-shatter-spread-2026-11-05/README.md)。

**2026-11-05 HoS地板外快捷路径判据已修**：playerbots ddca2ff6排除深层地板fallback中误认完整导航的0x11快捷路；raidtest cfc87ac仅只读probe，core未改。13个实际函数体断言、-j4构建/改动行检查通过。固定完整N1 **3/5（2wipe均为Krystallus碎裂起始，含一次恢复冻结）**，C2旧e7f8a2c0独立 **0/1**，自然闭合、不混算、不量化收益；六场map599未记录旧z≈0形态，原整条击退链未现场重演。17:49:17八库未闭合0、全部测试服务/helper停；下一项Shatter实际散开与既有召唤物额外碎裂，#29保留历史场景边界。[结果与证据](../../investigations/hos-knockback-floor-2026-11-05/README.md)。

**2026-11-05 HoS持有者准入修复已收尾**：两处门禁/缓存等价检查及-j4构建通过，最终playerbots e7f8a2c0（本地两提交）。H1固定c1be01d8完整五场 **2/5（3wipe）**，旧46c6c853独立C1一场 **0/1**，自然闭合、不混算、不推断胜率收益。原Shaper异常几何未验收；最终版D1设置失败已精确恢复，D2十二分钟未获合格快照、未改策略或移动、15:43:02软停止，均永久排除完整分母。15:45:09八库未闭合0、全部测试服务/helper已停；#28留异常形成/合法视线恢复覆盖，Krystallus/Tribunal另行处理。[固定版本、结果与恢复证据](../../investigations/hos-combat-holder-2026-11-05/README.md)。

**H1三场死因补查**：realm1/run2483治疗被同次Shatter18,626瞬杀；realm3/run2489治疗落到z≈0、四名成员死亡后恢复冻结（非五人全死）；realm2/run2475护卫持续压非坦克、末120秒占NPC伤害58.1%。后续优先查技能效果落点、散开实际间距与护卫接手后转目标；直接死因已确认，内部取点/威胁决策根因仍有缺口。[逐场证据与限制](../../investigations/hos-combat-holder-2026-11-05/WIPE-ANALYSIS.md)。

**2026-11-05 共享停滞修复已收尾**：playerbots新分支 `codex/post-merge-stalls-1105` / `46c6c853`，五项修复分开本地提交，未推送。聊天工作量、饮食判据和UP近邻步行恢复机制检查通过；原175.6秒未直接复现。独立完整批次：HoS B1控制、B2饮食修正版均 **1/5（各3wipe/1aborted）**；最终UP U1 **2/5（3wipe，无入口卡死中止）**。全部自然终态、不补胜率，未验收稳定；八库未闭合0、测试服务/helper已停。[固定版本、逐场失败与下一步](../../investigations/post-merge-stalls-2026-11-05/README.md)。

> **2026-11-05 当前：已实施两处修复，稳定性验收未通过。** core main=162f697b6、playerbots main=e0f7c0e0、raidtest dev=ab1ce4e；另有未提交的自身装备附魔 owner guard 与 AK 11 个坡道到达点。机制 smoke 前后通过，3 次坡道检查点和 5 次入口整本均通过目标段；最终 binary ak-stability-1105 的 AK **3/5（1 wipe、1 aborted）**。旧 sync1104b 的 UP/HoS 新四场分别 **2/4（1 wipe、1 aborted）/ 0/4（3 wipe、1 aborted）**，不与 sync1104 的各 0/1 混算。AK 暮光团灭仍在，新增聊天回复长耗时 #27、HoS 假吃喝 #26、UP 导航 #25 待闭合。八库 finished_at 均已闭合，本轮服务/helper 已停；[实施记录与逐场证据](../../investigations/upstream-sync-2026-11/IMPLEMENTATION-2026-11-05.md)。11-04 其他副本初测见 [同步调查](../../investigations/upstream-sync-2026-11/README.md)，下方快照为历史。

> **2026-11-04 接手核对：当前工作面是安卡赫特整本稳定性，已暂停。** 最新源码为 playerbots `exp/ak-route-stall` / `2f8bd434`（干净，较本地 main 多 14 提交）；`ws-head2f8b` 与已测 `ws-fix7` 字节一致，交接记载 fix7 为 4/8 通关。当前无游戏服务/批跑，8 库均无未闭合 run。数据库最后一批为已撤回 fix10 的 1 kill / 1 wipe / 6 aborted，不能归因到当前版本。下一步候选为沿坡道节点避开 along 963 平台边缘掉落；完整核对见 [AK 交接顶部](../bosses/heroic-ak-run/HANDOVER-2026-10-13.md)。下方 AK 历史数字及最初的技能归因有后续更正，不作当前结论。

> ## ⚠️ 2026-10-13：本表「英雄安卡赫特」行里的多个数字已被证伪 —— 先读
> [bosses/heroic-ak-run/HANDOVER-2026-10-13.md](../bosses/heroic-ak-run/HANDOVER-2026-10-13.md)
>
> **以交接文档为准。** 被撤回的主要有：
> - 「治疗站在怪堆里被秒 / 88% 更贴近怪堆」→ **采样时刻用错**（用了"治疗首次死亡"，它不是团灭时刻：
>   首次死亡 ÷ 时长 = 0.50，61% 的场次 < 0.5）。按崩盘点量，治疗距怪堆 22.2 码、**比坦克还远**。
> - 「一次拉怪中位 4 只 / 1 个包」→ 测的是任意 20 秒切片，不是开怪。
> - 「跨层回撤振荡是主因」→ 现象真实，但跨层条目上 **0/58 场团灭**。
> - 「输出太低」→ 口径混了死人的秒与跑路；真实战斗输出 ~6000 DPS，正常。
> - 「Deep Crawler 峰值 kill 场从不超过 3 / 基线 55%」→ 来自 run id 未带 realm 的脚本，真实基线 **22%**；
>   且 22% → 19% 说明那次修复**没有测出效果**（不是"改善"）。
> - A/B 与通关率口径：8% → 16% 需 **255 场/臂（48 小时）**，这个规模下通关率判不出效应（见交接文档 §8）。
>
> **今天新的、站得住的结论**：战斗中队伍输出正常（~6000 DPS，输出/承受 3.8:1）；同时 6–8 只怪是**全程常态、不升级**；
> 团灭集中在**暮光厅 along 1180（17/58）与第一大厅 along 245（15/58）**；两处热点的怪有写明的致命技能
> （Twilight Apostle **给自己人加血**、Worshipper **Flamestrike**、Darkcaster **Curse of Tongues**、
> Web Winder **Web Grab 缠绕**、Deep Crawler **Fatal Sting 处决 <20% 血**）。

更新：2026-09-21。这里是跨副本的**当前结果索引**，不是 run 日志。证据、失败时间线和假说只写在链接的 campaign/encounter README；冻结的旧逐 run 台账见 [`archive/BOSS-LEDGER-2026-09-21.md`](BOSS-LEDGER-2026-09-21.md)。状态定义见 [`README.md`](../README.md)。

默认基线为 Heroic / normal5-v1 / 5 人 / `BotCheats=""` / `GearProfile=none`；凡范围、fixture、预算或二进制不同，均在行内注明，不能混算。

## 当前工作面

| campaign | encounter | 当前证据 | 状态 | 下一步 |
|---|---|---|---|---|
| [英雄岩石大厅](../bosses/heroic-hos/README.md) | [Tribunal of Ages](../bosses/heroic-hos-tribunal/README.md) | r32 lifecycle **1/5 DONE**（run745）；run746/748/750/751 为有效动态 wipe。Dark Matter fixed cohort **0/4**、retry R1 **0/5**均已关闭；Gaze smoke只闭合执行/时序观测，未验收效果。Holy Shield uptime（2026-09-23）执行门槛通过但效果 cohort **0/5**，已关闭。r35 远程补视线（含 survivor-retry）中间量达标但 cohort **0/5**，已关闭。**装备档 heroic5gear-n5talents-v1（ilvl 200，天赋/雕纹同 normal5）+ r35 + 框架跟随修正：5/10 DONE**（cohort1 2/5 含框架回归 run802；cohort2 3/5），独立记账。上游同步后 cohort3 0/5、cohort4 5/7，**四 cohort 合计 10/22（45%）**；承伤 52% 来自 Protector，其中过半打非坦克（单坦克拿不住多精英仇恨）。Sjonnir 隔离 boss 战 5/5（正常规则续链仍框架阻断）。 | **ilvl 200 档 5/10；normal5 不稳定** | h5g 档继续积累样本，或推广 ilvl 200 档到其他英雄本。 |

run761 是隔离 Dark Matter observation/execution smoke：bot action 与 28237 非零命中均已验到，但其 wipe 永久排除 lifecycle，未推断效果；cohort run762 是合格的首场动态 wipe；run763 是前置超时诊断，未入 cohort 分母；run764 是合格的第2场动态 wipe；其28237伤害为0，未从n=2推断效果；run765 是第二个前置超时诊断，未入 cohort 分母；run766 为合格第3场动态wipe（5 deaths；action 11=8 true/3 false；28237 damage 6,994），n=3不推断效果；run767为第三个preclear timeout diagnostic（1 death/action=0），未入cohort；已定位死亡bot使共同接近预检提前return的前置框架候选；已build survivor-only retry；diagnostic server启动中，run768 smoke在1 death后五次survivor retry并完成前置（171.392秒），终态因roster casualty aborted；执行通过，仍不入Dark Matter cohort；恢复固定原binary后run769为0ms teleport-stage diagnostic，未入cohort；run770重复0ms teleport-stage diagnostic；已定位为`CANNOT_ENTER_TOO_MANY_INSTANCES`；已清五个测试账号instance times；run771为合格动态wipe（12 action，28237伤害5,038），effect cohort为0/4；run772为preclear casualty diagnostic，固定cohort候选预算耗尽且效果未验收；若继续须从clean modules重建单变量版本化binary后，再以零开始的新cohort；clean retry binary曾因ENOSPC失败；空间恢复后两次继续隔离构建，均于链接 `modules/libmodules.a` 因 `No space left on device` 失败；最近一次从约11 GiB可用空间开始、失败后约5.5 GiB，故11 GiB仍不足。其后用户明确授权删除未使用的26 GiB diagnostic build及14 GiB非live debug build（live server仍来自`var/build/obj`），可用空间约45 GiB；clean retry binary已成功构建、marker/provenance及ready/IDLE启动门已通过；排除样本run773（451.525秒/5 deaths wipe）以8 action（7 true/1 false）及28237→roster非零4,628闭合新binary action+hit gate。已预声明Dark Matter+survivor-retry R1 effect cohort；R1已关闭：run774–778均为合格动态5-death wipe（action=8/10/10/13/4；28237 roster damage=9,510/0/0/558/0）；仅run777 boss_hp_min=76%，故R1为**0/5 DONE**且效果未验收，不混入旧fixed cohort或smoke。Tribunal 的当前增量与诊断边界见 [`HANDOVER-2026-09-21-HOS-TRIBUNAL.md`](../HANDOVER-2026-09-21-HOS-TRIBUNAL.md)。

## 5 人 campaign 矩阵

**cohort 边界（2026-09-28）**：所有 `-h5g` 场景改用 `heroic5gear-n5talents-v2` 阵容（刺杀贼大雕纹 破甲 → 饥渴之血），同时 playerbots `410f8ffc` 起元素萨/刺杀贼循环和萨满大地图腾按搭配选择（见 [DPS-BENCHMARK](../DPS-BENCHMARK.md)）。此前的 h5g 结果不与之后合算。

| 副本 / campaign README | encounter | 当前结果与范围 | 状态 |
|---|---|---|---|
| [乌特加德城堡](../bosses/heroic-uk/MECHANICS-AUDIT.md) | [凯雷塞斯](../bosses/heroic-uk-keleseth/README.md) | 完整遭遇战，run322 4 kill、0 wipe、零死亡；冰墓实际被全队转火。 | **完成** |
| 同上 | [斯卡瓦尔德&达隆](../bosses/heroic-uk-skarvald-dalronn/README.md) | 完整遭遇战（10 前置 + 双 boss），run323 5/5、零死亡。 | **完成** |
| 同上 | [因格瓦尔](../bosses/heroic-uk-ingvar/README.md) | 隔离 boss 战当前构建累计 22/30 kill（73%，CI 56–86%）；不能等同完整副本。 **ilvl 200 档：10/10 kill**（上游同步前 5/5、后 5/5）。 | **完成（ilvl 200 档口径，2026-09-25 用户确认）；normal5 73%** |
| 同上 | [整本通关](../bosses/heroic-uk-run/README.md) | **整本通关 8/11**（复活修正后 1811–1813 连续 3 击杀，约 32 分钟；此前 1798 团灭、1806/1810 卡住均已修）：全 bot 队伍由坦克的 `dungeon run` 沿路线自行推进、开怪。 | **进行中（阶段 2）** |
| 英雄魔枢 | [整本通关](../bosses/heroic-nexus-run/README.md) | **整本通关**：2026-10-02 按真人打法稳定后 1935、1938、1941、1945–1947 击杀（46–53 分钟），v14 后 4 场 3 击杀；早期 4/6（1831、1832、1834、1855）：同一套领队逻辑换到第二个 5 人本；路线由生成器 + overrides（封印球体、裂隙组、去掉磨损者）。 | **进行中（阶段 2）** |
| 英雄艾卓-尼鲁布 | [整本通关](../bosses/heroic-an-run/README.md) | **整本通关 v17 4/4**（run 1885–1888，19–22 分钟）；2026-10-02 修复后 4/5（1961 团灭在阿努巴拉克）：克里克希尔守望者拉回入口斜坡拐角逐组打、哈多诺克斯在上层平台等、从坑底网洞跳进水池（`sent`/`summoned`/`hold`/`drop` 路线条目）。 | **进行中（阶段 2）** |
| 英雄灵魂洪炉 | [整本通关](../bosses/heroic-fos-run/README.md) | **整本通关**（2026-10-06）：从入口 3 次击杀（2212、2240 0 死、2242），25–34 分钟；遗留 2241 Devourer 中途停手一次。 | **进行中（阶段 2）** |
| 英雄古达克 | [整本通关](../bosses/heroic-gd-run/README.md) | **整本通关**（2026-10-05，已合并）：从入口到迦尔达拉 7 次击杀（含合并前回归 2204）（2164、2173、2175、2178、2182、2183、2204），33–37 分钟，前 6 次 0 死亡；检查点 3/3。 | **进行中（阶段 2）** |
| 英雄安卡赫特 | [整本通关](../bosses/heroic-ak-run/README.md) | **整本通关**（2026-10-05 第二次合并 `0004a68f`/`91291ac`）：从入口到沃拉兹 10 次击杀（2091–2134）；暮光信徒区多组已修。近段 20 场 14 杀 / 5 灭 / 1 超时，**5 灭全不在耶戈达**：塔达拉姆火焰球 3（三球叠烧 ~10.5k/s、满血 2.6 s 死，队伍被拉长躲不及）、暮光区 1、入口 trash 1；原「耶戈达志愿者」假设已证伪（2026-10-08）；塔达拉姆火焰球躲避（`exp/ak-taldaram-spheres`）**五路整本判定无收益**（燃烧中位 25,295 vs 改动前 27,503，改动前散布 1,482–55,600，死亡 2/5 vs 3/11）→ 封存不合并；而且"上一版径向候选点导致整本 3/3 卡死"的归因**是错的**（842/947 码卡死在 10-08 之前就有）。真正的主项是**卡死**：整本历史 **16 杀 / 23 灭 / 33 中止 / 1 超时（73 场，22%）**，中止是最大单一桶（45%，其中 15 个还没记原因）；形态已归三类（平台乘降后的空中节点、掉出地图 z≈-123、暮光区分层/拉怪后空转），共同根因是"路线层发一次动作、失败就等"，而真人靠 WASD + 每帧重规划；修法在 `exp/ak-route-stall`（`339b8447` + `f4b68214`：同层最近节点兜底、hold 路径兜底、无守卫直走，均带日志）。观察层缺口：卡死判据只看位移，抓不到"一直动但无进展"（realm2 空转 84 分钟靠手工 stop 收尾）。**2026-10-10**：①**暮光 hold 冻死根因坐实**——坦克下到下层 hold，2 名队员滞留在上层（节点 826/842，距 hold 43/44 码 > `GROUP_RANGE` 35）→ 到齐判据永不满足 → `DungeonRunActions.cpp:213` 静默 `return false`；而卡住看门狗在 **L510**，**顺序上够不到** → 历次"移动兜底"全白改。②**修法（ws-L）验证有效**：在 L213 前先问一次 `StuckWithoutProgress`，单变量 A/B（ws-M 纯 HEAD vs ws-L）中 M 精确冻死 @1138 `(497.3,-806.1,-24.2)`，L 则卡 ~130 s 后推进到 **1818**（Jedoga 区）→ **机制层坐实** ✓。③**比率层无结论**：A/K 批次跑满 30 场**打平（8/15 vs 8/15）**，中途的"45% vs 87%"是假信号；M/L 同理不下结论。④**减员大头更正**：全程承伤 top 是 **Deep Crawler 308k / Eye of Taldaram 233k / 火焰球**，暮光信徒只排 3/6/8，811 s+1228 s 两次早死都在**塔达拉姆区** → **下一轮该做塔达拉姆/火焰球**。 **2026-10-12（`heroic-ak-run-h5g-cc`）**：当日基线 **1 kill / 14 场**，均时 767–1300 s（比原版 `heroic-ak-run-h5g` 的 2474 s 短得多 = **更早崩，不是打得更久**）。本轮量的是「全员脱战站着」的两个来源，不是 boss 机制。①**换包循环修好（ws-V，单变量隔离：build-U 只重编观察器，build-V 只重编 `DungeonRunActions.cpp`，U→V 就这一处）** ✓：`NextItem` 的 `!nearest` 分支原来直接 `continue` 换包，怪一 evade 就换、回来再拉，循环往复 —— **U 批次 realm2 run2426 在 along=245 停 680 s、realm3 run2441 停 540 s**，双双 `route stalled` 中止；改成「守在集合点等它回来」后 **V 的 realm2 run2429 同处只停 135 s 即通过**，一路推到 along=826（1575 s）。**680/540 s → 135 s，本轮最大单笔收益** ✓。②**该补丁有洞（ws-X 补）**：把「没有可打的怪」一律当成「等它回来」是错的 —— **包清掉后 route item 不会自动退休**（只有 `_pullAttempts` 攒到 `MAX_PULL_ATTEMPTS` 才关）；且 `NextItem` 返回 `target=nullptr` 时 `Execute` 的 hold 分支守卫 `if (item && item->hold && target && ...)` **要求 target 非空** → 整段跳过、落进末尾 `!target && ...` 早返回 = **不走去集合点、不 hold、无看门狗、不换包，纯站着**。实测 **realm1 run2430 在 (466.4,-1027.0,30.3) 冻 455 s**（同批 realm2/3/4 同处只停 85–140 s）。修法：`AnySpawnAlive(item)` 区分「怪还在等它回来」与「已清往前走」，并让无 target 的等待也进 hold 分支复用 `StuckWithoutProgress`（90 s 上限）。③**团灭判定改按死亡时间窗（ws-W，回放已验证、实跑待验）**：原判据 `all_of(isDead())` 需连续 3 tick 成立，但 **playerbots 的 bot 死后约 2 秒就在墓地复活**，`route_progress` 的 `alive=N/5` **从不落到 0**（realm1 run2320：310–313 s 五人相继阵亡，**315 s 已 alive=1/5**）→ 真团灭被记成 `aborted: route stalled at 84 yd`，跑尸回来又磨 450 s。**累计口径「5 人都死过」也不对**：315 场里 76 场 kill 中有 2 场全员都死过（run2408 死亡摊在 29 分钟、run2423 摊在 18 分钟）→ 会误判 2 场胜仗。改用**窗口**：全员本次 attempt 内都死过、且首末死亡间隔 ≤ 60 s。阈值依据：wipe 场 97 次全员死亡**中位 31 s / p25 22 s**，kill 场仅 2 次全员死过**最小 735 / 1723 s**，误记成 aborted 的 3 场真团灭窗口 **3/11/17 s** → 60 s 落在 **[17, 735] 的空档**；回放 72 场 wipe 不变、3 场 aborted→wipe、**0 场 kill/timeout 受影响**。**下一步**：装 ws-X（V+X 补洞+W 三合一）跑同口径批次。 **（10-12 后半段）** ④**ws-V 批次终值**：中位最远 along **697 → 1818**，realm1 run2431 **通关**（3148 s，1 死，最远 2481＝沃拉兹门口）→ 卡死修掉后队伍第一次稳定走到 4 号 boss。⑤**新头号卡点＝耶戈达集合点**：realm2 run2429 / realm3 run2442 **独立复现同一坐标** `route stalled at 1818 yd (tank at 366.2,-729.8,-16.2)`，`var/realmN/Playerbots.log` 各 45 次 `waiting for boss item=49 to be attackable`（**trace 只在 Playerbots.log，不进 stdout**；item 索引按 **along 排序**不是文件行序）。机制：item 49=耶戈达、item 48=她的入会者，同一集合点，**集合点离入会者中心 24.8 码而入会者要 26 码内才起身** → 跪着的入会者不可攻击 → item 48 被 `_summonedDone` 永久标记 → boss 不可打 → `return false` 无限等。修法 ws-Y（45 s 超时后走上去）**这批未触发**（竞态没往坏处走）。⑥**第三种形态 → ws-Z**：4/5 阵亡后被 `teleport:to_map=571`（达拉然）复活、活着的 1 人留在副本内 → 领队已死进度冻结 → 8 分钟后记成 `aborted: route stalled`。被传出去的 bot **510 秒零位移**（坐标逐位不变）＝不会自己走回来，恢复不可能。**用户拍板「领队已死直接标识为团灭」**：卡住中止分支先判 `!tank->IsAlive() \|\| tank->GetMapId() != scenarioMap`，成立记 Wipe。**回放 93 场历史卡死：13 场翻成 wipe**（12 场领队已死 + 1 场领队活着但在达拉然——纯按「已死」会漏，必须带上「不在场景地图上」），对击杀场零风险。⑦**`-cc` 是否净负面**：十月整月 12.5%(6/48) vs 原版 31.5%(45/143)，z≈2.6/p≈0.01 但日期构建混杂；同日 10-11 23.1%(3/13) vs 34.5%(10/29) 方向一致但 n 太小。**定论靠 ws-Z 批次的同小时 A/B（4 lane 原版 + 4 lane `-cc`）**。 **（10-12 晚段，头号失败桶定位）** ⑧**A/B 第一轮 8/8 全灭**（原版中位 along 998、`-cc` 632），n=4 判不出——按此复算，要「证明」12.5% vs 31.5% 需 **71 场/臂（共 142 场，8 lane 连续跑约 11 小时）**；**改为按用户决定走原版**（两口径同向且原版更简单），A/B 问题挂起。⑨**第一大厅三组 Deep Crawler 一起开打 = 头号失败桶**（四场独立复现）：item1(1只,485.2,-995.7) 与 item3(4只,493.4,-972.8) **相距 24.3 码**，`pull=30` 让领队为够着 item1 从集合点往前走了 **18 码**，停在离 item3 最近那只 **24.8 码**处 → 1+4 只同时上场 → 5 人 40 秒被打光（当天 47%）。**逐秒时间线（realm6 run2437）**：55–75 s 走到 hold，80–135 s 停在 (475.5,-1010.5)，85 s 起 combat=true，5→4→3→2 递减。**判据（前 300 秒同时 Deep Crawler 峰值）**：**kill 场从未超过 3**（这条是整套诊断的基石，多次复核成立）；FIX 前 wipe/aborted 场 **≥4 的比例：原版 55%（6/11）、`-cc` 75%（9/12）**。
「3 只同时」是普遍现象（95–105 s 几乎每场都有，通关场也吃），**第 4 只加入才是分水岭**。
⚠️ **口径警告**：第一版工具带 `duration_ms > 0` 过滤，只统计已结束的场次，而**早灭的先结束** → 存活者偏差，曾算出「43% → 14%」的假改善；
去掉过滤后（含在飞场次的前 300 秒）**原版 55% → 43%（n=7）等于没测出**。另外三组 Deep Crawler 是 **1+3+4=8 只**，有些场次三组全拉，峰值能到 8——「1 只 + 4 只」只是其中一种形态。⑩**修法 ws-pullback（拉完回撤到集合点再打）**：只让领队回撤（`item->hold && target && !item->boss && GroupFighting() && !AtHold && dist<=15` → MoveTo(hold)），**不动队伍扣留逻辑**（run 2124 前科：战斗中扣住队伍 → 被扣在看不见裂隙处七分钟打不掉）。**分支确认在执行**——临时诊断 `PULLBACK CHECK` 打出 `hold=true boss=false target=Deep Crawler fighting=true atHold=false dist=11.4`，六项判定全真；同场景对照领队到集合点平均距离 **20.9 → 10.8 码**。**批次终值（20 场，ws-pullback 全原版，含在飞场次前 300 秒）**：
第一大厅 Deep Crawler 峰值 **≥4 的比例 6/19 = 32%**，对照 **FIX 前原版 6/11 = 55%**（`-cc` 75%）——**方向一致但 Fisher p≈0.22，n=20 仍未显著**；
最远 along 中位 577（FIX 前混合口径 349），0-499 占比 45%（前 52%）。批次 19:36 起跑，20 场后因机器休眠收尾（用户要求 20:30 前停）。
**结论：行为层已验证，结果层方向一致但未达显著，需要更多样本或更强的改动。** **⑬补的一刀（路线数据）：集合点本身的位置。** 回撤只把领队带回集合点，而**集合点本身就在仇恨边缘**——旧 `hold=466.4,-1027.0,30.3` 到三组只有 **36.5 / 35.2 / 52.5 码**。把三条共用该 hold 的条目（`pack 199`×2、`pack 221`）改成路线真实节点 **`node 139 (442.0,-1044.7,29.0)`**，到三组 **65.3 / 58.6 / 80.3 码**。**重载不用重启**：`playerbots routes reload`（`Console::Yes`，从 FIFO 发，8 个 realm 各一次；约束是「没有 bot 在跑路线时」）。实测生效：批次跑起来后 60–180 s，realm1/3/8 领队坐标**正好是 442.0,-1044.7** 且 `combat=true`。 **⑭本批（回撤 + 新集合点）终值（16 场）**：**kill 4/16 = 25%**（四场最远 along 2481/2481/2481/2497）……

> ⚠️⚠️ **2026-10-13 02:45 重大更正 —— 上面 ⑨ 的「判据」与 ⑩⑭ 的「改善」都不成立** ⚠️⚠️
>
> 我自己的分析脚本用 **`r.id` 单独做 key、没带 realm**，而**不同 realm 的 run id 会重复** → 不同 realm 的同号 run 被合并、峰值被抬高。
> 用正确口径（realm+run 唯一 key）重算 **10-09 起 206 场原版**：
>
> | 结果 | 第一大厅 Deep Crawler 峰值 |
> |---|---|
> | **kill（38 场）** | 2只:2、3只:34、**4只:1、5只:1 → 最大 5** |
> | wipe（97 场） | 2只:4、3只:68、**4只:23、5只:2** |
> | aborted（71 场） | 2只:4、3只:58、**4只:7、5只:2** |
>
> **①「通关场次峰值从不超过 3」是错的**（38 场 kill 里 2 场到 4–5）。关联方向仍成立（≥4 占 wipe 的 26%、kill 的 5%，5 倍），**但不是干净分界**。
> **②基线是 22%，不是 55%。** 同日内：**22:19 之前 15/69 = 22% → 新集合点批次 3/16 = 19% → 加量批次 6/32 = 19%** —— **改动对判据的影响等于零。**
> **③因此 ⑩（回撤）与 ⑬（新集合点）的「有效性」在本数据上不成立。** 唯一还站得住的是 ⑩ 的行为层证据
> （领队到集合点距离 20.9 → 10.8 码，同场景对照）和 ⑬ 的「改动确实生效了」（领队坐标落在新集合点）。
> **④通关率**：同一天内 22:19 之前 **0/55 = 0%** → 新集合点批次 **4/16 = 25%** → 加量 **2/24 = 8.3%**，合计 **6/95 = 6.3%**。
> 而**按天看原版通关率是 10 倍级波动**（10-10 **53.6%** / 10-11 34.5% / 10-12 **5.6%** / 10-13 9.4%），今天整天都低，
> 所以拿今天的数据判任何改动的通关率收益都不成立。
> **重新做这条线的正确姿势**：先固定一个「同一天、同二进制、交替 A/B」的对照，再做单变量改动 —— 不要跨天比、不要用带 bug 的聚合脚本。⑪**两个观察层坑**：**`TraceDue()` 的 10 秒窗口是全 action 共享的，会把分支的 trace 完全饿死**（该分支跑了数十秒一行没打出来，差点被我判成「没执行」）→ 判「是否执行」必须用独立计时器或打印判定项取值；**重启 worldserver 必然留下 `finished_at IS NULL` 的孤儿行，而批次轮询靠这一列判忙闲，一行就能卡死整批（当天三次）** → 已把「闭合孤儿行」加进 `restart_realm.sh` / `restart_world.sh`。⑫**验证进展**：**团灭时间窗（ws-W）已验证** ✓ —— realm4 run2444 五人死在 **382/392/410/417/418 s（36 秒窗口）**，老 `allDead` 没抓到、新窗口抓到；ws-Z 与 ws-Y 仍未被触发（93 场回放支持 ws-Z）。 | **进行中（阶段 2）** |
| [魔枢](../bosses/heroic-nexus/FIXTURE-SURVEY.md) | [泰蕾斯特拉](../bosses/heroic-nexus-telestra/README.md) | 完整链路已有击杀；run409 控制链 3 kill、2 作废。 **ilvl 200 档：5/5 kill、0 死**。 | **当前配置击杀** |
| 同上 | [阿诺姆鲁斯](../bosses/heroic-nexus-anomalus/README.md) | 正常规则；300s 档 9/10，420s 档 4/5（不同预算 cohort）。 | **完成** |
| 同上 | [奥莫洛克](../bosses/heroic-nexus-ormorok/README.md) | 完整链路 6/8，0 boss-stage wipe；2 场清怪减员。 **ilvl 200 档：5/5 kill、1 死**。 | **当前配置击杀** |
| 同上 | [凯利丝塔萨](../bosses/heroic-nexus-keristrasza/README.md) | 隔离形态（三球体 DONE fixture）run422 5/5、零死亡；端到端链式未验。 | **稳定击杀（隔离）** |
| [艾卓-尼鲁布](../bosses/heroic-an-run/README.md) | [阿努巴拉克](../bosses/heroic-an-anubarak/README.md) | 完整遭遇战有 kill；历史优化与共享层证据见 README。 **ilvl 200 档：53 kill / 61 启动（87%）**；失败为 7 次潜地期间全员脱战致 boss 复位（`SelectVictim` 无目标 evade，战斗引用断开原因未找到，最近 20 场未复现）+ 1 次超时；躲 AoE 无收益。 | **调查中** |
| 同上 | [哈多诺克斯](../bosses/heroic-an-hadronox/README.md) | 完整遭遇（召唤物开怪 + 实例状态确认），ilvl 200 档 + MasterlessAvoidAoe + 坦克离云 + 克里克希尔节点作用域修正：**5/5、0 死，144–189 秒**（run915–919）。此前各 cohort 在 DPS 被克里克希尔节点劫持下测得，已作废。 | **稳定击杀（ilvl 200 档）** |
| 同上 | [克里克希尔](../bosses/heroic-an-krikthir/README.md) | 完整遭遇（含 9 只前置守望者）。ilvl 200 档 + 开怪门禁 `PrerequisiteRepullDelaySeconds=20`（raidtest `4790175`）：**17/20 启动 kill**（run950–982，原 15/30）；进入 boss 战后全部击杀。剩余中止为全员脱战时 boss 自身 evade。 | **基本稳定（ilvl 200 档）** |
| [达克萨隆要塞](../bosses/heroic-dtk-trollgore/README.md) | Trollgore / [Novos](../bosses/heroic-dtk-novos/README.md) / [Tharon'ja](../bosses/heroic-dtk-tharonja/README.md) / [King Dred](../bosses/heroic-dtk-dred/README.md) | 四 boss 均已有正常规则隔离 boss 战通过；Dred 经共享 LOS 修复后 15/16。 | **完成（boss 机制口径）** |
| 同上（my-mac） | [整本通关](../bosses/heroic-dtk-run/README.md) | **整本通关**：入口整本 100100–100103 连续 4/4，合并后 100129、100133 击杀（32–36 分钟，1–2 死）。大厅南呕吐者用 `clear=` 等它走远再开怪；德雷德房间先驯兽师再德雷德拉到东北角。2026-10-04 已合并（playerbots `main` = `dac62432`、raidtest `dev` = `691c166`）。 | **进行中（阶段 2）** |
| [古达克](../bosses/heroic-gd/README.md) | [斯拉德兰](../bosses/heroic-gd-sladran/README.md) | 隔离 boss 战合并后 3/5；平台阵位 0/5 已回退。 **ilvl 200 档：10/10 kill、0 死**（上游同步前 5/5、后 5/5）。 | **完成（ilvl 200 档口径，2026-09-25 用户确认）；normal5 不稳定** |
| 同上 | [莫拉比](../bosses/heroic-gd-moorabi/README.md) | 完整遭遇；旧 cohort 16/20，当前局部修复 run685 5/5、零死；不可与旧样本合并称稳定。 **ilvl 200 档：5/5 kill、0 死**。 | **当前配置击杀** |
| 同上 | [德拉克瑞巨像](../bosses/heroic-gd-colossus/README.md) | 隔离 boss 战 5/5、零死亡；移除了非机制常驻单位，原生 Mojo 链保留。 | **稳定击杀（隔离）** |
| 同上 | [迦尔达拉](../bosses/heroic-gd-galdarah/README.md) | 隔离 boss 战累计 10/10、零死亡；载具移除后骑手仍可能参战，范围已如实记录。 | **稳定击杀（隔离）** |
| 同上 | [凶残的艾克](../bosses/heroic-gd-eck/README.md) | 正常规则原生召唤链累计有效 10/10 kill、零死；无 DB spawn 的框架问题已另行记录。 | **完成（boss 机制口径）** |
| [安卡赫特：古代王国](../bosses/heroic-ak/README.md)（my-mac） | 纳多克斯 / 塔达拉姆 / 耶戈达 / 阿曼尼塔 / 沃拉兹 | **仅 ilvl 200 档**（用户指定）：纳多克斯 **10/10、0 死**；沃拉兹 **10/10、0 死**；阿曼尼塔 boss 阶段 6/6 kill（含坦克修复前 4 场），但清怪不稳，已定位并修复坦克被被动蘑菇勾走（共享层，待回归）；塔达拉姆场景未打通（清怪路线/连通性）；耶戈达未建（开场信徒是召唤物，需框架支持）。 | **my-mac 逐 boss 线收尾（2026-10-02）**；整本通关由本机 `heroic-ak-run-h5g` 推进 |
| [闪电大厅](../bosses/heroic-hol/README.md) | Bjarngrim / Volkhan / Ionar / Loken | **仅 ilvl 200 档**：Bjarngrim **5/5**（0 死，核心脚本副官重召死循环已修 `4048589b3`）、Volkhan **5/5**（0 死）、Ionar **5/5**（0 死）、Loken **5/5**（1 死），均隔离 boss 战、机制已核对触发。 | **完成（ilvl 200 档）** |
| 同上（my-mac） | [整本通关](../bosses/heroic-hol-run/README.md) | **整本通关 4/5**（2026-10-08，100264–100268，已合并；此前约六成，2026-10-06）：加穿行段后 30 场 18 击杀（31–45 分钟）。熔渣坑穿行（`pass`）、守望者大厅逐条触发线等待（`wait`）、比亚格里姆等巡逻走远（`clear=`）、走廊两对先锋只在离固定组最远处拉、沃尔坎前先清西环、艾欧纳 28 码开打。已合并（playerbots `main` = `9e3f00c0`、raidtest `dev` = `e22c46a`）。 | **进行中（阶段 2）** |
| [乌特加德之巅](../bosses/heroic-up/README.md) | Svala / Gortok / Skadi / Ymiron | **仅 ilvl 200 档**：Svala **5/5**（1 死，AT 开战+走到开怪点；2026-09-27 核心 Ritual Strike 按 TC 对齐后 run1447–1451 5/5 2 死）、Gortok **5/5**（0 死，宝珠开战）、Ymiron **4/5**（Bane 修复后，隔离）；Skadi **3/6**（鱼叉链已实现 `21fcad00`，完整遭遇；2026-09-27 坦克逐只拉怪 `e925b1b3` + 躲冰霜吐息 `6c69e81e` 后 2/5，一场 1%，BACKLOG 14）。 | **3/4 完成（ilvl 200 档）** |
| 同上（my-mac） | [整本通关](../bosses/heroic-up-run/README.md) | **整本通关 5/5**（2026-10-07，100246–100250，26–30 分钟，1–2 死；已合并 playerbots `main` = `f4c90970`）：斯卡迪落地坦克远程嘲讽接住、坦克不躲旋风斩；伊米隆灾祸期间一切打到他的伤害停手；领队去处理暗处缠住队员的怪（共享层）。斯卡迪站位留在触发点：挪到发射器在整本里更差（3/5、推进 0/3），检查点因开局英勇可用而偏乐观。 | **进行中（阶段 2）** |
| [灵魂洪炉](../bosses/heroic-fos/README.md) | Bronjahm / Devourer of Souls | **仅 ilvl 200 档**：Bronjahm **4/5**（Corrupt Soul 目标离 boss 25 码 + DPS 直接打碎片）、Devourer **3/5**（哀嚎之魂期间非坦克站 boss 背后），playerbots `fdd4ff99`。 | **基本稳定（ilvl 200 档）** |
| [萨隆矿坑](../bosses/heroic-pos/README.md) | Garfrost / Ick / Tyrannus | **仅 ilvl 200 档**：Garfrost **4/5**（2026-09-27：核心永冻按视线对齐 `9c3e797ea` + 坦克 8 层带怪绕岩石 `3aa34c1d`；改前 0/5）；Ick **5/5**（开怪点移近，真因是治疗锚点拴绳而非载具）；近战躲岩石 0/5 已撤回；Tyrannus **5/6**（隔离跳过隧道，script 模式 + AT 开战，bot 未改）。 | **3/3（ilvl 200 档）** |
| [紫罗兰监狱](../bosses/heroic-vh/README.md) | Moragg / Erekem / Ichoron / Lavanthor / Xevozz / Zuramat / Cyanigosa | **仅 ilvl 200 档，隔离（夹具放出牢房 boss）**：Ichoron / Lavanthor / Moragg / Erekem / Zuramat 各 **5/5**（0 死），Xevozz **4/5**；Cyanigosa **6/6**（房间中央召出）。 | **7/7 完成（ilvl 200 档，隔离）** |
| 同上（本机） | [整本通关](../bosses/heroic-vh-run/README.md) | **整本 1/14**（2026-10-07，2318 通关；未合并 `backlog/vh`）：Xevozz 必灭、第 12 波后守门波次团灭，待定装等/打法  |  |
| [净化斯坦索姆](../bosses/heroic-cos/README.md) | Meathook / Salramm / Epoch / Mal'Ganis / Infinite Corruptor | **仅 ilvl 200 档，隔离（夹具召出，跳过护送与波次）**：五个 boss 各 **5/5**（0 死）；Mal'Ganis 用投降判据。 | **完成（ilvl 200 档，隔离）** |
| [魔环](../bosses/heroic-oculus/README.md) | Drakos / Varos / Urom / Eregos | **仅 ilvl 200 档**：Drakos **5/5**（完整）；Varos **5/5**（地面隔离，非龙战）；Urom **5/5**（内环本体战隔离）；Eregos **2/5**（龙战完整遭遇；骑龙躲 Planar Anomaly `d1181635`，改前 0/14，剩余团灭在 20–30%）。 | **4/4 有击杀（ilvl 200 档；Eregos 不稳定）** |
| [冠军的试炼](../bosses/heroic-toc5/README.md) | Grand Champions / Eadric / Paletress / Black Knight | **仅 ilvl 200 档，隔离**：Eadric **5/5**；Paletress **5/5**（反射护盾修复 `647c9c66` 后，修前 0/3）；Black Knight **5/5**（副本事件开战，正常规则）；Grand Champions 地面阶段 **6/6**（隔离，跳过骑乘，`KillOnInstanceData`）；**完整遭遇（骑乘 + 地面，正常规则）2/5**（2026-09-27：bot 自拿枪上马、拼枪破盾、践踏，`heroic-toc5-champions-h5g`）。 | **4/4（ilvl 200 档；Grand Champions 完整遭遇不稳定）** |
| [映像大厅](../bosses/heroic-hor/README.md) | Falric / Marwyn / Frostsworn General / 巫妖王逃亡 | **仅 ilvl 200 档**：Frostsworn General **5/5**（隔离；核心反射体免疫修复 `12c3ed4b7`）；Falric **3/18**（波次 + Hopelessness 总吞吐，BACKLOG 23）；巫妖王逃亡 **0/5**（2026-09-27 首建，隔离前三战与对峙剧情；过 3 面冰墙 3 次、倒在第 4 面，BACKLOG 23）；Marwyn 未建（链式）。 | **1/4；其余待确认** |
| [岩石大厅](../bosses/heroic-hos/README.md) | Krystallus / [Maiden](../bosses/heroic-hos-maiden/README.md) / [Tribunal](../bosses/heroic-hos-tribunal/README.md) / [Sjonnir](../bosses/heroic-hos-sjonnir/README.md) | Krystallus 5/5（总2 death，证据边界）；Maiden 隔离 5/5（1 death）；Tribunal r32 1/5 DONE、未完成；Sjonnir **隔离 boss 战 5/5**（fixture 预置 Tribunal DONE+开门；正常规则续链仍框架阻断）；Tribunal ilvl 200 档 5/10。 | **完成（boss 机制口径；Maiden/Sjonnir 隔离，Tribunal 需 ilvl 200 档）** |
| 同上（本机） | [整本通关](../bosses/heroic-hos-run/README.md) | **整本 7 次通关**（2339/2345/2363/2364/2365/2369/2370，2026-10-08；最近 11 次 5 通；未合并 `backlog/vh`）  |  |

## 团队副本 / 非当前队列

| campaign | 当前结论 | 状态 |
|---|---|---|
| [纳克萨玛斯 10 人：帕奇维克](../bosses/naxx10-patchwerk/README.md) | **ilvl 200 档，raid10 阵容**：**5/5**（2026-09-28，183–188 秒；副坦不嘲讽主坦 + 近战等副坦 `254e2e67`；大厅小怪按「已清」移除）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：格罗布鲁斯](../bosses/naxx10-grobbulus/README.md) | **ilvl 200 档，raid10 阵容**：**5/5**（2026-09-28，231–293 秒，bot 未改；场景移除缝合巨人）。注射爆炸站位可优化。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：格拉斯](../bosses/naxx10-gluth/README.md) | **4/5**（2026-09-28 第二轮，330–355 秒，狂暴 360；两坦轮换拉僵尸 `633f2949`）。余量小。 2026-09-29 共享层正义防御改动后回归 **3/6**（1769–1771、1774–1776）：击杀 246–270 秒更快；失败两次撞狂暴（9%、46%）、一次开怪时治疗走位主坦 8 秒阵亡，与改动无关。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：塔迪乌斯](../bosses/naxx10-thaddius/README.md) | **5/5**（2026-09-29，227–408 秒；坦克只对落地那只宠物嘲讽、空中不嘲讽 + 平台阶段输出与同步 `24f94443`）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：阿努布雷坎](../bosses/naxx10-anubrekhan/README.md) | **4/5**（2026-09-28，161–219 秒，bot 未改；准备点必须在治疗距离内）。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：黑女巫法琳娜](../bosses/naxx10-faerlina/README.md) | **4/5**（2026-09-28，121–130 秒，bot 未改；房间小怪按「已清」移除）。寡妇之拥未利用。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：迈克斯纳](../bosses/naxx10-maexxna/README.md) | **5/5**（1715–1720）：bot 走穿蛛网的真因是目标 z 陷在地面下、核心纠 z 漏掉表面，共享层 `LiftSunkenDestination`（`1c2bf120`）修；驱毒 + 打茧并守住茧目标（`ffdd3da3`）。 | **通过** |
| [纳克萨玛斯 10 人：瘟疫者诺斯](../bosses/naxx10-noth/README.md) | **5/5**（2026-09-28，250–363 秒，0 死，bot 未改，无夹具）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：肮脏的希尔盖](../bosses/naxx10-heigan/README.md) | **5/5**（2026-09-28，181–436 秒，bot 未改，无夹具）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：洛欧塞布](../bosses/naxx10-loatheb/README.md) | **4/5**（2026-09-28，248–276 秒，bot 未改，无夹具）。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：教官拉苏维奥斯](../bosses/naxx10-razuvious/README.md) | **5/5**（2026-09-28，160–237 秒；坦克开怪追敌上限豁免 + 拿仇恨窗口）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：天启四骑士](../bosses/naxx10-horsemen/README.md) | **5/5**（1764–1768，232–272 秒）：阵容换恢复德（`raid10-ilvl200-v1-resto`，仅本 boss）；前排两坦按印记层数换、吸引者与副坦治疗开怪前就位（playerbots `6d095444`、共享层正义防御不救坦克 `17815355`）。 | **通过** |
| [纳克萨玛斯 10 人：萨菲隆](../bosses/naxx10-sapphiron/README.md) | **5/5**（2026-09-29，243–259 秒；空中散开 + 冰块后方站位修正 + 开场背后站位）。 | **完成（ilvl 200 档）** |
| [纳克萨玛斯 10 人：克尔苏加德](../bosses/naxx10-kelthuzad/README.md) | **4/5**（2026-09-28，519–701 秒，bot 未改）。 | **基本稳定（ilvl 200 档）** |
| [纳克萨玛斯 10 人：哥特克](../bosses/naxx10-gothik/README.md) | **5/5**（1801–1805，约 340 秒、全部零死亡）：全员生者一侧不分组，2 分钟时脚本自动开门；猎人远程开怪（raidtest `PullerSlot`）。 | **通过** |

## 口径规则

- “完成”只指本表写明的 campaign 验收范围；当前五人线一般是独立 boss 机制验证，**不是整本自主全清**。
- 隔离、fixture、不同 roster、预算、装备或 binary 的样本单独分 cohort；不得合并成击杀率。
- `kill` 必须由 encounter 的真实完成条件确认；运行中 `aborted/0` 只是占位，不能计结果。
- 新 boss/团队 campaign 依 [`CAMPAIGN-TEMPLATE.md`](../CAMPAIGN-TEMPLATE.md) 建副本矩阵，依 [`BOSS-TEMPLATE.md`](../BOSS-TEMPLATE.md) 建 encounter 证据记录。
