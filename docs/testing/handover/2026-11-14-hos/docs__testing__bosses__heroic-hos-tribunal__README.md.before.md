# 英雄岩石大厅 / Tribunal of Ages（map 599）

## 2026-11-13 留存A4对照：原始4/5，电源窗口未通过严格验收

realm1/3/4/5通关，realm2前段151.110秒wipe，五槽均自然闭合，无编译/源码回退/补跑/提交。四个到达Tribunal的槽全部通过，132护卫，第7/8/10批12个完整窗口无玩家死亡；realm5最后一批后仍有Custodian致死及后段/最终减员。前段spawn126700坦克首死与历史A4同型，早于电源转换，说明旧版也有风险。

**23:16:06合盖DarkWake、23:16:11恢复FullWake，四个成功槽当时在飞；原始4/5保留，严格干净对照未接受。** 最大原生事件间隔1024ms，不能写成已证实5秒world停顿，也不能宣称环境等价或已恢复稳定。当前C1最后无电源污染整本仍1/5，各版本/本批分母独立。下一步保持开盖/接电、按新授权做独立A4五槽，不补本批，不先叠加交怪/治疗/权重。[完整结果、分类及下一步](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/FINDINGS.md)

23:35:14独立核对八库/端口/本轮进程收尾，35配置/五个pmon恢复，74输入、产品差异和四库HEAD保留；私有凭据/备份/FIFO已删，25阵容匹配cheat0。本轮五场授权已用完，无在飞场次。下方为各轮当时记录，当前以本节及START-HERE为准。


## 2026-11-13 版本回归审计：暂停叠加，先对照留存4/5版

用户指出4/5→3/5→1/5下降后，已完成[三版源码/配置/阵容审计与下一轮计划](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-version-regression-audit-2026-11-13/README.md)。15/24/24份显式源码指纹全部还原匹配，共有34份基础配置及三批75份同槽阵容一致。A4→B3有20文件变化，包含交怪89/凝视、治疗、全局奉献等；B3→C1仅9文件新增78行（全局清算守卫7行+局部54的71行）。回归信号成立，单项因果未定；交怪OK但无路径构成优先隔离的机制风险，不继续先加恢复分支。

下一步为留存A4完整二进制配旧路线、固定五槽原入口对照，无需先编译或回退工作树；计划已准备，运行待新授权，未启动。当前最新仍1/5，历史4/5与B3的3/5分别保留。本轮仅离线产物/文档，产品源码、配置、四库HEAD和既有证据保留，无构建/数据库/开场/提交。下方各轮“下一步”是当时记录，以本节与START-HERE为准。


## 2026-11-13 第7/8/10护卫批次离线复盘完成

九窗27护卫对照把两类空档分开：realm3第7批生成后1.005秒法师死亡，首击前尚无已观测合法候选；realm5第8批法师至少14条交怪OK，先no_safe_path，死亡前441ms才启动交怪路径；realm1第10批萨满至少13条OK，与坦克约40.48码且无交怪路径启动。交怪源码无坦克LOS/距离>30码等门禁及无安全候选均可返回true，Engine记录OK后结束该轮，不能当作移动成功。对照也有no_safe_path而不减员，不能直接删安全检查。[完整复盘](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-first-contact-review-2026-11-13/README.md)

下一项先评审[交怪受阻后的局部安全恢复](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-first-contact-review-2026-11-13/RECOMMENDATION.md)，保留54/89、RD/治疗权重及凝视/地板/护卫正面安全约束；第7批首次爆发独立验收。第8批死前最后采样RD尚差363ms、HoR6089ms，不误写为技能全空闲。纯离线，无产品修改、数据库/服务器、构建、新场次或提交，原五场198份证据及73冻结输入保持原值，原入口仍独立1/5。

## 2026-11-13 局部清算54同版原入口：1/5，五场已闭合

**最新批次1/5，尚未稳定，无在飞场次。** realm3/run2503击杀2470.676秒、3名角色4次死亡；realm2/run2489前段怪群wipe399.722秒，realm4/run2505 Krystallus wipe829.329秒，realm1/run2511与realm5/run2467 Tribunal wipe2013.636/1922.287秒。与旧版3/5、历史4/5和检查点分母独立，不把五场差异当单项改动回退证明。[结果、逐场证据与下一步](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/FINDINGS.md)

三个Tribunal槽99护卫，新动作14提案、12OK/2USELESS；12OK均有真实62124/67485及后续坦克受害者样本。当前近身目标的高优先级入口未消除首次发现、未入attackers、旧current或LOS空档；下一步先离线对齐第7/8/10波首次减员和阵型/目标选择，不继续盲加权重。前段pack200/202/204的混群与Krystallus碎裂/侧边杂兵独立保留。realm3正常Brann离场，前段同spawn在Tribunal之后无新增正伤害；其余四场返程未覆盖。

本轮复用既有b6df…二进制，无编译、新策略、补跑或提交。八库未闭合0，自启进程/端口退出，35配置/五个pmon恢复，73输入及四库分支/HEAD/产品差异不变，私有凭据/备份/FIFO已删；25阵容匹配、cheat0，无真实睡眠、最大原生间隔819ms。[独立收尾](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/final-verification.json)。五场授权已完成用完，下一项仅离线排查。

## 以下为逐轮历史

下面的“当前”“待授权”“下一步”为各轮当时状态；最新状态以本页上节和docs/START-HERE.md为准。

## 2026-11-13 后段世界状态离线对照完成

run2510后段首死来源精确归入前段pack200/202/204；Brann从1451码加入，跳过前段拉怪节点但世界NPC仍存在。旧原入口三成功场均在前段接战同spawn、正常离场后无新增正伤害。两组施法怪本场仅10.464秒相隔，旧成功场56–79秒；59152为前向锥形Forked Lightning，不能全归嘲讽漏接。先保留策略，建议复用同版做原入口5场，暂不叠加共享治疗修复或改检查点清怪。新批次待授权/未启动，本轮纯离线，产品/73输入不变，旧原入口仍3/5。[完整复盘与下一范围](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-post-exit-review-2026-11-13/README.md)

## 2026-11-13 局部清算54实测：Tribunal通过，后段wipe

38项真实方法边界通过、负对照预期失败，MTHREADS=4构建并冻结ws-hos-pickup-1113。realm1/run2510在804.190秒后段静态怪群自然wipe；Tribunal零死亡且正常离场。新动作2次OK均有真实清算/1312伤害/后续转坦克，但奉献当时仍冷却，严格优先级净收益有限。牧师首死为1.258秒内顺劈及两笔59152共20993；下一步先离线对齐后段拉怪/站位/治疗链。八库/35配置/pmon/73输入已独立收尾，私有运行文件已删，授权用完无补跑/提交，旧原入口3/5不变。[实测与边界](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-pickup-action-2026-11-13/brann-checkpoint/FINDINGS.md)

## 2026-11-13 局部清算54实施，尚未编译

用户同意后已实施局部清算54：仅七份HoS源码新增71行，独立动作名和取目标/执行前重查，正常施法继承原清算；RD55、全局27、奉献52及避险不变。1446份其他源码保持原值，静态范围/规范/独立审查通过，38项真实方法边界夹具与负对照仅准备未编译执行。未构建服务器、未开新场/改配置/提交，旧原入口3/5不变。下一步待明确边界编译、四线程构建与唯一原Brann单场授权。[实施与验证边界](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-pickup-action-2026-11-13/README.md)

## 2026-11-13 清算调度空档离线确认

离线确认run2509首死前清算已由lose aggro以27入队，但该轮先成功奉献52；RD55因chosen=0缺席，接手仍有调度空档。7归档222护卫对照显示RD门槛排除及清算让位也见于成功场，不全算故障。保留RD近战/随机3目标约束；下一变量建议仅HoS当前近身护卫清算54提案，低于RD55/避险。候选待评审、未实施，本轮纯离线，无产品修改/编译/新场次/提交，原入口旧版3/5不变。[完整复盘与候选](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-rd-gap-review-2026-11-13/README.md)

## 2026-11-13 同版重置窗口外单场：Tribunal自然团灭

2026-11-13 重置窗口外复用清算版：realm1/run2509于462.255秒Tribunal自然wipe，5人5死亡；法师409.938秒被三只新护卫1ms内普攻14740击杀。死前嘲讽冷却为0，RD候选outside_melee/current_target、chosen=0、effect_pool=5，首次接手仍有空档；不把本次归因于冷却未好。3次护卫清算均对非坦克，6条USELESS有附近持有样本但缺直接reason时钟。未覆盖Brann离场/后续怪群，旧原入口3/5不变。仅复用同版未编译，八库/35配置/pmon/72输入独立收尾，私有凭据/FIFO已删，单场授权用完无补跑。下一步先离线对照第8波RD门槛/三目标效果池与清算调度，再出单变量候选。[完整证据与边界](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-hor-useful-2026-11-13/brann-after-reset/FINDINGS.md)

清算实时isUseful候选四线程构建和唯一realm1/run2508已收尾：Tribunal零死亡、正常离场，整场900.422秒因五人存活传出后被记wipe；时刻/重置表/源码高度支持12:00英雄本全局重置，终态不计整场策略胜负。3次护卫清算均对非坦克、有伤害和后续转坦克；USELESS支持窗口仍有时钟限制。无补跑，原入口旧批次3/5不变；下一场先检查重置余量、复用二进制并遵循新场次授权。[实测及终态审计](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-hor-useful-2026-11-13/brann-checkpoint/FINDINGS.md)

以下为实现与离线复盘历史，当前授权和进度以上段及交接为准。

当前接手与授权边界见[11-13交接](../../HANDOVER-2026-11-13-HOS.md)。本版原入口五场3/5已收尾；[护卫接手离线对照](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-handoff-review-2026-11-13/README.md)发现44次清算中9次在判定同帧已打坦克且无67485，据此提出[动作实时isUseful守卫](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-handoff-review-2026-11-13/RECOMMENDATION.md)，现已实施、待服务器构建/实战。成功场也有接手反复；realm4首次接触过晚独立保留。[本批次结果](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-original-full-2026-11-13/FINDINGS.md)

最新[稳定性重评](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-stability-design-review-2026-11-12/README.md)调整下一步：先区分检查点与原入口世界状态，再选择接手/治疗补位协同变量；保留已取得定向覆盖的Tribunal避险设计，无编译或新增场次。

后续静态怪群离线复盘已完成，当前动作见[HoS整本记录](../heroic-hos-run/README.md#2026-11-12-run2506后续怪群离线复盘)。两组三只先后接战和非坦克近战泄漏、坦克治疗空档、后置的治疗靠近重复目的地拒绝分开归因；未改Tribunal候选、苦修或权重，未编译/开场。[事实与证据](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-healer-smash-2026-11-12/brann-checkpoint/late-pack-review/README.md)

## 2026-11-12 局部治疗候选run2506：定向覆盖，后续怪群wipe

普通flee和治疗靠近共同校验实际末点/路径的砸击、凝视、治疗LOS与距离；拟12码内触发、14码外落点，最多48条正常路径。紧急凝视优先选交集，无交集保留原凝视安全回落。HoS局部适配和缓存入口，苦修、奉献及既有权重/锁保留。[可评审方案](../../specs/2026-11-12-hos-healer-smash-design.md)

用户已明确评审通过并授权实施，模块9文件完成选择器、两子类、250ms缓存触发和凝视三级偏好。独立复核确认仅继承POSITIONING不足以保留读条让位，故先更新设计并给核心MovePoint透传预计算路径（2文件），治疗靠近继续正常POINT；共享Flee/Reach、LastMovement、施法判定无本轮改动。

两份C++边界测试、四线程配套构建通过，唯一realm1原布莱恩检查点run2506自然运行至901.354秒wipe。普通flee3次/治疗靠近3次全部到点并取得后续实际治疗；5次存在砸击源的末点最近14.270码，牧师未记录59865命中。正常离场对话链已覆盖，后续沿线2137码静态怪群失败，共5人6死亡事件；401.163秒萨满三护卫普攻首死另列，不将局部移动收益外推到全队稳定。

72份输入、35原配置和pmon核验，八库未闭合0、无进程/监听；无第二场，固定整本仍4/5。R7降级、空当前目标实战、POINT速度恢复等仍未覆盖；下一项先离线复盘后续怪群接战规模、治疗LOS和伤害时序，保留候选和原权重/锁。本轮编译/单场授权已用完。[完整实测与证据边界](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-healer-smash-2026-11-12/brann-checkpoint/FINDINGS.md)

## 2026-11-12 牧师移动离线复盘

run2505六次movement_blocked均落在59865基础2秒眩晕窗，4次no_safe_path缺早期分支原因。普通flee48次恢复失败前碰撞均false，10次成功5码请求被裁为0.025–0.871码，仍在233的基础10码砸击范围内。两次凝视启动都到点，不能归因为苦修或flee抢占未完逃离；实际控制aura/位值未采，眩晕按强时序吻合记录。下一项优先HoS局部治疗避砸击落点方案及必要观测，保留奉献、苦修和移动优先级。纯离线，无源码修改、编译或新场次，固定整本仍4/5。[证据与限制](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/brann-checkpoint/priest-movement-review/README.md)

## 2026-11-12 奉献自身范围修复实测run2505

21项C++边界测试/四线程构建及唯一检查点完成。31次真实施放均对齐自身目标，6次发生在旧当前目标近战门槛会拒绝的窗口，选中敌人均有奉献正伤害。护卫227改追坦克时同期有清算之手/普攻，不能证明奉献独立接手。牧师552.744秒先倒，凝视移动阻挡与普通flee失败待复盘；苦修和移动优先级未改。本场无睡眠污染，887.783秒路线看门狗aborted于1861码，3人4死亡事件；正常离场未覆盖，固定整本仍4/5。八库及配置已收尾，无追加场次。[实测与边界](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/brann-checkpoint/FINDINGS.md)

## 2026-11-12 奉献自身范围局部修复候选

只改PaladinActions.h/cpp，以self target和自身实际技能半径内合法敌人替代当前目标贴身条件；保留原施法/接战守卫、正常起手及近战动作分类。苦修、交怪点和移动优先级不变。静态范围/CPP规范/新增行格式通过，21项真实方法C++测试已准备未执行，未编译或启动新场。下一项待明确授权边界测试、四线程构建及一场开盖realm1原布莱恩检查点；固定整本仍4/5。[候选与限制](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-self-2026-11-12/README.md)

## 2026-11-11 奉献/站位实测run2504：机制取证有效，终态环境失效

四线程诊断版单场完成。睡眠前3次冷却/GCD均0、8码内护卫打队友，奉献仍因target_outside_melee拒绝；法师背侧点在坦克不动时也会645ms后转为追击护卫正面。下一项局部修奉献门槛，再评估交怪往返，保留苦修及移动优先级。20:25:26合盖睡眠，事件断档32.289秒，唤醒后532.102秒wipe不能作策略胜负；固定整本仍4/5。八库和配置已收尾，无新增场次。[证据与限制](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-position-2026-11-11/brann-checkpoint/FINDINGS.md)

## 2026-11-11 奉献与动态站位观测候选

run2503交怪选点265ms后，坦克追当前目标移动7.074码；法师致死时虽距坦克3.24码，仍是两只护卫正面的主目标。已补奉献实际拒绝/8码覆盖和选点帧坦克终点/护卫朝向/受害者TRACE。静态检查确认决策体不变，保留苦修与移动优先级；未编译或开新场次，下一项待明确授权四线程构建并跑一场realm1原布莱恩检查点。固定整本仍4/5。[站位复算与候选](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-consecration-position-2026-11-11/README.md)

## 2026-11-11 法师交怪与坦克接手复盘

run2503致死时RD/HoR仍差486/1769ms。两护卫498.680秒已被RD实际命中，但此后直到法师死亡没有坦克正伤害；217首次伤害晚274ms，218直到奉献跳伤才接上。奉献52已入队却USELESS，当前目标近战门槛是首要嫌疑，旧日志还缺实际拒绝分支。下一项补奉献同帧判定与自身8码覆盖，再决定局部修复；保留苦修和移动优先级。本轮仅离线复盘，未改游戏源码、未编译或追加场次，固定整本仍4/5。[事实、推断边界与复算](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-gaze-safe-path-2026-11-11/brann-checkpoint/handoff-review/README.md)

## 2026-11-11 安全路径实测 realm1/run2503

C++边界测试和四线程构建通过。24次实际启动均实测到点，评分与spline末点相符，最小凝视中心间距11.933码，到点后同一凝视承伤0。10次非径向路径包含牧师+45度，≥90度/多凝视并存未覆盖。牧师三次等待均在原安全逃离中，本场未采到苦修阻挡，暂不据此增加抢占。法师在后续交怪点停稳后，265ms内两次作为顺劈主目标共承伤15,229并死亡；最终578.462秒Tribunal自然wipe，共5人5死亡事件，离场未覆盖。八库及32配置恢复，固定整本仍4/5。下一项对齐法师交怪途中转向、坦克嘲讽及接手等待。[完整实测](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-gaze-safe-path-2026-11-11/brann-checkpoint/FINDINGS.md)

## 2026-11-11 凝视安全路径候选

候选仅改HoSActions.cpp：向原12码目标整圈最多16方向寻找正常路径，实际末点至少离所有相关活凝视6码，并检查同层、路径总长和逐段碰撞；同路径派发后核验新spline末点。保留原COMBAT/重复/等待锁，不中断苦修。历史三个危险短点拒绝，7.826/12码有效点保留；CPP规范、增量格式及独立复核通过。C++几何测试已生成但未编译执行，未启动新场次，实际侧向可达性和碰撞容差待验证。下一步待授权四线程构建及realm1原布莱恩单场，固定整本仍4/5。[候选与预声明验收](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-gaze-safe-path-2026-11-11/README.md)

## 2026-11-11 凝视移动实测 realm1/run2502

四线程纯观测版完成唯一原布莱恩检查点。牧师20次动作、119个候选全部配对，实测确认治疗靠近的同级移动锁、苦修期间接受请求但旧spline未启动，以及碰撞校正后仅距凝视3.4码的实际末点。短落点处持续承伤12,273，下一项优先修HoS凝视实际落点和可行侧向出口，有安全路径后再处理引导/抢占，保留正常碰撞与地板。Tribunal零死亡通过，完成后正常离场；全场最终在后续七怪包1,045.186秒自然wipe，共5人7次死亡事件。八库已闭合、32配置恢复，固定整本仍4/5。[完整时序与复算](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-gaze-movement-2026-11-11/brann-checkpoint/FINDINGS.md)

## 2026-11-11 凝视移动观测候选

只读候选已补MoveAway候选、坐标MoveTo各出口、施法/等待/spline，以及实际凝视命中帧TRACE；避免旧detail截断。四函数控制流一致性、双模块CPP规范及新增行格式检查通过。尚未编译和运行，待本轮授权四线程构建及单场realm1原布莱恩检查点，再按实测拒绝、引导阻挡和实际末点决定修复。固定整本仍4/5。[详细范围与采样门槛](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-gaze-movement-2026-11-11/README.md)

## 2026-11-11 牧师凝视、移动锁与苦修复核

run2501离线对齐发现：牧师480.225秒已在凝视中心12.005码外，481.755秒因坦克LOS=false重新靠近，482.715秒返回凝视承伤。483.041秒苦修日志明确停止的是POSITIONING治疗靠近；引导期间凝视闪避报OK但位置不变，四击共5,584。核心PointMovement会因该引导延迟移动，MoveTo接受不能证明spline启动。引导后只移动1.521码，仍在凝视内；凝视动作的确切拒绝原因及实际终点未采，不能将所有FAILED归因移动锁。下一步补齐这些同钟观测，再选择行为修复，暂不做五场回归。本轮无源码、编译及新增场次，固定整本仍4/5。[详细时间轴、源码与复算](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-facing-handoff-2026-11-11/brann-checkpoint/healer-gaze-review/README.md)

## 2026-11-11 朝向候选原布莱恩检查点

realm1/run2501 四线程构建通过。20只不同护卫产生24条接手确认，附近坦克TRACE均有对应实际目标，确认后采到恢复施法。24次移动中20次在3.5秒内观测到存活抵达，法师和萨满顺劈承伤均为0。法师末段两次顺劈因免疫未命中，零承伤也包含保命技能作用。牧师先被13次凝视打18,148，再被冲锋4,240击杀，全队于513.058秒自然团灭。八库已收尾。下一步对齐牧师凝视闪避、移动锁和治疗读条。[逐场复算](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#朝向筛点候选实测-realm1run25012026-11-11)

## 2026-11-11 朝向筛点与接手确认候选

候选已实现。坦克周围八个请求点及导航实际末点均按附近护卫正面筛选。被本次追击的护卫转去治疗或宠物时继续等待，只有实际转向坦克且角色安全停稳才确认接手。静态复算已拒绝 run2500 的四个危险落点，后续构建与实测见上节。[候选与限制](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#护卫朝向筛点与接手确认候选2026-11-11)

## 2026-11-11 顺劈观测检查点

realm1/run2500 仅在 mod-raidtest 增加 42724 观测，四线程构建通过。35 次顺劈、58 个选中目标均有当帧朝向和队友快照，含火元素主目标。法师在移动中承受副目标顺劈 **7,965**，359ms 后已到点仍被直接顺劈 **7,782** 并死亡。萨满在距坦克 4 码的交怪落点两次被以坦克为主目标的顺劈打中。两次取消暴风雪和完成后正常离场均已覆盖，下一步改进落点的朝向判据。最终在后续巨人包自然团灭，1,167.635 秒，八库已收尾。[逐次观测](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#顺劈观测实测-realm1run25002026-11-11)

## 2026-11-10 远程 DPS 交怪检查点

realm1/run2499 七次派发、六次在 3.5 秒内实测到达距落点 1 码以内。萨满二次交护卫 191 时，坦克先命中，护卫再转向并普攻坦克。法师虽在首次移动后到点，仍在两次派发后遭护卫普攻和顺劈击杀。全队于 520.133 秒自然团灭，取消伤害引导与完成后离场仍待覆盖，八库已收尾。[逐只护卫复盘](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#护卫交接实测-realm1run24992026-11-10)

离线复盘确认护卫 178 的顺劈直接选法师，法师当时尚未到第二落点。护卫 177 的致死顺劈只留下伤害和死亡坐标，主目标与朝向缺失。同场另有护卫 179 对坦克施放顺劈、弹到交怪落点上萨满的直接证据。下一步补采施法当帧，区分显式目标和弹射目标，再评估落点。[顺劈复盘](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#护卫顺劈与法师落点复盘2026-11-10)

## 2026-11-10 原入口首次减员

realm1/run2497 坦克与牧师在路线推进、躲凝视期间分开。三只护卫转打牧师，正义防御在 41.73 码报超距。牧师满血进入受击窗口，首笔伤害后约 2.9 秒阵亡，坦克当时仍满血。下一项对照 realm4 在路线 2121 码的自然恢复，核对躲凝视和下一波刷怪时的坦克与治疗间距。[Tribunal 复盘](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#realm1run2497-tribunal-首次减员复盘2026-11-10)

realm1/run2498 实测离场门禁 12 条受节流的暂停日志。原团灭对应波次五人存活，后续法师在距坦克 16.86 码时被护卫击杀，两项嘲讽仍冷却。539.623 秒自然团灭，完成后离场未覆盖，八库已收尾。下一步复盘 Tribunal 后期护卫转打法师前的嘲讽消耗与坦克失控。[检查点证据](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#布莱恩检查点-realm1run24982026-11-10)

run2498 法师仍在引导暴风雪时，冰箱已入队但因引导被拒。[候选依据](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#dps-与治疗向坦克交怪的边界2026-11-10)

## 2026-11-09 H2 入口整本回归

三场进入 Tribunal，三场都通过。E1 九条提前入选均在正义防御冷却中，没有新增实际提前命中样本。realm4 一只护卫在冷却结束后 20ms 首击萨满，下一条坦克判定在首击后 255ms 才通过。整本 3/5，两次团灭发生在 Krystallus。[五场回归](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h2-五场入口整本回归2026-11-09)

## 2026-11-09 H2 移动拒绝与 E1 首击

realm7/run2494 原英雄检查点 485.353 秒零死亡通关。H1 首次靠近成功，七次重试因终点与活跃路线相同被拒，牧师仍从 40.99 码靠到 14.08 码，随后对坦克有效治疗 2,853。E1 护卫 253 在距牧师 7.837 码时被正义防御命中，随即改追坦克，4.539 秒后首次普攻打坦克。首击发生在光环消失且坦克已造成后续伤害之后。下一步在整本回归验证重复性。[实测记录](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h2-移动拒绝与提前嘲讽实测2026-11-09)

## 2026-11-09 H1 重试与 E1 施法复盘

两次靠近重试失败后，牧师持续向坦克靠近，具体拒绝分支待采。H1 中 E1 的五次提前选中均被施法门禁拒绝，三次冷却、两次昏迷。下一场采集移动拒绝及 E1 可施放样本。[复盘](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h1-重试与-e1-施法门禁复盘2026-11-09)

## 2026-11-09 治疗断档 H1 检查点已验证

realm7/run2493 零死亡通关，462.154 秒。H1 新触发派发靠近三次，一次成功，之后牧师对坦克有两笔有效治疗，共 2,671。两次移动拒绝的原因仍未知。此检查点和整本分开记录。[检查点结果](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#h1-检查点结果2026-11-09)

## 2026-11-09 提前接手 E1 检查点未覆盖

realm7/run2492 自然团灭，435.107 秒。所有 511 条候选均未提前入选，验收未完成。坦克先被铁魔像普攻击杀，10 次护卫对非坦克普攻发生在坦克死后。需捕获新分支入选后，再按 31790 命中和首次普攻对象验收。[检查点结果](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#e1-检查点结果2026-11-09)

## 2026-11-09 备选未触发的首击漏接 D4

run2491 检查点 472.541 秒通关。护卫 251、252 距萨满 6.408 码时严格施法通过，效果池两只，`outside_melee` 拦下队友分支，当前目标已受嘲讽，备选未入队。198/199ms 后首击萨满合计 5,975。唯一死亡另为牧师被对坦克的顺劈波及。下一项定向试验护卫即将进入近战时提前接手。[时序](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d4-备选未触发时的首击漏接2026-11-09)

## 2026-11-09 首击前探针 D3

run2490 零死亡通关，472.415 秒。护卫 249、250 距法师 17.771 码、近战门槛 5.000 码，31789 严格通过，既有清算之手备选同 tick 对法师实际施放，命中三只且三只首个普攻都打坦克。原 D2 84ms 未重现。另有一只护卫处于四目标池，已经施放的正义防御只覆盖另三只。[实战结果](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d3-实战结果2026-11-09)

## 2026-11-09 可施法漏接窗口 D2

run2489 自然通关，473.636 秒、零死亡。17 次护卫普攻非坦克，16 次匹配受击者，未确认可施法漏接。护卫 226、227 在还没贴近法师的采样后 84ms 普攻，443ms 后正义防御命中两只。萨满同时承受 9,537 的三护卫窗口有技能冷却证据。下一项查首击前能否通过严格施法判定，另保留嘲讽到期转火。[实战时序](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#d2-可施法漏接窗口复核2026-11-09)

## 2026-11-09 正义防御零冷却拒绝复核

D1 三次均由 `UNIT_STATE_LOST_CONTROL` 门禁挡下，符合铁魔像 Ground Smash 的 2 秒昏迷窗口。首次成功同时嘲讽当前目标 226 和另一只护卫 227。更早一条错误码 47 属于另一次视线失败。下一项核对坦克可行动且技能实际可用时的漏接。[日志与时序](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#正义防御零冷却拒绝复核2026-11-09)

## 2026-11-06 逐次候选诊断 D1

realm7/run2488 原检查点自然通关，502.056 秒、零死亡。三次可对齐的非坦克普攻前，护卫均在候选且为坦克当前目标，正义防御排除当前目标，清算之手仍在冷却。未重现 242 致死场。下一项记录正义防御的具体施法失败返回码，核对已转好时是否有接手机会。[逐次决策与实战](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#逐次候选诊断-d1)

## 2026-11-06 护卫 242 漏接复核

P1 里 242 首击时两嘲讽均在名义冷却。转打法师时正义防御已过基础冷却，但队友距 34.90 码且静态视线断。最终坦克已选中 242、清算之手尚冷却，29ms 后被另一只怪击杀。451.944 秒打萨满是需补观测的窗口，历史快照显示队友距 18.80 码、静态视线通，两技能基础计时已到期。[时间线和探针](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md#242-的候选冷却距离和视线复核)

## 2026-11-06 护卫嘲讽后实际普攻目标

固定 1051c16d 原英雄检查点 realm7/run2487 自然团灭，473.880 秒，前置和两次 Brann 对话完成。32 次对护卫嘲讽命中后，21 次首个记录普攻打坦克，4 次打非坦克，7 次无记录。护卫 216、217 都先打坦克，分别在 4.265、5.641 秒后转打盗贼。4 次护卫击杀有 3 次在对应护卫首次嘲讽前。护卫 197 的 235ms 例外只确认实际受击对象，未采到光环状态。下一项排查未接护卫能否进入坦克候选，以及嘲讽距离、视线和冷却。[逐只护卫记录](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/README.md)

状态：r32 同配置已有 1/5 真实 Brann lifecycle DONE（run745 kill；run746/run748/run750/run751 动态 wipe）；不稳定，不能视为 Tribunal 或 HoS 通关。

- 2026-09-21 diagnostic cycle：隔离 telemetry binary 已以项目 `env/dist` 安装前缀四线程构建完成；受控替换 r32 后已 ready/IDLE，并实际加载 `heroic-hos-tribunal-event-n5`。它只含 tank-assist 诊断。run752/attempt `1788427975` 是一次明确排除 lifecycle 分母的 execution smoke：前置 141.567 秒完成、真实 gossip 0/1 于 163.285/187.472 秒，终态为 436.028 秒动态 wipe、5 deaths、boss_hp_min=100%。诊断二进制日志中 `tribunal-tank-assist` 及 `tribunal-tank-assist-action` 均为 0 行；这场没有复现/覆盖 run751 的空目标接管条件，故既不能在候选集、调度竞争或 LOS 间裁决，也不能把本场 wipe 当策略结果。已受控停掉隔离 server 并确认 r32 恢复为 ready/IDLE。事后源码核查发现 telemetry 使用 `LOG_DEBUG("playerbots", ...)`；默认诊断日志没有该级别输出，因此 0 行反映日志级别不可见而非条件未触发。已仅将隔离 telemetry 的两处实际日志点从 `LOG_DEBUG` 提升为 `LOG_INFO`（头文件无日志点）；`git diff --check` 与隔离 `worldserver -j4` 重建通过。仍无行为变更；已受控替换 r32，隔离 INFO telemetry server ready/IDLE 且已加载 Tribunal scenario。已启动唯一一次、排除 lifecycle 分母的 INFO execution smoke run753/attempt `1788427976`；30 秒时仍 prerequisites/hp_min=100%，但已确认 telemetry 可见且无行为变更：tank-assist 记录 `attackers=3`、`active=true` 后 action 选中 27970/27971、`los=true result=true`。有界 60 秒后，前置 160.191 秒完成、真实 gossip 0/1 于 166.826/191.008 秒到达；telemetry 已累计 247 trigger/12 action 行，并首次出现 4 条 `current=0`，证明可观测空当前目标分支。随后按行号与 phase 定位：动态 gossip 后的 2855–2857 是 `attackers=3,current=0,active=true` 连续两 tick，紧接 `TankAssistAction target=27983,los=true,result=true`，之后 current=27983。该场实际覆盖了空当前目标分支并证明既有 tank-assist 可调度、可选中且 LOS 成功；与 run751 的 23 秒缺口不符，故不支持“恒定的 trigger/action 竞争或 LOS 失败”。`tank_target=0` 是空-current 诊断分支刻意不取该 value 的记录口径，不能读为候选遗漏。run753 已终态为 440.359 秒动态 wipe、5 deaths、boss_hp_min=100%，仍明确排除 lifecycle 分母；共 597 trigger/77 action 行、7 次 positive-attacker empty-current active 记录。该样本的空当前目标 handoff 能立刻选中并 Attack 成功，故完成了诊断目标：run751 的 23.082 秒首伤→接战缺口不是恒定的 `TankAssist` 候选/调度/LOS 管道断路；仍不能从一次成功 handoff 推出为何 run751 偶发长缺口。隔离 server 已停止；r32 已确认 ready/IDLE。原 `mod-playerbots` 工作树仍保留外来 11 文件未提交集合，未将诊断改动带回。只读 DB 关联复核 run751：三 Protector 204/205/206 于 401.045/401.065/402.572 秒死亡；821 在 402.654 秒已 `victim=0` 但 select=206，且 403.660 秒起 engine=1/select=0，吻合既有长缺口起点。为让诊断可同 DB `rel_ms` 对齐，隔离 worktree 增加纯观测锚点：`CombatEventBus` 记录实际 `_attemptStart` 的 `app_ms`，tank-assist 两日志记录同一 `steady_clock - GetApplicationStartTime()` 的 `getMSTime()`；差值可对齐 attempt `rel_ms`（仅毫秒截断）。隔离 `worldserver -j4`/diff-check 通过，run754/attempt `1788427977` 实测输出 anchor `app_ms=44958`，验证 instrumentation 已执行；但它在 300.006 秒前置 clearing timeout 终态（2 roster deaths、hp_min=100%、无 gossip/动态，明确排除 lifecycle），故没有可作 time-aligned handoff 比较的样本。诊断 server 已停，r32 已恢复 ready/IDLE。run754 对 run753 的只读前置对照不产生策略变量：同一 spawn `126746` Lightning Construct (low 8) 在 run753 于 102.124 秒死亡、全员存活并于 160.191 秒完成前置；run754 在该目标先降为 2/5 接敌、随后两名 roster 死亡，重试降为 1/3 接敌并反复 LOS reject，未能清除。该“同 binary”前提随后被审计推翻：run753 在先前诊断 source 上运行；run754–756 的隔离 source 被改指向 clean `mod-raidtest` HEAD，缺少 active r32 module 工作树中 809 行未提交的 script-spawn Tribunal orchestration（Brann 延迟出现、preclear 时 boss absence、follower hold/auto-engage guard 等）。因此 r754–756 的三种前置异常不能归为随机前置暴露、也不能与 run753/r32 作策略或 telemetry 对照。时间观测不改行为；第二次隔离 smoke run755/attempt `1788427978` 也实测输出 anchor `app_ms=33042`，但 204.147 秒以 `pull failed (boss not engaged)` 前置终态（1 roster death、hp_min=100%、无 gossip/动态），明确排除 lifecycle，仍无 handoff 可量。连续两场 time-aligned diagnostics 都被既有前置路径截断（run754 为 300.006 秒 clearing timeout；run755 为末只 low-10 LOS/pull failed），故不得重复相同 smoke 来碰运气，也不得将其归因到 telemetry/Tribunal 行为。诊断 server 已停，r32 已恢复 ready/IDLE。随后对调度层只读排除一个看似可解释的间歇条件：`tank assist` relevance=50，而 `Engine::DoNextAction(minimal=true)` 会跳过 <100 的 trigger/action；但 `PlayerbotAI::AllowActive()` 对 dungeon/raid（以及 in-combat）无条件 true，因此 map-599 的 821 不会因随机 activity throttling 进入 minimal tick。故不能把 run751 23 秒 gap 归因为 low-relevance minimal-mode 饥饿。更关键地，run751 403.660–440.736 秒每秒 state 都是 `in_combat=true, engine=1`：`DoNextAction()` 每次都会先以 `attackers` 非空为唯一条件把 non-combat engine 切回 combat 并 return；没有切换因而可推知这些检查的 `attackers` value 为空。run753 则直接记录正 attackerCount=3 后即时 handoff。静态追踪已将 `AttackersValue` 的可能空化收敛到明确 gate：group member 的 `ThreatenedByMeList` 仅在 member→attacker 小于 `sightDistance` 时加入；随后 `RemoveNonThreating()` 又以 `IsValidTarget(unit, bot)` 过滤，而它强制 **tank→attacker `IsWithinLOSInMap`**。进一步以 core threat-manager 与 run751 event 只读排除前门：`AddThreat` 会把 creature reference 写入 victim 的 `GetThreatenedByMeList`；221 已在425.530 秒伤822，且822在424.957 秒先伤221（因此既有 combat/threat relation，又有组内 tap），821→822约29码、221→822约18码，均低于 sightDistance。故余下合理空化 gate 收敛为**以821为基准的 `CanSeeOrDetect`/`IsWithinLOSInMap`**（后二者均在 `IsValidTarget`）；DB 无该 LOS/visibility 字段，不能判断其时变原因或放宽 LOS。关键修正：LOS 已在 AttackersValue（不是只在 AttackAction）发生，正可解释 engine 不切换。为只观测这个残余 gate，已仅在隔离 `AttackersValue.cpp` 的既有拒绝分支加 map-599/in-combat tank `tribunal-attackers-reject` INFO（同 `app_ms`，entry、`CanSeeOrDetect`、LOS）；它只在 target 已入集合却被 `IsValidTarget` 拒绝时输出，不影响返回/筛选。隔离 diff-check 与 `worldserver -j4` 成功；全树 codestyle 仍只见既有 core 文件告警。该精确观测已作为新变量受控启动一次、明确排除 lifecycle 的 diagnostic：run756/attempt `1788427979`，正常规则/无行为改动，时间 anchor 已实测输出 `app_ms=33493`。run756 未进动态：64.585 秒以 `prerequisite_invalid: boss missing or engaged before clearing completed` 终态（0 roster death、hp_min=100%；Brann low-98 已有 victim/threat），明确排除 lifecycle；因此新 rejection telemetry 无 run751-shaped 输出，也无策略结论。三次新诊断均在不同前置异常处截断，按约定停止 diagnostics、不重试。诊断 server 已停，r32 已恢复 ready/IDLE；保留仅隔离 telemetry。只读 diff 已确认 clean diagnostic harness 漏掉 active r32 的 script-spawn preclear guards，正能解释 run756 的 Brann 过早 engagement；故这三场都不再用作任何 bot 行为判断。只读 provenance 核实 r32 binary 含 active harness 独有的 `script_spawned` reset 与 `could not hold followers before script boss appearance` literals；clean diagnostic binary 不含后者，确认 r32 使用 active module 而非 clean HEAD。为恢复同 harness 且保持 playerbots telemetry 隔离，已只把 isolated core source 的 `modules/mod-raidtest` symlink 改回 active r32 module worktree（不修改其16项外来变更），而 `modules/mod-playerbots` 仍指向 isolated telemetry worktree。首次常规 `worldserver -j4` 未重编译已替换 symlink 后的 raidtest objects（active source时间戳早于旧 objects，binary仍缺 follower-hold literal），故改在**隔离 build artifact**上 `--clean-first -j4` 强制重建；600秒上限时仍在编译且被工具终止，隔离 diagnostic binary 已按 clean-first 移除，未可执行。r32 未受影响且仍ready/IDLE。cycle35续建由19%推进到55%后再到窗口上限；cycle36继续同一隔离 `-j4` build 并在100%成功链接 worldserver（此前仅既有 `PartyMemberValue.h` missing-override warnings）。provenance 已验收：isolated core 的 raidtest symlink=active r32 module、playerbots symlink=isolated telemetry；新 binary 同时含 active harness 的 `script_spawned` reset 与 `could not hold followers before script boss appearance`，及三条 isolated `tribunal-*-` telemetry literals；AttemptRunner/AttackersValue objects和binary时间戳均本次重建，两个 relevant diff-check 通过。随后作了受控 replacement/startup gate：先保存原r32 binary至 `/tmp/wow335-worldserver-r32-before-active-harness-diag-cycle37`，替换诊断binary并由restart脚本停旧server；诊断server未留存进程且启动log为空，故立即复制backup并重启r32。r32 已再次 ready/IDLE。进一步在不替换r32的前提下对diagnostic binary运行 `--dry-run`，它在约12秒、playerbots config加载中以 SIGSEGV(11)/rc=139 终止（末尾仅到 `Playerbots: ListSpellsAct...`）；`--help` 正常(rc=0)，说明不是Mach-O/配置路径无法启动。无 crash report 可供堆栈；诊断binary的startup gate失败，绝不执行Tribunal observation run。cycle38 只读比较发现 isolated playerbots 虽同HEAD，却只带三处base telemetry改动，漏掉 active r32 的8个既有 HoS/ReachTarget paths（51 additions/3 deletions）；这违反“保持r32行为基线”，也可能影响运行一致性，虽无证据称它是config-load SIGSEGV根因。已仅将这8个**既有r32**文件复制到isolated worktree（不触原11 paths），现isolated diff为12 paths=active 11项行为基线加三处observation telemetry，`diff --check`通过。cycle39 以 `-j4` 重编译上述修正，仅重编译8个HoS/ReachTarget关联objects并成功链接。新binary仍含 active follower-hold 与 `tribunal-attackers-reject` literals；受控替换后启动gate通过：PID 87469、playerbots config 14.127秒完成、`ListSpellsAction caches initialized`，world ready，并加载 `heroic-hos-tribunal-event-n5`；FIFO 确认 IDLE。这一次对照表明补齐r32 playerbots行为基线后 SIGSEGV 不再出现；单次修复不能断言精确因果，但已使该binary满足startup gate（仍不将其外推为Tribunal策略结论）。当前server为verified isolated observation binary、正常规则。cycle40已启动唯一一次 active-harness observation-only diagnostic：run757/attempt `1788427980`（`--attempts 1`，明确排除lifecycle分母）。有界60秒后仍在 prerequisites，elapsed=64.383秒、hp_min=100%、无终态；tank-assist INFO已可见（例如attacker=1/current=27971），但也见leader对 Lightning Construct 两条 `could not initiate attack ... no LOS/invalid target`。cycle41 再有界等待60秒后，run757/attempt `1788427980` 仍active，已完成前置179.606秒、recovery3.006秒，真实 script gossip 0/1 于182.612/206.821秒，状态为 observing/elapsed=223.223秒、hp_min=100%。`HoldFollowerAttackTagged` 实际held 4 followers，正验证本次使用active r32 script-spawn harness；但仍不得把active样本当lifecycle。cycle42 又有界60秒后仍 observing（elapsed=383.308秒、hp_min=100%），但本次有效active-harness动态样本再覆盖空-current handoff：app_ms=553608 为 `attackers=3,current=0,active=true`，同毫秒 action 选27983且 `los=true,result=true`；下一tick（521ms后）current=27983。该观测与run753一致、不复现run751长gap，只能再排除**恒定**tank-assist/action/LOS管道故障，不能解释偶发gap。cycle43 有界读到终态：run757/attempt `1788427980` 在479.629秒以动态 wipe结束（5 deaths、boss_hp_min=100%，仍明确排除lifecycle）；已归档完整diagnostic log `/tmp/wow335-worldserver-hos-tribunal-active-harness-diag-cycle39-run757-terminal.log` 并恢复原r32，server ready/IDLE。该场 active-harness telemetry=766 trigger/98 action/55 rejection 行、10次正attacker empty-current active；所有55个已收集且real-threat target的reject都为 `visible=true,los=false`（非visibility），entry包括27972及后期27984/27985。它首次直接实测剩余gate可发生：tank-relative **LOS** 会从 AttackersValue 删除候选；但本binary使用active r32 raidtest而无先前clean-harness的CombatEventBus app_ms anchor，故不能把reject精确对齐run rel_ms、更不能证明它就是run751长gap的实例。与即时handoff并存，结论仅是LOS过滤为已观测的间歇候选空化机制，不能据此放宽LOS。cycle44 的归档行序关联补强但不越界：preclear 的27972 LOS rejects（app_ms274530–281786）均在 `prerequisites_complete` 前；gossip1后出现动态rejections。尤其app_ms=506435 同一world tick先记录三条27983 `visible=true,los=false` reject，随后同tick `attackers=2,current=0,active=true`；action仍可在别的eligible target立即handoff。因active harness未记录attempt-start app_ms，不能将该绝对clock转成精确rel_ms，也不能称该tick为run751的空-Attackers engine gap；但它是直接的时序证据：LOS过滤和tank的空current可在同tick共存，而非纯事后推测。无证据支持绕开/放宽LOS。cycle1静态追踪修正了“不同候选来源”的假设：`TankAssistAction::GetTargetName()` 固定为 `tank target`；`TankTargetValue::Calculate()` 的 smart strategy 调 `TargetValue::FindTarget()`；后者**直接读取 `GuidVector "attackers"`**，再按策略选其一。因此app_ms=506435 action选27984不是绕过AttackersValue，而是27983被LOS剔除、27984仍在同一Attackers vector；这也严格证明该tick `current=0` 不等于空Attackers。`TankAssistTrigger`仅以另一个`attacker count`正值和空current激活，不能替代engine-sync的`attackers`空化证据。run751 403.660–440.736的engine=1推断仍只适用于其独立每秒state证据。cycle2 静态复核缓存时序：`AttackersValue` 构造为 `ObjectGuidListCalculatedValue(..., 1*1000)`；`CalculatedValue::Get()` 最多每1000ms重算、其余读取同一cached vector。`PlayerbotAI::DoNextAction()` 的noncombat→combat engine-sync直接读该vector；`AttackerCountValue::Calculate()`也直接读同一个vector并只作alive/distance计数。因此run757 app_ms=506435 的 `attacker count=2` 与action从attackers选27984是同一非空snapshot，进一步排除“trigger来自另一个候选集”。缓存最多可制造约1秒的陈旧读，不能单独解释run751 403.660–440.736约37秒持续engine=1；要成立只能是每次1000ms刷新持续算空。run751的秒级state采样不足以精确给出每次cache刷新，但与该持续空化解释相容。cycle3 完成 `hasRealThreat`/LOS 静态审计。`RemoveNonThreating`仅会因 map不同、`hasRealThreat`或`IsValidTarget`删候选；前者纯即时四项（in-world、alive、非poly、非friendly），无定时/缓存。run757 rejection telemetry的日志守卫本身要求`hasRealThreat=true`，故那55条绝非该gate。run751的821/822在gap内仍互相造成伤害，至少排除822当时的dead/out-of-world/friendly/poly；但不能由此排除其它候选。`IsValidTarget=IsPossibleTarget && IsWithinLOSInMap`；core LOS每次立即以双方hit-sphere/碰撞高度调用 `Map::isInLineOfSight`，不维护可等待“刷新”的LOS cache。因此持续37秒空化若属LOS，必须是位置/地图几何/phase等持续使即时射线失败，而非旧LOS值滞留。cycle4 只读DB position/spawn复核：run751在403.660、412.687、423.692、427.705、438.735、440.736、441.740秒的821坐标均固定`(929.03,361.04,203.78)`；其余近战小组也近乎固定，只有远端822/824有小幅位移。动态新增spawn原点相对821为Stormcaller210=41.122码、Protector215=42.720码、Custodian221=40.997码（Z差约2.38）；它们随即攻击远端队员，821仍无目标。此确证长gap内tank没有以移动改变LOS几何，但仅记录了敌方spawn位置、没有每秒敌方位置/LOS射线，不能判断其追击后的实际几何或把距离当LOS结论。run757 rejection日志同样只有entry/visible/los而无双方坐标，不能回填。cycle5 已只在 `/tmp/mod-playerbots-tribunal-diag` 的既有 `tribunal-attackers-reject` INFO 行扩展**纯观测**字段：bot/unit XYZ和双方phase mask；仍只在map599、in-combat tank、同map、hasRealThreat且已有target被拒绝时执行，未改变任何筛选/返回/策略。此变量可在未来直接区分几何位置与phase，不再从spawn距离推断；active r32 worktree未触。isolated diff-check通过。cycle6 已以`-j4`增量重建：仅重编译isolated `AttackersValue.cpp`、链接worldserver成功。provenance gate通过：core links仍为active r32 raidtest+isolated playerbots，新binary同时含active follower-hold literal和扩展reject `bot_pos/unit_pos/phase` literal；fresh object/binary时间戳与两relevant diff-check均通过。r32仍IDLE，尚未替换/启动/运行。cycle7 受控startup gate通过：r32 binary已先保存 `/tmp/wow335-worldserver-r32-before-geometry-phase-diag-cycle7`，替换后旧PID9884正常退出，isolated PID19220以RelWithDebInfo ready；playerbots config=13.902秒、`ListSpellsAction caches initialized`，Tribunal scenario已加载且FIFO=IDLE。当前运行的是verified geometry/phase observation binary、无行为变更。cycle8 已启动唯一 geometry/phase observation：run758/attempt `1788427981`（`--attempts 1`，明确排除lifecycle）。有界60秒后仍prerequisites，elapsed=59.343秒、hp_min=100%、无终态；INFO tank-assist正常可见，但尚无rejection geometry记录可分析。cycle9 有界60秒后run758仍active，已进动态：scripted gossip1=211.298秒，observing elapsed=232.814秒、hp_min=100%。前置达到真实gossip，故geometry/phase telemetry具备有效动态采集条件，但本场仍排除lifecycle且不得由active样本预判。cycle10 再有界60秒后仍 observing（elapsed=393.362秒、hp_min=100%）。本窗tank-assist稳定以27983为current/tank target并多次`los=true,result=true`；末一条`result=false`发生在current=target=27983且attacker=1，符合AttackAction已攻击同target的拒绝路径，不能当LOS或候选结论。cycle11 终态：run758/attempt `1788427981`=479.307秒动态wipe、5 deaths、boss_hp_min=100%，明确排除lifecycle；完整log归档 `/tmp/wow335-worldserver-hos-tribunal-geometry-phase-diag-cycle7-run758-terminal.log`，r32 backup已恢复ready/IDLE。新变量得到40条reject：38×27983（app_ms395753–571923）与2×27984；**全数 `visible=true,los=false,phase=1:1`**。27983在reject期间三维距离从82.54降至32.22码仍LOS false（27984=61.12），故直接排除phase mismatch，也证明并非仅超距；实际map碰撞/几何射线可在同phase、近至32码时持续阻止tank候选。这是run758的直接机制证据，但没有run751的同tick坐标，不能声称同一几何实例或据此放宽LOS。诊断预算已用完。cycle12 静态审计现有移动路径：generic `ReachTargetAction`只以`current target`为移动目标；run751的问题恰是Attackers空→current target空，故它不会触发。`possible targets no los`则在100码内收集可见、有效但不要求map LOS的敌人，足以发现被AttackersValue删掉的27983/4/5；但直接复用generic reach会缺少本场景的group安全约束。下一步唯一候选是**map599 tank LOS-reacquire**正常移动：仅当in-combat、Attackers空、current空，且27983/4/5正攻击存活同组成员时，从`possible targets no los`取最近者；再额外要求该敌人距存活治疗≤heal range，才以PathGenerator/`ReachCombatTo`靠至正常combat距离（不Attack、不改target优先级、不放宽LOS）。该条件把run751的“tank离开近战组、敌在治疗侧”变为向队伍回接，避免run489式远点追怪。cycle13 注册/安全审计通过实施门槛：`ApplyInstanceStrategies(599)` 将`wotlk-hos`同时加进combat与non-combat engines，故可覆盖run751 engine=1；HoS action/trigger contexts与`InitTriggers`已有直接接入模式。恢复node将用`ACTION_RAID+5`（65），低于既有Searing Gaze `ACTION_EMERGENCY+10`（100），不抢紧急避险。`ReachCombatTo`已有same-map/`CanMove`/PathGenerator与normal|incomplete|shortcut路径早退；新action仍须显式拒绝`stay`，并在trigger/action双层检查tank、combat、empty attackers/current、存活同组victim、存活healer范围和Tribunal三entry，避免`possible targets no los`把未参战敌带入。cycle14 已实施唯一变量于active r32 HoS集合（7 paths）：`TribunalLosReacquireTrigger/Action`双层复用同一严格target finder；只在tank/in-combat/not-stay/Attackers空/current空、27983/4/5攻击存活同组成员且该敌距存活治疗≤heal range时，从`possible targets no los`选最近者并`ReachCombatTo`，不Attack、不设置target、不改优先级/LOS。contexts注册且strategy以`ACTION_RAID+5`接入。`MTHREADS=4` worldserver build成功（重编HoS contexts/strategy/actions/triggers并链接）；`diff --check`通过。cycle15 r34 los-reacquire binary 已受控restart：旧r32 PID40704正常退出，新PID63841 ready，playerbots config=11.889秒、`ListSpellsAction caches initialized`，Tribunal scenario加载且FIFO=IDLE。当前server为唯一行为变量r34；原r32 rollback binary仍保存 `/tmp/wow335-worldserver-r32-before-geometry-phase-diag-cycle7`。cycle16 已启动唯一r34 execution smoke：run759/attempt `1788427982`（`--attempts 1`，明确排除lifecycle）。有界60秒仍prerequisites，elapsed=59.354秒、hp_min=100%、无终态；仅见既有前置`4/5 engaged`后party approach retry，尚不满足动态LOS-reacquire验收条件，也不能从前置读出变量效果。cycle17 有界60秒后run759仍active且进动态，observing elapsed=224.206秒、hp_min=100%；前置已越过，具备r34 execution验收条件，但当前无逐trigger日志，不从active状态猜测变量是否触发。cycle19终态：r34 run759/attempt`1788427982`=525.633秒 kill、0 deaths；但预声明execution smoke，明确排除lifecycle，不改r32 1/5。log归档`/tmp/wow335-worldserver-hos-tribunal-r34-los-reacquire-cycle15-run759-terminal.log`，r32已恢复ready/IDLE。DB唯一强候选窗：391.766秒821 combat/engine1/current0/victim0/moving=false，392.767变moving=true，393.767已combat engine/melee选214；214/215=392.621生成，215=393.626伤821，tank(948.78,377.88)→(956.38,377.44)。新action是唯一no-current状态调用ReachCombatTo的HoS node且静态不Attack/target/LOS bypass；但DB不记214在392–393的victim或action dispatch，default follow也可移动，故仅称与触发一致、不能验收strict finder实际触发；0死kill不归因。cycle20 已在active r34 action增加唯一INFO dispatch telemetry：仅finder成功时，在既有`ReachCombatTo`之后记录app_ms、target entry、victim low、最近存活治疗距离、调用前双方XYZ及`moved`返回；不影响target finder、动作、返回或LOS。`MTHREADS=4`仅重编HoSActions并成功链接，diff-check通过。cycle21 literal/provenance复核后受控restart通过：旧r32 PID85103正常退出，新r34 telemetry PID96282 ready，`ListSpellsAction caches initialized`、Tribunal scenario加载且FIFO=IDLE。当前server为r34+dispatch INFO，原r32 rollback仍`/tmp/wow335-worldserver-r32-before-geometry-phase-diag-cycle7`。cycle21 已启动唯一排除lifecycle的dispatch smoke：run760/attempt`1788427983`，`--attempts 1`。10秒status为ATTEMPT_RUNNING/prerequisites、9.338秒、hp_min=100%，仍是正常4/5 pull approach retry；不得从此前置状态读telemetry或效果。cycle22 有界60秒后run760仍active：观察阶段169.566秒、hp_min=100%；前置recovery_complete=27.185秒、真实gossip0=167.978秒，且`HoldFollowerAttackTagged`实际held4，验证active harness。刚进动态，尚无dispatch INFO/效果结论；本场仍排除lifecycle。cycle23 再有界60秒后run760仍observing=325.823秒、hp_min=100%；真实gossip1=192.193秒。当前完整server log的`tribunal-los-reacquire`为0行，故截至本动态时点strict finder/action均未实际dispatch（不是日志级别不可见：已验binary literal且INFO）；不能将无行误称变量失败或成功。本场仍排除lifecycle。cycle24终态：run760/attempt`1788427983`=470.622秒动态wipe、5 deaths、boss_hp_min=100%，AttemptObserver与Orchestrator/IDLE相互确认；明确排除lifecycle，不改r32 1/5。完整日志归档`/tmp/wow335-worldserver-hos-tribunal-r34-dispatch-telemetry-cycle21-run760-terminal.log`；全场`tribunal-los-reacquire`仍为**0行**，故严格finder/action未发生，run759的391–394秒移动不能归因r34，run760 wipe也不能评价它。已复制rollback并受控重启r32（PID20931 ready/IDLE）。r34候选保留在source仅供后续有新证据的受控验证；不得计入lifecycle或称已验收。

## 固定口径

- Heroic、normal5-v1、5 人、`AiPlayerbot.BotCheats = ""`、`GearProfile=none`。
- 不改装备、cheat、难度或副本脚本；不用 fixture 删除单位。
- `mod-raidtest` 仅处理前置清怪、真实 gossip、观察与正常团队 skull 标记；不调用 `DoAction`、`SetBossState`、强制攻击、设目标或修改仇恨。
- 场景 `heroic-hos-tribunal-event-n5`：Brann 28070，前置为 126738、126739、126744、126746、126749、126750；事件状态 `4:3,2:3`，Brann 跟随开启，超时 900 秒。动态观察/团队 skull 条目为 27983、27984、27985、28265、30898。
- **新时间预算基线**：`PrerequisiteTimeoutSeconds=300`。这只扩展 harness 对六段正常前置清怪的观察窗口（原默认 180 秒会在最后一只已接敌时截断），不改任何游戏规则；与旧 180 秒前置结果分账。

## 非统计历史

- **run714**：17.395 秒曾被误记为 kill，Brann 实际死亡；护送 NPC 死亡优先判 wipe 后已修，永不计样本。
- **run720**：12 个前置 spawn 一次性清除，180 秒 `prerequisite_failed: clearing timeout`、零死亡；证明这不是可用的单段前置边界。
- **run721**：6-spawn 边界下 382.979 秒、2 death，但 tick 从死亡/换图 bot 临时取 instance script 而报 `missing instance script`；是框架伪中止，不计。
- **run725**：稳定绑定版首次复跑仍在 180.007 秒前置超时、零死亡，未开始事件。126750 已实际参战；原因是框架把治疗 bot 正常以坦克为当前目标误判为“没有拉到该怪”。
- **run727**：改为只验证正常战斗参与后，仍在 180.000 秒前置超时、零死亡，未开始事件。前五个前置死亡，126750 已在 160.741–178.490 秒持续攻击坦克，但没有死亡事件；这不是 instance-script 或 gossip 失败，也不能计入动态波次样本。

## 稳定 instance binding 与前置参与判据

- 事件型场景在 `BossPosition` 确认全员已进入 map 599 后，捕获该 `InstanceMap` 的 `InstanceScript*`；attempt 开始时清空，事件 tick 不再从任一 bot 的当前地图重取。若起始捕获失败，明确中止为 `scripted_event_failed: instance script unavailable at event start`。
- run725 的前置假失败另修为：只验证每个存活成员已正常 `IsInCombat()`，不再要求每人的当前攻击目标都是该前置怪。这样仍能拒绝 run661 型“只有坦克进战”，但不会把正常治疗目标当成未参与；不改变 bot 的目标、技能、移动或仇恨。
- 上述两项均已四线程增量构建，r10 worldserver 运行该二进制。全仓 codestyle 仍因既有 core 文件非零；本次文件未出现在诊断，且 `git diff --check` 通过。

## 首个有效 lifecycle 样本：run726 / attempt 1

- **447.981 秒 wipe、5 deaths、Brann 存活**；这是正常规则的实际战斗失败，不是 gossip、instance script 或完成状态的伪中止，不能计 kill。
- 前置六只全死，最后一只 126750 于 **139.932 秒**死亡；恢复完成于 **162.482 秒**。
- 真实 gossip phase 0 于 **162.483 秒**记录；阶段 `4:3` 已观察到，随后真实 gossip phase 1 于 **186.710 秒**记录。`2:3` / DONE 未到达。
- 动态伤害来源包括 Dark Rune Protector 27983、Stormcaller 27984、Iron Golem Custodian 27985、Searing Gaze 28265、Kaddrak 30898；另有 Dark Matter Target 28237。死亡记录只有 death snapshot，尚不能将每名玩家死亡严格归到单一动态来源。
- 因此当前瓶颈是实际动态波次战斗。skull 标记本身不能证明策略有效。

## 300 秒前置预算复验：run728 / attempts 1–3

- seq1：**441.512 秒 wipe、5 deaths**；六只前置 129.159 秒完成，真实 gossip 0/1 分别为 148.196 / 172.399 秒，Brann 无死亡。动态来源 27983、27984、27985、28237、28265、30898 均有伤害事件。
- seq2：147.509 秒、1 death，`prerequisite_failed: roster casualty before boss pull`；未启动事件，不混入动态样本。
- seq3：**517.172 秒 wipe、5 deaths**；六只前置 176.615 秒完成，真实 gossip 0/1 为 196.067 / 220.267 秒，Brann 无死亡。相同六类动态来源均参战。
- 因而新时间预算下 **2/3** 场通过前置并到达两次真实 gossip；两场有效 lifecycle 都在动态阶段 5 人团灭，且没有 instance-script 伪中止。它支持“当前瓶颈是实际动态战斗”，但 2 个样本仍不足以量化策略效果或完成率。

## playerbot 策略审计（只读）

`WotlkDungeonHoSStrategy` 只给 Krystallus 注册 Ground Slam → Shatter Spread，并给 Sjonnir 注册 Lightning Ring；
Tribunal 段落仅有注释，明确提到英雄难度或许需要 focus targeting、以及 DPS 可能在坦克建立仇恨前冲入，**没有**
Tribunal trigger、action 或 multiplier。故 run726 不能归因到某个现有 Tribunal 动作，也不能以 mod-raidtest 补偿。
下一轮先以现有事件/伤害数据量化动态目标、坦克接手和 Searing Gaze；只有有可复现的 playerbot 决策缺口，才考虑在
mod-playerbots 中提出单变量策略。

## 动态波次只读量化（run726/728 seq1/seq3 三场有效 wipe）

### 死亡窗口

以每条玩家 death snapshot 前 12 秒、同一 target 的动态 damage 为窗口。18 条 snapshot 中 **13 条**有
Searing Gaze 28265 伤害；它是重复出现的高风险来源，但不能单凭窗口把任何死亡归为单一技能。

- run726 的 820 在 423.226 秒死亡前，28265 为 19,332（另有 Kaddrak 2,324）；819 在 435.883 秒死亡前，
  28265 为 11,961、Protector 为 10,984。
- run728/seq1 的 820 首死窗口为 28,184 动态伤害（Gaze 11,640、Dark Matter Target 4,651、Stormcaller
  4,235、Protector 5,334）；坦克 816 死亡窗口为 31,211（Protector 14,241、Gaze 12,848）。
- run728/seq3 的坦克 816 于 498.448 秒死亡前承受 39,945（Stormcaller 10,101、Custodian 16,580、
  Protector 8,808、Gaze 3,323）；不是只由 Gaze 造成。

### 坦克接手

坦克每秒采样中，有目标且目标 entry 为 Protector/Stormcaller/Custodian 的比例分别是：

| attempt | Protector | Stormcaller | Custodian | 无动态目标 |
|---|---:|---:|---:|---:|
| run726/1 | 107/285 | 40/285 | 6/285 | 132/285 |
| run728/1 | 108/293 | 41/293 | 9/293 | 135/293 |
| run728/3 | 110/316 | 46/316 | 12/316 | 148/316 |

坦克确实接手动态单位，且 Protector 是其最常见目标；并非“坦克从不接怪”。按三场总动态承伤，Protector 的
约 53% 与 Stormcaller 的约 64% 落在坦克，Custodian 约 46%。但约 47% 的采样没有动态 target，且非坦克仍吃到
大量 Protector/Custodian 承伤，故现有数据不支持“只加一个强制集火/嘲讽”这种结论。

### Searing Gaze

28265 都是 Brann（28070）召唤的 spawnId=0 单位；三场合计对队伍造成 **231,367** 伤害。仅约 21,011（9%）
落在坦克，主要持续打向非坦克：例如 run726 中 819/820 分别 45,579/39,533；run728/seq3 中 817/820 分别
37,382/30,959。其伤害以约 0.5 秒 tick 连续出现；例如 run728/seq3 的 817 有 30 tick、37,382 伤害。
因此 Gaze 是独立于坦克接手的远程压力，当前尚无数据证明 bot 是否识别/规避它。

### 决策日志诊断：run729（临时 `LogInGroupOnly=0`）

- run729 是 **442.496 秒、5 death 的动态 wipe**；前置 161.059 秒完成、真实 gossip 0/1 为
  164.116 / 189.337 秒。采样结束后已将 `LogInGroupOnly` 恢复为 `1`，并以 r13 重启。
- `Playerbots.log` 中没有 `Searing Gaze` 或 `28265` 的 trigger/action；结合 HoS 策略无 Tribunal
  trigger/action，说明当前没有已登记的 Gaze 专用决策链。此处只是“不存在命名链”的证据，尚未证明何种规避动作可行。
- 动态段从首个 Protector 日志起，远程三人共有 401 次 `combat formation move` 的 PREREQ/FAILED 记录。
  **不能把 FAILED 读成移动失败**：基类 `CombatFormationMoveAction::Execute()` 即使调用 `FleePosition()`，最后也
  固定 `return false`，日志的结果码不能证明是否实际移动。仅有一次普通 `flee` 成功，亦不是 Gaze 专用响应。
- 因此下一轮不能根据这些 FAILED 行修改 multiplier 或宣称“队形移动坏了”。

### 位置与核心机制复核（run729，纯只读）

核心的 `DoAbedneumSearingGaze()` 每 15 秒在随机玩家**当前坐标**召唤存活 10 秒的 28265 trigger；所以这是
可通过离开初始落点减伤的地面威胁，而非应该由坦克接手或可被击杀的目标。run729 在第二次 gossip 后 216.510 秒
首次出现 Gaze（正合 phase 3 开始后 16 秒），全团于事件第 253.155 秒灭团，距离正常的 300 秒结束仅 **46.845 秒**。

- 816 在其 24.503 秒 Gaze 伤害窗口内只有一次 1.7 码位移，随后 433.909 秒死亡；820 在其 6.499 秒窗口内
  零位移，442.492 秒死亡。
- 818 在 24.503 秒窗口内累积移动 20.7 码，却仍承受 34,920 Gaze 伤害；现有每秒位置采样不记录每个
  28265 trigger 的精确落点，不能把它解释为“已逃离仍无效”。

这把优先级从笼统的“Gaze 可能很危险”收窄为：先补**只读**的 trigger 坐标/每 tick 距离关联，再验证一个
Gaze 位置规避动作是否足以让团队撑完最后约 47 秒。

### trigger 坐标诊断：run730（新只读 probe）

授权编译的 `mod-raidtest` probe 仅在 28265 `OnCreatureAddWorld` 写入生成坐标，并在其伤害 tick 写入
trigger—玩家距离、玩家坐标及移动状态；不读取或驱动 playerbot 决策。run730 为 **426.738 秒、5 death 的 wipe**，
前置 147.708 秒完成、gossip 150.870/175.070 秒；首个 Gaze 为事件第 216.027 秒，仍是 phase 3 的预期时点。

| trigger 生成（相对 attempt） | 受击玩家 | tick 时距离 / 移动 | 结论 |
|---|---|---|---|
| 391.097s @ `(926.16,360.46)` | 820、816 | 820 = 0.00 码且未移动；816 = 2.29 码且未移动 | 二人留在伤害半径内 |
| 406.100s @ `(916.55,352.78)` | 819 | 0.00 码且未移动 | 819 于 411.102s 被该 trigger 击杀 |
| 421.093s @ `(940.88,383.35)` | 818 | 0.00 码且未移动 | 818 于 425.388s 死亡 |

820 于 426.733s 在首个 trigger 原坐标死亡；816 于 423.174s、817 于 424.731s 相继死亡。这个样本已证实
至少四名受击者没有执行离开 Gaze 落点的动作，且 28265 的 tick 在距离 0–2.29 码时持续命中。

### 单变量实现与首轮验证状态

经授权，`mod-playerbots` HoS 策略新增 `tribunal searing gaze` trigger：仅在 combat 中、5 码内有 28265
时，以 `ACTION_EMERGENCY + 10` 运行 `tribunal flee searing gaze`，用既有 `MoveAway()` 离开至 12 码。
它不改目标、仇恨或任何游戏规则；已用四线程构建并安装。

r15 的首轮验证未产生有效 Tribunal 样本：run731 在前置阶段出现团队被带离目标、持续 `los=false` 的既有
`pull_rejected`，未落 attempt 终态；随后 run732 是 `aborted`（0ms）。二者均未到 gossip / Gaze，不能用于评价
该策略，也不能记入 Tribunal 战斗统计。

r16 的干净重跑 run733 则为有效样本：**493.296s / 5 deaths wipe**，前置 185.138s、gossip 199.011/223.232s；
事件持续 270.050 秒，距 300 秒正常结束约 **29.950 秒**。四个 Gaze trigger 共只产生 14 个伤害 tick、14,419
伤害（11 个非零）：820 首轮两 tick 后移出；819 第二、三轮分别在 4/3 tick 后开始移动并停止继续受击。
相较无规避 probe 的 run730（49 tick / 54,987 伤害，三轮即团灭），这是动作触发且离点后停止 Gaze tick 的
直接证据；但 816/818 仍于 477.641/478.254s 死亡，最终团队未撑住，**单场不构成完成或稳定性结论**。

### run733 余下 30 秒的只读归因

Gaze 已不再是首死主因：816（坦克）于 477.641s 首死，死前 12 秒为 Protector 8,518、Custodian
2,806、Kaddrak 588，另有 7,944 治疗；818 于 478.254s 紧随死亡，窗口为 Protector 12,225、Custodian
7,308，**零治疗**。末段 820 / 817 / 819 的窗口也以 Custodian / Protector / Kaddrak 为主（820 首次
6,715 Custodian；817 13,300 Custodian；819 15,179 Protector），仅 817 有一笔 1,396 Gaze。

坦克并非完全漏接：全动态段 816 承受 Protector 115,742（总 Protector 198,444 的约 58%）、Stormcaller
40,704（约 69%）、Custodian 11,048（约 21%）。其末段每秒采样仍在 Protector / Stormcaller / Custodian
间切换，故证据不足以支持“强制嘲讽”或第二个 target multiplier。当前最具体的剩余缺口是**坦克首死后的
治疗覆盖与多种动态怪叠压**；818 的零治疗是单场观察，不能直接归因为治疗 AI 缺陷。

追加同基线 run734 也完整进入事件但于 **445.773s / 5 deaths** wipe（gossip 195.290s，事件仅撑
250.483 秒）。Gaze 仍只有 **6 tick / 6,467** 伤害，受击 816/817/819 的首 tick 均 `moving=true`，再次确认
规避在触发；但 817 已在事件第 227.707 秒死亡、早于最终阶段。两场改动后样本都显示 Gaze 压力已显著下降，
但都未跨过 300 秒，故当前只能把 Gaze 修复视为**已验证的必要改善**，不是充分通关条件。

### 两场 Gaze 修复后首死比较（纯只读）

| run | 首死（相对 attempt） | 首个 Gaze 后 | 首死前 12 秒承伤 | 治疗 |
|---|---:|---:|---|---:|
| 733 | 816 tank @ 477.641s | 38.393s | Protector 8,518；Custodian 2,806；Kaddrak 588 | 1 次 / 7,944 |
| 734 | 817 DPS @ 422.997s | 11.694s | Protector 16,959；Stormcaller 4,330；Gaze 2,792；Kaddrak 541 | 3 次 / 3,015 |

两场首死都以 Protector 为最大来源；run734 DPS 的 Protector burst 更高而治疗更低。整体 Protector 承伤中坦克
仍占 58%（run733）/55%（run734），Stormcaller 也占 69%/75%，所以这不是“坦克从不接怪”的证据；同样，两例
不足以归因治疗 AI。已能排除 Gaze 为这两场首死主因，当前阻断收窄为有明显随机性的多 add burst / 治疗吞吐交互。

第三个完整样本 run735 同样为 **434.971s / 5 deaths wipe**（gossip 186.404s；事件 248.567s），Gaze
仍仅 6 tick / 7,743；首死再次是坦克 816（事件第 233.314s），死前 12 秒为 Protector 10,677、Stormcaller
4,944，Gaze 484。至此 Gaze 修复后 3 个完整样本均为 0/3 DONE，事件时长 270.050 / 250.483 / 248.567 秒，
且首死 2/3 为坦克、3/3 的首死最大来源均为 Protector。**Gaze 缺口已稳定改善，剩余阻断已重复指向动态 add
压力；但尚未证明是坦克决策、仇恨、DPS 击杀速度或治疗选择中的哪一项。**

临时全量决策日志诊断 run736 未产生动态样本：前置第 3 个 spawn 时 818 死亡，300 秒以
`prerequisite_failed: clearing timeout` abort，未到 gossip / Gaze。诊断设置已恢复 `LogInGroupOnly=1`；该场
不用于战斗归因，也不能评价坦克 / 治疗动作。r18 首次启动未保持进程，已以 r18b 重启并恢复服务。

run738 取得了有效全量日志（428.960s / 5-death dynamic wipe），并出现关键拒绝：坦克已反复 `tank assist - OK`，
但对 Protector 的 `reach melee` 被 `reach-leash` 拒绝（治疗锚 817 到 Protector 39.3 码，heal leash 38.5，
坦克本身距目标仅 17.7）。静态审计确认这是 `ReachTargetAction` 对全部 combat enemy chase（含坦克）的共享
护栏：坦克锚定最近存活治疗，目标超治疗范围即拒绝；其原始目的正是防止坦克离队去 100 码外刷新点。Tribunal
这一例仅超 0.8 码、目标已在坦克接近范围，故该共享安全规则在动态波次边界可能错误阻断接手；但单例不足以直接
关闭或放宽全局 leash，必须做 Tribunal 特异、保留远距离保护的设计和回归。

## 最新决策：Custodian DPS 优先级回退

run740 lifecycle 证明 Custodian 0/2 击杀；新增 DPS Custodian 动作后，run741 为 0/1、修正为仅 DPS 后 run743 为 0/2，
且 Protector 击杀数从 24/27 降至 22/27。run742 全量日志确认动作虽多次触发/部分 OK，却曾错误包含治疗者；修正后仍无
Custodian 击杀。该单变量未改善，必须回退，不混入 Gaze/窄 leash 的已验证改善。run740 的有界只读导出进一步显示动态 add 玩家伤害为 Protector 740,413（82.1%）、Stormcaller 142,454（15.8%）、Custodian 18,867（2.1%）；三名主 DPS（818/819/820）均以 Protector 为最大目标，故不能把 Custodian 0 击杀简单归为“DPS 碎片化/未集火”。下一变量尚无证据，不自动扩大目标优先级。lifecycle cadence 复核：Protector 每 23.5 秒固定三只、Stormcaller 每 32 秒固定两只、Custodian 每 32 秒一只；run740 的峰值正是最后一波生成时 11 存活（6/3/2）。此前 Protector 平均死亡 15.1 秒、Stormcaller 17.0 秒，均小于下一波同类刷新间隔；因此 11 add 不是长期稳定清怪速度不足造成的渐进积压，而是团灭临界期前一波已无法完成清理的崩溃后果。不能据此再加全局 DPS 集火变量。run740 的崩溃转折发生在 426.813 秒坦克首死：此前 12 秒承伤 Protector 14,302、Stormcaller 11,703、Custodian 7,139、Kaddrak 502（共 33,646）；随后 healer 817 于 433.904 秒死亡、其余 DPS 连锁死亡。该 event schema 没有 `heal` 事件（全 attempt event_type 仅 spell/damage/death/boss_hp/combat/state），不能从该表推断“零治疗”或提出治疗改动；下一步须用已授权的全量 playerbot 决策日志，将 817 的治疗 action 与这 12 秒窗口对齐。r31/run744 以临时 `LogInGroupOnly=0` 启动后卡在前置 Lightning Construct：leader 重复 `could not initiate attack ... invalid target`，未进事件；但随后原始 `pull_rejected` 记录证实目标 27972 `valid=true alive=true`，实际是 63.75 码、`los=false` 的瞬时接近/视线失败，不是 stale GUID。已正常 `raidtest stop` 作废，并在 r32 恢复 `LogInGroupOnly=1`。不得将该场用于治疗归因。

## run745：r32 回退版首个真实完成（单场，不足以验收）

- r32 当前运行配置已恢复 `AiPlayerbot.LogInGroupOnly=1`；run745/seq1 是 `heroic-hos-tribunal-event-n5` 的一次正常规则完成：**491.468 秒、result=kill、5 人零死亡**。日志中的 event-bus `death=6` 是登记事件总数，不能误作玩家死亡；runner 的明确结果为 `deaths=0`。
- 六只前置在 148.515 秒完成，恢复完成于 150.241 秒；真实 Brann gossip phase 0/1 分别在 150.241 / 174.447 秒；`AttemptObserver` 随后确认 `EventCompletionBossState=2` 达到 DONE。run 在 491.468 秒收尾（动态事件约 317 秒），Brann 未触发 escort-failure，非 fixture、Heroic / normal5-v1 / `BotCheats=""` 均未变。
- 这闭合了此前只到 `4:3`、`2:3` 而动态团灭的 lifecycle 缺口，但 n=1 不证明当前 Gaze 离点/窄 leash 策略的充分性，也不与 run733–735 的 0/3 动态 wipe 合并成率。证据日志：`/tmp/wow335-worldserver-hos-tribunal-r32-restore.log`，持久阶段/结果数字已在本记录中保存。

## run746：同 r32 基线复验为真实动态 wipe

- run746/seq1 已终态：**522.820 秒 wipe、5 名玩家死亡**（runner `death_names` = 五名 roster bot），不是运行中 `aborted/0` 占位或前置 abort。六个前置于 200.359 秒完成，真实 gossip 0/1 于 200.360/224.548 秒到达；之后进入 observing，故这是一条有效动态阶段失败样本。
- 前置第 4 至第 6 只 Lightning Construct 曾反复 `los=false`，但最后仍正常清完；它只把前置延长至 200 秒，不能当作本次 wipe 的死因或把此场剔出 lifecycle 分母。动态段约 298.272 秒后以全灭结束，未见 DONE/escort failure。
- 所以 r32 的同口径复验目前为 **1/3 DONE（run745 零死亡完成；run746/run748 全灭）**。run748/seq1 是同一基线的第二个有效动态失败：前置 146.608 秒完成，gossip 0/1 于 146.609/170.909 秒到达，**463.049 秒 wipe、5 名 roster 玩家死亡**；它不受 run747 前置减员的影响。run748 动态玩家承伤以 Protector 27983 的 279,191 为首（Stormcaller 67,192、Custodian 70,193、Gaze 10,082）；首个可见 roster 阵亡状态为 818 @ 433.460 秒，后续 820 @ 442.492、治疗 817 @ 448.511、坦克 816 @ 450.513，符合级联而非 Gaze 主导的形态。
- 818 首死窗口 `[421.460,435.960]`：Custodian 13,592 + Protector 4,494 + Stormcaller 1,397 + Kaddrak 609。818 从 10,689 降至 4,361（431.450 秒）后，于 433.460 秒死亡；治疗 817 曾三次落在 818（2,849 / 2,849 / 2,849，最后一次 430.384 秒），而 430.981–432.642 的后续多次施法全落在同时低血的坦克 816。此处是**有限窗口的目标竞争事实，不是治疗 AI 缺陷归因**：817 在同窗自身满血、法力约 2.5–4.5k/20k，且坦克也在 8.5–14.7k/24.4k。cycle 14 对照成功 run745 最后 15 秒显示该 healer 的低血取舍并非失败场独有：817 只有 154–715/16,708 法力，仍先治疗低血 819、继而治疗坦克 816；818 始终至少 16,089/16,644，且该窗全团仅受 11,351 可计伤害。两窗敌方压力显著不等，故不能由其不同目标顺序归因或改治疗优先级。cycle 15 以 gossip 对齐 250.551–265.051 秒事件年龄后，run745 的 roster 承伤为 Custodian 9,173、Stormcaller 3,748、Kaddrak 2,505；两个 Protector（GUID 230/231）已于 425.050/426.013 秒死亡，下一组三只到 437.953 秒才生成。run748 同年龄承伤为 Custodian 26,426、Protector 12,856、Stormcaller 7,412、Kaddrak 3,519、Gaze 1,396；一个 Protector 已于 421.790 秒死亡，但 GUID 227/228 至少存活至 428.897/431.561 秒。期间坦克 816 连续选中 Stormcaller 232/233，至 431.450 秒才选 Protector 228，发生在 818 已死亡之后。该次序与额外 Protector 压力有关联，是可复核的**目标选择假说**。cycle 16 的 run746 首死前窗口也复现 Protector 逗留与压力：三只 Protector 236–238 于 464.554 秒生成；坦克 816 在 467.871–471.882 秒确实短暂选它们，但 472.882–478.890 秒又连续选 Stormcaller 243，而 Protector 237/238 仍活。其间 Protector 造成 40,904 roster 伤害（另有 Custodian 24,378、Stormcaller 8,166、Kaddrak 5,468、Gaze 4,365），818 于 478.890 秒成为首个可见死亡；236 475.021 秒死，237/238 仍延至 485.848/496.921 秒。两个有效 wipe 都有“Protector 留场并在首死前转打 Stormcaller”的形态，足以进入单一 Protector target-priority 设计调查。cycle 17 已定位实际入口：`TankTargetValue::Calculate()` 在无 RTI 时调用 `FindTankTargetSmartStrategy`；其现有排序只依次看未获得仇恨、近战距离、威胁/距离，完全不看 Tribunal entry，`tank assist` 与死后即时接管均消费该 `tank target`。因此若实施，变量必须只是在该选择器中为 map 599 的存活 27983 加优先级，且不替 raidtest 选目标、不覆盖 RTI，其他地图不变。上线前验收定义为：在有至少一只可攻击 27983 的连续动态窗口，tank-state `entry=27983` 的快照率为 100% 直至该批 Protector 清空；并记录 spawn→death 延迟和 roster 承伤，**不**把单次 DONE 当效果判定。尚未改代码：cycle 18 确认最小接入无需新增 HoS trigger/action（现有 HoS 未提交 diff 仅是已验证的 Gaze 离点）；直接在 `TankTargetValue.cpp` 的 fallback comparator 先比较 `bot->GetMapId()==599 && attacker->GetEntry()==27983` 即可。`CheckAttacker` 接收的是 `FindTarget` 已筛过的有效 attacker，故不会让坦克追不可攻击 spawn；RTI 的早退分支仍在 comparator 之前。实现只需一个局部 predicate 和 comparator 的早退，不增 state、不改 raidtest 或 DPS 选择器。cycle 19 已在读完 C++/build 规范后实施这一个变化：`TankTargetValue.cpp` 只新增 map 599/entry 27983 comparator early return；RTI、raidtest、DPS selector 和其他地图未动。`cmake --build var/build/obj --target worldserver -j4` 成功（重新编译该 `.cpp`、链接 modules/worldserver），随后已用 FIFO relay 受控重启 r33（PID 25327，`raidtest status=IDLE` 后确认）。codestyle 脚本会全树扫描，因既有 core 文件空行/qualifier/tab 告警返回失败；本文件不在报告中，且改前 `git diff --check` 通过，编译成功。执行 smoke run749/attempt `1788427972` 已启动并在 4.398 秒确认 `ATTEMPT_RUNNING/prerequisites`；cycle 20 一次有界 60 秒终态等待后仍 `finished_at=NULL`，`aborted/0` 只是运行中占位。run749 已以 **477.207 秒 wipe、5 deaths** 终态；它是执行 smoke，**不计入完成率**。结果未达预设执行验收：Protector 存活窗口的 166 个 tank-state 快照仅 127 个为 27983（**76.5%**，目标为 100%），33 只生成、28 只死亡，平均 spawn→death 13.497 秒（最大 20.497 秒）；其窗口 roster 承伤 Protector 259,932、Custodian 63,752、Stormcaller 52,237、Kaddrak 41,001、Gaze 17,995。关键反证是坦克仍在 Protector 可见施压时保持非 Protector：313.888/314.888 秒仍选 Stormcaller 27984，同时 Protector 造成 2,543/5,127 伤害。故 comparator 只影响重新选目标，不能抢占仍活的当前 Stormcaller，变量**执行无效**，不得开正式样本或把 wipe 当疗效/反疗效。cycle 23 排除“value 缓存”解释：`TankTargetValue` 的 `checkInterval=1`，每次 `Get()` 都重算；`TankAssistTrigger` 在 current target 与 tank target 不同且当前目标有仇恨时才以 relevance 50 排入 `tank assist`。现有决策日志没有逐 tick action 结果，不能从 snapshot 判断是该 gate、动作竞争还是候选集缺失；但 r33 `Playerbots.log` 明记多个 Protector 的 reach-leash 拒绝（anchor 距 39.1–60.3、leash 38.5），说明“存活/造成伤害”不等于安全可追，原 100% 生命周期快照口径本身过宽。不能用更高 preemption 去逼坦克越过该正常组队安全边界；应回退这次未通过 smoke 的 comparator，之后只按原稳定性证据继续或另立含距离/LOS门槛的假说。cycle 24 已完成回退：`TankTargetValue.cpp` 对该 comparator 的 diff 已为零；以 `cmake --build var/build/obj --target worldserver -j4` 成功重编译/链接，并用 FIFO relay 受控重启为 `r32-restored`（PID 48353，world ready 后 `raidtest status=IDLE`）。没有启动新 attempt，r33/run749 仍只保留为不计分的执行失败证据。cycle 25 对 r32 三场（run745/746/748）的每个 27983 spawn 用此前最近坦克位置量到出生点 `(943.09,401.38)` 的平面距离，并关联 spawn→death：成功 run745 均距 42.3、平均存活 12.781 秒；两场 wipe 分别 40.5/13.945 秒（run746）与 42.7/14.971 秒（run748）。合并距离桶亦不支持简单门槛：<30 码 22/27 死、14.188 秒；30–40 码 30/33、13.592 秒；>=40 码 39/39、13.832 秒。故“坦克离出生点远/LOS”既未区分 DONE 与 wipe，也未给出可执行的距离门槛；不立新空间策略。cycle 26 已在 r32-restored、未改 bot 策略下排入一次 `heroic-hos-tribunal-event-n5 --attempts 1 --force-recreate`；该 runner 的 force-recreate 按既有场景 roster blueprint 重建了五个 normal5-v1 bot（新 GUID 821–825），不涉及 cheat/装备/难度或 boss 改动，但身份重建须在终态记录中保留。30 秒一次有界观察确认 run750/seq1/attempt `1788427973` 为 `ATTEMPT_RUNNING`、stage=`prerequisites`、elapsed=21.300 秒、`hp_min=100%`；此时 5/5 存活且已在首只 Raging Construct 正常战斗。cycle 27 的一次有界 60 秒等待后仍非终态：六前置已于 178.922 秒完成、recovery 1.631 秒后真实 scripted-event gossip 0 于 180.553 秒触发；185.592 秒状态为 `ATTEMPT_RUNNING/observing`、`hp_min=100%`。cycle 28 再作一次有界 60 秒等待：真实 gossip 1 于 204.746 秒到达，343.933 秒仍为 `ATTEMPT_RUNNING/observing`、`hp_min=100%`。cycle 29 的第三次有界 60 秒等待后，496.311 秒仍 `ATTEMPT_RUNNING/observing`、`hp_min=100%`；日志的 5 bot online/in-combat、0 dead 与该状态一致。DB 仍为 `aborted,duration=0,deaths=0` 的运行中占位，绝非失败。cycle 30 终态已确认：run750/seq1/attempt `1788427973` 为 **499.753 秒 wipe、5/5 roster deaths、boss_hp_min=100%**；日志先有 `AttemptObserver` all-5-dead，随后 runner/event-bus 写入 wipe，且 status 已回到 IDLE，故是有效动态 lifecycle 失败。它完成前置和 gossip 0/1 后才全灭，纳入同配置分母；虽 roster GUID 是重建边界，配置仍为同一 normal5-v1/heroic/无 cheat/无 fixture/300 秒前置预算。因此 r32 现为 **1/4 DONE**，仍不能声明稳定或 HoS 完成。cycle 31 已完成首死分层：动态首死是坦克 821 @ 476.863 秒，随后 825/823/治疗822/824/825 于 481.609/483.814/491.297/493.664/499.745 秒级联。其前 12 秒坦克可计承伤为 Protector 10,362、Stormcaller 10,057、Custodian 4,308、Kaddrak 373（合计 25,100）；另有 Kaddrak 对 822/824/823 的 1,719/1,076/573 与 Gaze 对 824 的 1,556。治疗 822 在 465.767–471.173 秒多次对坦克施法，但 472.520–475.994 秒施法集中在 824；这是新的单场目标竞争窗口，却与 run748 已拒绝的治疗归因相同，且伤害来自多种敌人，不能授权治疗或单一敌人优先级改动。cycle 32 的同口径比较以失败场 gossip1 后首死年龄（run746 253.342 秒、run748 262.403 秒、run750 272.117 秒）为锚，并以 run745 gossip1 后 263 秒的 12 秒窗作成功对照：run745 roster 总承伤仅 13,155（Custodian 7,950、Stormcaller 3,748、Kaddrak 1,457）；run746 61,473（Protector 36,550 最大，Custodian 13,350）；run748 48,776（Custodian 24,211 最大，Protector 12,856）；run750 30,191（Protector 10,362、Stormcaller 10,057、Custodian 4,475、Kaddrak 3,741）。三 wipe 都比成功窗压力大，但主导敌方在失败场间不一致，且 run750 总压只有 run746 的约半数仍灭。因此证据只支持“该事件在高且多源压力下不稳定”，不支持 Protector、Custodian、Stormcaller、Gaze 或 healer 的单变量归因；不再为本窗口设计 bot policy。cycle 33 已以无 `--force-recreate` 的 `heroic-hos-tribunal-event-n5 --attempts 1` 启动 r32 无变量复验，保留 run750 的 GUID 821–825 roster。8 秒确认 run751/seq1/attempt `1788427974` 是 `ATTEMPT_RUNNING/prerequisites`、7.501 秒、`hp_min=100%`，五人正常首拉；cycle 34 的一次有界 60 秒等待后仍在前置：163.404 秒 `ATTEMPT_RUNNING/prerequisites`、`hp_min=100%`；第六只 Lightning Construct 的五人均 `alive=true`、距离0–2.36且 LOS=true，故为正常清怪推进而非减员/LOS blocker。cycle 35 再等60秒，前置167.023秒完成、recovery 5.203秒，真实 gossip 0/1 于172.226/196.410秒到达；315.962秒为 `ATTEMPT_RUNNING/observing`、hp_min=100%。DB `aborted/0` 仍是运行中占位；cycle 36 再等60秒，470.565秒仍 `ATTEMPT_RUNNING/observing`、`hp_min=100%`，但 bot stats 已为4 in-combat、1 dead；尚不是全灭或 runner终态，DB仍 `aborted/0` 占位，不能据此计为 wipe。cycle 37 终态已确认：run751/seq1/attempt `1788427974` 是 **473.432 秒动态 wipe、5/5 roster deaths、boss_hp_min=100%**；all-5-dead observer、runner/event-bus、DB 与回到IDLE相互确认。此前前置和真实gossip0/1均已完成，且本场未 force-recreate、保留GUID821–825，故为同 roster 的有效 lifecycle 失败，纳入分母。r32 现为 **1/5 DONE**；不能宣称 Tribunal 或 HoS 完成。cycle 38 分层：首死为824@439.560秒，之后治疗822@457.249、坦克821@470.272、823@470.619、825@473.430级联。首死前12秒824吃 Custodian 13,387（6击）及Kaddrak 0；另有Gaze/Kaddrak分别对治疗822 2,792/1,131、对坦克821 954。治疗822在428.827–438.181秒多次施824；这与run748首死前 Custodian 13,592 的形态相似，但run746首死窗以Protector、run750以混合坦克承压为主，故2场相似仍不能将Custodian或治疗定为单变量。cycle 39 的目标/坦克对照否定 Custodian 优先级：成功run745同年龄 Custodian伤害为819 6,530、坦克816 1,420，且816先持续选Stormcaller至433.861秒、434.864秒才选Custodian；run748 Custodian为818 13,592、816 7,881、817 2,738，坦克至432.452秒才选Custodian（首死后）；run751 Custodian全数13,387均打824，但坦克821在427.705–438.735秒连续`victim=0/select=0`、engine多为1、无威胁，位置(929,361)距boss40.1，而824死在(950,393)。故run751并非“坦克改打Custodian可救”的证据，而是 tank/group 脱离时远端承压；对已有Protector comparator结论亦不能外推。cycle 40 追溯：821在400.652秒仍打Protector206，402.654秒变`victim=0`（select仍206），403.660秒engine转1、select=0，直至469.787秒才再选Custodian236，约67.1秒未重新接战。动态段没有reach-leash/action拒绝日志，故不能声称具体动作失败；但402–439秒821固定(929,361)，823/825约(927/923,363/360)，而治疗822/首死824约(949/953,383/389)，两团相距约30–38码。可确认“Protector接战结束后坦克未重获目标且团体分裂”，但不能由现有日志归因移动、leash或选择器；禁止强制追击/改优先级。cycle 41 确认206在402.572秒死亡；同批204/205已于401.045/401.065死亡，故821失去victim发生在三只Protector全部清空之后。关键是两团并非此时才分裂：398.652–402.654每秒位置已固定为821/823/825约(929/928/923,361–363)和822/824约(949/953,383–389)，全部`moving=false`；无移动跃迁或reach-leash/action日志。故这是正常本批清空后处于既有双点站位，不能把206死亡或“脱团移动”称为根因；但清空后坦克未重接战仍是事实。cycle 42 量出有效敌人接管缺口：三Protector清空后，Stormcaller210/211于412.421秒spawn，210于418.658秒首次打824（1,726）；Custodian221于423.424秒spawn、427.535秒首次打824（5,787）。坦克821直到441.740秒才重新选Protector228（其spawn436.418），即对首个新Stormcaller存在29.319秒spawn→接战、23.082秒首伤→接战空窗；期间没有动态reach/action拒绝日志。故已否定“单纯正常空波等待”：至少Stormcaller/Custodian存活并伤害同队时，坦克仍无目标；但尚未证明其在821位置是安全可攻击候选，不能直接做追击/优先级变更。cycle43静态路径检查否定“`TankAssistTrigger`因current为空或非战斗engine未安装”的假说：触发器先要求`attacker count>0`，随后`current target==nullptr`即返回true；其`tank assist` action relevance=50，tank target在combat及non-combat engine均安装。`AttackersValue`会收集100码sight内全队威胁单位；run751中821在(929.03,361.04)，27985/221在(964.30,381.94)，约41码，且221在427.535已打824，而821从427.705至440.736确在combat=true但engine=1(non-combat)、victim/select=0。故该敌人若经AttackersValue可见，现有非战斗tank-assist本应尝试；`TankTargetValue`也无reach过滤，实际Attack才检查LOS。没有tick级attacker-count/trigger/action结果，不能在“候选集未纳入、trigger未入队或relevance被抢占”间归因，不能改reacquisition策略或开正式样本。cycle44/45已实现且收紧为无行为诊断：`GenericTriggers.cpp`在map599/in-combat tank记录attacker-count/current/active；仅在原本已有current-target路径读取tank-target，避免为空target的诊断读取污染其缓存。`TankAssistAction`在实际被选中时记录target entry、LOS、Attack结果，因此target只在原执行路径读取；不改返回决策。cycle45再次MTHREADS=4 build成功且三文件diff-check通过。全树`python3 apps/codestyle/codestyle-cpp.py`失败仅报既有core空行/tab/qualifier，未报本次文件。无live session可归属，且mod-playerbots仍有8个非本cycle未提交的行为变更（HoS Gaze移动、Tribunal reach-leash例外）；共同重启/执行会破坏单变量baseline，故未重启/未smoke。cycle46复核仍IDLE，且无live session可确定归属；外来集合稳定为`ReachTargetActions.cpp`及HoS的ActionContext/Actions/Strategy/TriggerContext/Triggers共8文件（本诊断仅另3文件）。它们含两项行为策略，不能当作诊断基线。cycle47不触碰原worktree，已以`mod-playerbots` HEAD `2dba88eb`建立独立detached worktree `/tmp/mod-playerbots-tribunal-diag`，只应用本诊断三文件patch；其`git status`恰为这三文件，且对外来8文件patch为空，故诊断代码已可隔离。AzerothCore CMake把modules路径硬编码为source root下`modules/`，现有build不能直接链接该worktree；不得交换原目录。下一步在不改原worktree的独立source/build树中挂接此module，再编译/重启其诊断binary并跑一次不计lifecycle smoke。n=5 只证明现有 Gaze 离点/窄 leash 形态有完成能力、但不稳定；不与早期不同阶段的样本混算，也不由两场动态 wipe 推出新的治疗、嘲讽或转火变量。

## run747：前置减员后 300 秒超时（非 lifecycle 样本）

- run747/seq1 在 **300.000 秒**以 `prerequisite_failed: clearing timeout` 中止，1 名 roster 玩家（`Qzozpvcnfive`）死亡；没有 gossip 或动态事件，**不加入** r32 的 1/2 lifecycle 分母。
- 终态日志显示第六只 Lightning Construct 仍存活、其余四人反复因 `los=false` 无法拉起；这与 run746 的同类前置接近抖动相符，但 run747 多了减员。**死亡窗口已重新对齐，不能再把末段 59038/61528 当死因**：runner 指定死者为盗贼 818 (`Qzozpvcnfive`)；其可见最后两次承伤是在 84.307 / 88.324 秒来自此前 126746（27972）的 5,193 / 9,786，且该 bot 此后最后事件在 98.735 秒。event bus 没有玩家 death 行，故只能把该伤害窗口与 runner 名单并列，不能声称精确一击。末段 59038 是该 27972 的 `Just Died` Electrical Overload（SmartAI），在其 143.852 秒死亡前 1.208 秒施放；它不是可通过打断来避免的在场读条。尽管 61528 Chain Lightning 有 counterspell/wind-shear 候选，两个对应 spell action 在该窗均为 0，且不与 818 的早期死亡时间重合。故“漏断导致本次死亡”被时间线否定，不能据此改 interrupt 策略。

## 下一步

r34 的 LOS-reacquire 是唯一已实现但**未验收**的候选：run760 的 INFO dispatch 为 0，故它既没有被执行，也不能解释 run759 的 smoke kill 或 run760 的 wipe。r32 当前 1/5 lifecycle 也没有把 Protector、Custodian、Stormcaller、Gaze 或治疗选择收敛为单一变量。

Kaddrak 也不是可执行的新变量：core 在 phase 1 后每 **1.5 秒**对 100 码内随机玩家直接施放 Glare（英雄 spell 59870），且前序 phase 能力持续到事件结束；HoS playerbot 没有其专用节点。可是 r32 的 kill/wipe 五场均承受该直接伤害（kill 61,340；wipe 64,234/57,331/68,640/56,741），并无可通过移动、目标选择或 raidtest 干预改变的机制入口。它只能作为持续背景伤害，不能据“没有专用 trigger”提出策略。

Dark Matter 的单变量已在隔离 r32-equivalent tree 实施；受控替换 startup gate 已通过（world ready、场景已加载、FIFO IDLE），并启动排除 lifecycle 的 run761/attempt `1788427984` execution smoke；cycle 11 的 FIFO 状态为仍在运行、前置已于 173.449 秒完成且正在 recovery（175.582 秒），尚未进入可观测动态段，因此 INFO=0 不是执行失败：Marnak 每 30 秒生成 28237，5 秒后向随机玩家当时坐标 `MovePoint`，再在按初始距离确定的 3–4.5 秒后自爆。r32 五场均有其伤害（kill 12,514；wipe 12,682/14,158/9,830/5,083），且同一爆炸可记录多个受击目标（例如 run746 的 346.071 秒对819=4,801、820=4,858）；HoS 没有 Dark Matter node。隔离 action 仅在 combat、5 码内发现 28237 时以 `ACTION_EMERGENCY+10` 调既有 `MoveAway` 至12码，不改目标/仇恨/raidtest；实际 action 才写 `tribunal-dark-matter` INFO（bot、触发距离、MoveAway 返回）。隔离 `worldserver -j4` 已成功构建。执行 smoke 的预设门槛是至少一次 INFO action 且可对照随后的非零 28237 命中；cycle 12 已在动态 observing 段直接验到 9 条 INFO（6 次 `moved=true`、3 次 `false`，首次两名 bot 于 action 时距 4.58/3.11 码），因此 trigger 与 bot 自主移动执行已通过。cycle 13 终态 flush 后计数为 11 条（7 true/4 false）；run761/attempt `1788427984` 于 497.206 秒以 5 deaths wipe 结束，`raidtest_events` 有一条 actor 28237 对 roster DPS 829 的非零伤害 5,197（rel 362.122 秒）。故 trigger、移动及非零命中三项 execution gate 均通过；这仅证明节点在正常规则下执行且伤害仍可观测，绝不将此 smoke/wipe 计入 lifecycle 或推断效果。cycle 13 已在终态后恢复 r32 binary；受控 restart startup/FIFO gate 为 ready/IDLE。该 smoke 永不进入 lifecycle。不得与 r34 同二进制混跑。

### Dark Matter 效果 cohort（预声明）

execution gate 已闭合，故授权进入一个**独立**的 Dark Matter effect cohort：分母为最多5场、从 0/5 开始；只接受 Heroic / normal5-v1 / 5人、`BotCheats=""`、`GearProfile=none`、无 fixture、`PrerequisiteTimeoutSeconds=300`、同一 `heroic-hos-tribunal-event-n5` 正常前置与两次真实 gossip 后的终态样本。二进制固定为 isolated core `c747f55ca` + isolated playerbots `2dba88eb` 的既有 r32 Gaze/窄 leash 基线，加**唯一** Dark Matter 5码→12码 action；其无行为诊断 telemetry 只作观测，明确不含 r34 `tribunal-los-reacquire`。首场及其后每场须有至少一条 `tribunal-dark-matter` action，否则仅作 coverage diagnostic、不得入 effect 分母；run761 永远是 smoke，不倒灌该分母。预期中间量为每场 28237 action/true/false 数及28237 roster 非零伤害，终点为 DONE 与玩家死亡；5场结束前不以单场 kill/wipe 判断效果，也不与 r32 1/5 合并计率。cycle 14 受控 startup 后已以不带 `--force-recreate` 的 run762/attempt `1788427985` 启动该 cohort 首场，沿用 smoke 建立的 normal5-v1 826–830 roster；7.340 秒为 prerequisites，尚无结果；cycle 16 已进入 observing（313.989 秒，5/5 存活/战斗），当前 action=0 仅说明尚未到 28237 近距窗口，不能判 coverage 失败。cycle 17 终态 run762/attempt `1788427985` 为 465.203 秒、5 deaths wipe，前置与两次 gossip 后结束；有13条 action（9 true/4 false）及28237→roster 830 的非零5,051伤害（rel 348.333秒），故满足 coverage 资格、计入 Dark Matter cohort 为 **0/1 DONE**。单一 wipe 不推断效果。cycle 17 随后以同一 binary/826–830 roster 无 `--force-recreate` 启动 cohort 第2场 run763/attempt `1788427986`；cycle 19 终态为 300.001 秒 `prerequisite_failed: clearing timeout`、2 deaths，且 run-bounded action=0。它没有达到两次 gossip/动态 exposure，也没有 coverage，故是 preclear diagnostic，**不入** Dark Matter effect cohort 分母，不可归因给该 action。cycle 19 随后以同一 binary/826–830 roster 无 `--force-recreate` 启动下一场 run764/attempt `1788427987`；7.526秒为 prerequisites，尚无结果；cycle20 前置已于164.354秒完成、167.209秒为recovery，run-bounded action=0符合尚未动态暴露。cycle21 已在 observing 324.259秒量到 run-bounded 3条 action（2 true/1 false），故本场 coverage 已通过；cycle23 终态 run764/attempt `1788427987` 为 483.407秒、5 deaths wipe，action终数13（9 true/4 false），满足资格，计 Dark Matter cohort **0/2 DONE**。terminal flush 的 actor 28237 事件为0（相对 r32 每场非零伤害是一个预定义中间量，但 n=2 且均为wipe，不能推断效果）。cycle23 随后同一binary/826–830、无`--force-recreate`启动下一场run765/attempt`1788427988`；7.506秒为prerequisites，尚无结果；cycle25终态 run765/attempt `1788427988` 为300.000秒 `prerequisite_failed: clearing timeout`、2 deaths、run-bounded action=0。未达gossip/动态exposure，故同run763一样是preclear diagnostic，**不入** effect cohort 且不归因Dark Matter。cycle25随后同binary/826–830、无`--force-recreate`启动run766/attempt`1788427989`；7.527秒为prerequisites，尚无结果；cycle26 前置153.842秒完成、真实gossip0/1于164.796/189.014秒，193.512秒为observing且run-bounded action=0，尚未有28237近距暴露；cycle27 observing381.946秒，run-bounded action=9（6 true/3 false），coverage通过，仍待终态；cycle28终态为462.175秒、5 deaths wipe，action终数11（8 true/3 false），28237→roster damage两条合计6,994（rel371.523/431.531秒）。故coverage合格、计入effect cohort **0/3 DONE**；n=3均wipe，仍不可推断效果。cycle28随后同一binary/826–830、无`--force-recreate`启动run767/attempt`1788427990`；15.101秒为prerequisites，尚无结果；cycle29为183.611秒，仍在preclear，已有一名bot死亡并遇Lightning Construct LOS/pull rejection，run-bounded action=0；未达动态，不作coverage或effect判断。cycle30终态为300.000秒 aborted：`prerequisite_failed: clearing timeout`、1 death、action=0；第三个preclear diagnostic，排除effect cohort。三次preclear timeout现已构成须单独调查的框架前置模式，不能再以无假说重复cohort启动。cycle31源码定位出单一可测框架假说：`ApproachPrerequisiteTarget()`遍历全队预检时，任何死亡bot即`return`，使其余存活者在LOS被拒后也永远不获下一次既有共同接近指令；run767恰为一死后反复拒拉。候选仅将死亡/不在world者从预检集合跳过、仍要求每位存活者完整地面路径，且不代选技能/目标/仇恨。须先在隔离binary作不计Dark Matter分母的execution smoke，指标为死后仍有对存活者发出的共同接近尝试及是否完成前置；不得改动当前0/3 cohort边界。cycle32已在clean mod-raidtest tree实现该单变量：跳过死亡/不在world者、对空存活集合安全返回，并仅在实际重试时记录living count；isolated build `/private/tmp/azerothcore-tribunal-diag-build` 以`worldserver -j4`成功。原binary未覆盖，已从该隔离binary受控启动preclear-recovery smoke server，仍待ready/FIFO IDLE gate后才启动排除样本。cycle33 ready/FIFO IDLE gate通过后启动唯一排除 smoke run768/attempt`1788427991`（同场景/规则、diagnostic binary），7.392秒仍为preclear；它永不进入Dark Matter cohort。cycle34终态run768为171.394秒 aborted、1 death（`prerequisite_failed: roster casualty before boss pull`），仍排除所有cohort；但死后记录到五次`prerequisite approach retrying with 4/5 living bot(s)`，并于171.392秒完成前置，故survivor-retry execution gate通过。该修复恢复前置推进，不能把它当Dark Matter效果或击杀证据。cycle35二进制边界决定：该框架修复是独立正确性结论，却改变runner，故不能回填既有固定`0/3` Dark Matter分母；为完成其预声明同binary effect cohort，先恢复未含survivor-retry的原Dark Matter binary，最多再取两场合格样本。框架修复保留为独立提交/已验收执行结论；若未来采用它，必须新建版本化 cohort从零开始。cycle36确认恢复binary含`tribunal-dark-matter`且不含survivor-retry、world ready/FIFO IDLE；首次重启后run769/attempt`1788427992`却在0ms以`teleport stage timeout waiting for instance leader` aborted（0 deaths、未进preclear），是startup/teleport diagnostic，不能入cohort。cycle37在30秒IDLE/DB终态复核后启动run770/attempt`1788427993`，仍0ms同一`teleport stage timeout waiting for instance leader`/0 death abort；第二个连续teleport-stage diagnostic，不能无假说再启动cohort，须调查重启后leader teleport readiness。cycle38读到`enter_reason=8`，对应core `CANNOT_ENTER_TOO_MANY_INSTANCES`；826–830各自`account_instance_times`均为5条，正达到入口限制。这是重启/重复诊断后的instance-rate门禁，不是bot策略或Dark Matter变量。按既有场景维护纪律，下一次启动前仅清这五个测试账号的`account_instance_times`（不改角色、装备、难度、boss或cohort binary），再以同一固定边界尝试。cycle38已清五个测试账号的instance times并启动run771/attempt`1788427994`（无force-recreate）；7.356秒正常进入preclear，确认rate-gate已解除；仍待正常gossip/action/终态资格。cycle39前置149.306秒完成、真实gossip0/1于151.764/175.970秒，192.593秒为observing且action=0未有近距暴露；本场具动态资格但coverage待定。cycle40终态run771/attempt`1788427994`为423.037秒、5 deaths wipe；完整attempt分界内有12条action（8 true/4 false），且终态flush中28237→829一条damage=5,038（rel327.486秒）。满足固定边界、前置/gossip及action coverage，计Dark Matter effect cohort为**0/4 DONE**；仍只是一场wipe，不从n=4推断效果。cycle40随后以完全相同fixed binary/826–830、无force-recreate启动预声明最多5场中的最后候选run772/attempt`1788427995`；7.519秒为prerequisites，尚无资格或效果结论。cycle41终态run772/attempt`1788427995`为163.192秒、1 roster death的`prerequisite_failed: roster casualty before boss pull` aborted；DB death snapshot定位828于137.736秒死亡，28237 actor events=0。虽前置在163.185秒才完成，但无两次gossip/动态exposure/action，故为preclear diagnostic，永不计effect分母。至此预声明的五次候选启动额度已用完，固定binary cohort结论为**0/4 DONE**（一场候选diagnostic排除），Dark Matter效果未验收；不得再以该已关闭candidate budget重跑。下一步须先将已验收的survivor-retry框架修复作为新binary边界，预声明新的versioned cohort从零开始，或先作其必要的隔离execution validation；两者均不得回填本cohort。cycle42复核否定直接采用现存isolated diagnostic binary作为新cohort：其CMake source `/tmp/azerothcore-tribunal-diag-src`的`mod-raidtest`确为clean `4751ef8`，且binary含survivor-retry marker；但`mod-playerbots`是symlink到`/tmp/mod-playerbots-tribunal-diag`，该tree虽HEAD为`2dba88eb`却有12个未提交文件（含`ChooseTargetActions`、`ReachTargetActions`、`GenericTriggers`、`AttackersValue`及多项HoS action/strategy/trigger）。这不是唯一survivor-retry变量的可复现binary边界，故run768只保留为runner recovery execution smoke，不能据它预声明或启动新的Dark Matter effect cohort。必须先从clean `2dba88eb` playerbots worktree重建仅含既有Dark Matter action、并配clean `4751ef8` raidtest的版本化binary，再重新验startup/执行边界。cycle43已建立该clean boundary：`/tmp/mod-playerbots-tribunal-retry-clean`为detached `2dba88eb`，且只应用原Dark Matter的7个HoS文件、82增/3删（`diff --check`通过）；新core worktree `/tmp/azerothcore-tribunal-retry-src`固定`c747f55ca`，playerbots链接到此前者，raidtest链接到clean `4751ef8`。以`RelWithDebInfo/static`配置并`worldserver -j4`开始隔离编译；首次600秒有界构建在48%超时；cycle44以相同`-j4`增量续建至61%后再次到界，仍未生成可执行worldserver，故未重启、未启动smoke或cohort。cycle45第三次增量build在链接`libscripts.a`及module对象写入时确定失败为`No space left on device`（exit 2），不是源码编译错误；当时数据卷仅550MiB可用。cycle46按路径/owner/worktree复核后不擅自删26GiB的既有diagnostic build或任何日志/roster/scene；cycle47经存储确认后可用空间已恢复至17GiB、diagnostic目录仍存在，worldserver仍IDLE。cycle48用户确认完成磁盘清理后，以相同clean retry tree和`worldserver -j4`继续构建；build在60%链接`modules/libmodules.a`时再次以`No space left on device`退出（数据卷仅约5.0GiB可用），并删除了未完成archive，未产出worldserver executable。cycle49用户再释放空间后，构建开始时约11GiB可用，仍在相同60% `libmodules.a` ranlib 阶段 ENOSPC；失败后约5.5GiB，未产出 executable。因此已实测11GiB不足，且两次均是容量 blocker、不是源码编译错误；未重启、未启动smoke/cohort，亦未删除任何既有build、日志、roster或scene。cycle50用户明确授权清理后，已删除未使用的`/private/tmp/azerothcore-tribunal-diag-build`（26GiB）及非live的`azerothcore-wotlk/cmake-build-debug`（14GiB）；删除前确认live PID50863来自`azerothcore-wotlk/var/build/obj`，未触及retry build/source、日志、roster、scene或当前server。清理后约45GiB可用。cycle51清理后以MTHREADS=4完成clean retry binary；最初配置误取CLT readline导致`CliRunnable.cpp`缺`rl_done/rl_event_hook`，只将CMake readline include/library固定为当前Homebrew路径后构建通过，再将编译时配置根设为项目`env/dist`并全量重建。最终SHA-256为`4aeff160792dca9860e4017d822b0d6c9d2e9760acbcb348938ed711edda629f`，含`tribunal-dark-matter`及survivor-retry marker；core=`c747f55ca`、raidtest=`4751ef8` clean，playerbots=`2dba88eb`仅7个既有HoS Dark Matter文件且`diff --check`通过。已备份原r32 binary至`/tmp/wow335-worldserver-r32-before-retry-clean-cycle51`并受控替换；PID96162 ready、Tribunal scenario加载、FIFO IDLE，未启动attempt。现预声明一场`heroic-hos-tribunal-event-n5 --attempts 1`新binary execution smoke：同一Heroic/normal5-v1/5人/无cheat/无gear/无fixture/300秒前置，永久排除lifecycle和effect cohort；执行门槛为至少一次`tribunal-dark-matter` action与终态28237→roster非零伤害，survivor-retry仅记录其实际重试。cycle52已启动该唯一smoke为run773/attempt 1；12秒日志确认五个normal5-v1 bot均在map599，stage=`prerequisites_start`。cycle53一次65秒有界等待后，FIFO确认仍为`ATTEMPT_RUNNING`、attempt `1788427996`，已完成前置并进入`observing`（202.622秒）。cycle54再一次65秒有界等待后仍在observing（367.678秒），已见6条`tribunal-dark-matter` INFO（5 true/1 false；最近距离3.20码），故新binary action执行已实测；但attempt尚未终态、28237 event未最终flush，不能闭合预设hit gate或作效果结论。cycle55终态经runner/orchestrator/DB/IDLE交叉确认：run773/attempt `1788427996`为451.525秒、5 deaths、boss_hp_min=100%的wipe；其永久排除lifecycle/effect。run-bounded DB有134,173 events，28237→roster GUID827的非零damage=4,628（rel361.120秒），加上8条INFO action（7 true/1 false），故retry-clean binary的Dark Matter action+hit gate闭合；无survivor-retry log，本场不评价该分支。现在预声明新版本化 **Dark Matter + survivor-retry effect cohort R1**：分母最多5场、从0/5起；二进制固定为SHA-256 `4aeff160792dca9860e4017d822b0d6c9d2e9760acbcb348938ed711edda629f` / core c747f55ca / playerbots2dba88eb+仅7文件Dark Matter patch / raidtest4751ef8。只接受同一Heroic/normal5-v1/5人/无cheat/gear/fixture/300秒前置、正常前置和两次真实gossip后的终态，且每场至少一条action；其余前置、coverage或startup诊断排除。终点为DONE/deaths，中间量为action true/false和28237 roster damage；不与r32、r34、run761、run768、run773或关闭的fixed cohort混算。cycle56核对826–830测试账号的instance-time各2条（未触限，不清理）后，已启动R1首场run774/attempt `1788427997`；23.763秒为`prerequisites`。cycle57一次65秒有界等待后，前置完成、真实gossip0/1于172.584/196.788秒，216.322秒为`observing`；因此达到动态资格，action coverage及终态待定，不作效果结论。cycle58再一次65秒有界等待后仍observing（380.744秒），已有5条run774 `tribunal-dark-matter` INFO（4 true/1 false；最近4.62码），故本场action coverage通过；仍待终态及28237伤害，不能推断效果。cycle59终态交叉核验（runner、orchestrator、DB `finished_at`、FIFO IDLE）：run774/attempt `1788427997` 为459.407秒、boss_hp_min=100%、5 deaths的wipe；前置和真实gossip均已达且action终数8（7 true/1 false）。run-bounded DB记录28237→roster 827/830两条非零伤害4,570/4,940（合计9,510，rel439.277秒）。故按预声明R1资格计入为 **0/1 DONE**；单场wipe不推断Dark Matter或survivor-retry效果。cycle59在DB终态和FIFO IDLE后，以同一固定二进制、规则、826–830 roster且无`--force-recreate`启动R1下一预声明候选run775；12秒日志已见5人preflight与`prerequisites_start`，尚无资格或效果结论。cycle60一次65秒有界等待后，run775/attempt `1788427998`仍为`prerequisites`（167.362秒）；日志只见既有4/5 prerequisite pull后共同接近重试，未达到gossip或动态段，action=0在此时不是coverage失败，也不作效果结论。cycle61再一次65秒有界等待后，前置已恢复完成，真实gossip0/1=188.567/212.773秒，324.949秒为`observing`；本场动态资格已达，但本窗口无Dark Matter INFO，coverage与终态仍待定。cycle62再一次65秒有界等待后仍observing（479.740秒），run775 action累计10条（7 true/3 false；最近3.49码），故coverage通过；终态及28237伤害待final flush，不能推断效果。cycle63终态交叉核验（runner、orchestrator、DB `finished_at`、FIFO IDLE）：run775/attempt `1788427998`为495.494秒、boss_hp_min=100%、5 deaths wipe；前置与两次真实gossip已达，action终数10（7 true/3 false）。run-bounded DB无28237→roster非零damage；这是预定义中间量=0，并不抵消coverage。故按R1资格计入为 **0/2 DONE**；两场均wipe，仍不推断效果。cycle63在run775终态及IDLE后，按同一固定二进制、规则、826–830 roster且无`--force-recreate`启动R1下一预声明候选run776；12秒日志见5人preflight与`prerequisites_start`，尚无资格或效果结论。cycle64一次65秒有界等待后，run776/attempt`1788427999`仍为`prerequisites`（170.161秒），日志见既有4/5 pull后的party approach；未达gossip或动态段，action=0不构成coverage失败，也不作效果结论。cycle65再一次65秒有界等待后，前置恢复完成，真实gossip0/1=186.305/210.511秒，328.526秒为`observing`；动态资格已达，本窗口尚无Dark Matter INFO，coverage与终态待定。cycle66再一次65秒有界等待后仍observing（485.732秒），run776已有10条action（7 true/3 false；最近2.96码），故coverage通过；终态及28237伤害待final flush，不能推断效果。cycle67终态交叉核验（runner、orchestrator、DB `finished_at`、FIFO IDLE）：run776/attempt`1788427999`为519.256秒、boss_hp_min=100%、5 deaths wipe；前置与两次真实gossip已达，action终数10（7 true/3 false）。run-bounded DB无28237→roster非零damage；这是中间量=0，不抵消coverage。故按R1资格计入为 **0/3 DONE**；三场均wipe，仍不推断效果。cycle67只读核对52–56的`account_instance_times`仍各2行，未清理；随后以同一固定二进制、规则、826–830 roster且无`--force-recreate`启动R1下一预声明候选run777，12秒日志见5人preflight与`prerequisites_start`，尚无资格或效果结论。cycle68一次65秒有界等待后，run777/attempt`1788428000`仍为`prerequisites`（168.228秒）；当前日志为全员对preclear目标的正常近距/LOS=true，无gossip或动态段，action=0不构成coverage失败，也不作效果结论。cycle69再一次65秒有界等待后，前置已完成，真实gossip0/1=170.375/194.575秒，337.634秒为`observing`且boss_hp_min=76%；已有3条Dark Matter action（均true），因此动态资格与coverage均达成，终态及28237伤害待final flush，不作效果结论。cycle70终态交叉核验（runner、orchestrator、DB `finished_at`、FIFO IDLE）：run777/attempt`1788428000`为417.620秒、boss_hp_min=76%、5 deaths wipe；action终数13（11 true/2 false），DB有28237→roster 827非零damage=558（rel346.105秒）。前置、两次真实gossip和coverage均已达，故按R1资格计入为 **0/4 DONE**；虽首次把boss压至76%，仍是单场中间表现，不能推断效果。cycle70在run777终态及IDLE后，以同一固定二进制、规则、826–830 roster且无`--force-recreate`启动R1最后一场预声明候选run778；12秒日志见5人preflight与`prerequisites_start`，尚无资格或效果结论。cycle71一次65秒有界等待后，run778/attempt`1788428001`仍为`prerequisites`（174.904秒）；无gossip或动态段，action=0不构成coverage失败，也不作效果结论。cycle72再一次65秒有界等待后，前置已完成，真实gossip0/1=190.590/214.794秒，341.355秒为`observing`；已有4条Dark Matter action（3 true/1 false），动态资格及coverage均达，终态与28237伤害待final flush，不作效果结论。cycle73终态交叉核验（runner、orchestrator、DB `finished_at`、FIFO IDLE）：run778/attempt`1788428001`为475.249秒、boss_hp_min=100%、5 deaths wipe；前置、两次真实gossip和coverage均达，action终数4（3 true/1 false）。run-bounded DB无28237→roster非零damage（中间量=0）。故最后候选合格，R1永久关闭为 **0/5 DONE**（run774–778均为动态5-death wipe）；五场中仅run777曾到76% boss_hp_min，不能从单场中间量或全体wipes推断Dark Matter+survivor-retry效果。不得以该已用完budget继续R1；下一步是基于这份关闭证据限定新的单一正常规则假说，而非重复同类样本。cycle74只读审计run774–778：每场27983 Protector roster伤害均为196,184–249,320，为全部可归因actor之首，然而既有run749已否定简单TankTarget comparator（仅76.5%且存在正常reach-leash拒绝），故这组一致关联不能重开该已执行失败的强制优先级变量。当前只确认新的候选若存在，必须在不越过现有路径/组队安全门槛下明确其action及执行指标；尚未形成可授权新变量，也未启动新run。cycle75静态与binary审计另收敛一个**纯观测**问题：当前clean binary已含既有`tribunal flee searing gaze`（28265近5码即以emergency+10 MoveAway至12码），R1每场仍有28265伤害3,000–23,090，却没有该action的INFO telemetry，故不能判其未调度、未移动或仅移动过晚。下一步仅为该既有action增加实际执行时的距离/MoveAway结果INFO，不改trigger、半径、relevance、目标或返回；先用一场永久排除lifecycle/effect的smoke验至少一条INFO及其后28265伤害可观察，才决定是否存在可测的Gaze行为变量。cycle75已仅在clean retry playerbots的既有`TribunalFleeSearingGazeAction`实际`MoveAway`后加入`tribunal-searing-gaze` INFO（bot、触发距离、返回值）；`diff --check`及隔离`worldserver -j4`增量构建通过。此为telemetry-only新binary边界，live仍为已关闭R1 SHA，尚未替换、重启或启动smoke。cycle76 provenance复核后，候选binary SHA-256=`287a76ef91bfccebe216484d1be11ab7c9b3fd90721bee5ed80def17f6ebded5`且含Gaze/Dark Matter/survivor-retry markers；原R1 binary已备份至`/tmp/wow335-worldserver-r1-before-gaze-telemetry-cycle76`。受控替换并重启后PID29466 ready、playerbots config加载、FIFO IDLE均通过；现在预声明启动唯一Gaze telemetry execution smoke（同Heroic/normal5-v1/5人/无cheat/gear/fixture/300秒前置，永久排除lifecycle、R1和任何effect cohort），门槛是至少一条`tribunal-searing-gaze` INFO；28265 roster伤害仅为同期观测，绝不推断该既有动作效果。cycle76已启动该唯一smoke为run779；12秒日志确认5人preflight与`prerequisites_start`，尚无资格、telemetry或效果结论。cycle77经一次65秒有界等待，run779/attempt`1788428002`已完成前置（162.716秒）和recovery，并通过真实gossip0（191.231秒）进入observing（215.130秒）；截至该观测窗口尚无`tribunal-searing-gaze` INFO，符合尚未遇到5码Gaze窗口，不能判gate失败，终态仍待。cycle78再经一次65秒有界等待，run779仍在observing（380.413秒、hp_min=100%）；期间出现多条既有Dark Matter action（证明日志管线与动态段正常），但Gaze INFO仍为0。28265是否发生及action执行资格必须留待终态的run-bounded event audit，不能在运行中以零计失败。cycle79终态交叉确认（runner/orchestrator、DB `finished_at`、FIFO IDLE）：run779/attempt`1788428002`为483.925秒、hp_min=100%、5-death wipe，永久排除全部lifecycle/effect分母。该独立log仅含本run的16条`tribunal-searing-gaze`实际action（13 true/3 false，初次2D距离4.28/0.00；最大记录7.25），故预声明的`>=1 INFO` execution gate通过。DB在同attempt有28265→roster的10条damage event，其中830的8条非零合计11,058（431.965–464.465秒；827另有2条value=0）；因此“既有Gaze action未被调度/未执行”被否定，但该非零伤害也不能证明12码目标半径、动作时机或任何改动的效果。cycle80事件时间线已把四次spawn和首tick对齐：每次`gaze_spawn`后约501–504ms即首次tick；827在首两tick距0.00→1.90，830的第二/第三次spawn首tick均距0.00，第三次更在随后的2.0秒内四次保持0.00，直到第5tick才到1.77。`MoveAway`只是在`MoveTo`成功排队后记录移动等待，后续同priority调用会由`IsWaitingForLastMove`返回false；现有无时间戳action INFO无法把某个bot的排队/等待与该tick精确关联。因此仅预声明下一步为第二个、仍永久排除所有cohort的**timing-observation** binary：不改任何trigger/action/priority/distance/MoveAway行为，只为Gaze action和28265 observer event记录同一单调时间源、bot GUID与action前后的movement state。其执行gate将是至少一个被28265伤害的bot可关联到spawn后首tick前/后的action记录；只有该gate闭合后才可判断是否有安全的行为变量。不得把本smoke或R1重用于效果样本。cycle81已实施该严格telemetry-only差异：playerbots Gaze INFO加入`getMSTime`、GUID及MoveAway前/后`isMoving`，raidtest只在既有Gaze spawn/tick detail加入同一`getMSTime`；不改任何决策或行为。两个tree均`diff --check`通过，隔离`worldserver -j4`已成功，live尚未替换/重启。候选SHA-256=`dae4aafbbe7db9e30af973930765fb39894f3b34eaf11019675b8cbe312f0536`；cycle81已将上一telemetry binary备份至`/tmp/wow335-worldserver-gaze-telemetry-before-timing-cycle81`并受控替换，PID59960 core ready/playerbots config/FIFO IDLE gate通过。现在启动唯一timing-observation smoke（同基线、永久排除lifecycle/R1/effect），只验预声明关联gate。cycle81尝试启动run780/attempt`1788428003`后，leader在TeleportToRaid被`enter_reason=8`拒绝，终态为0ms/0-death `teleport stage timeout waiting for instance leader`，且FIFO已IDLE；它没有到前置或动态段，故为startup diagnostic、永不入任何分母，也没有消费timing-smoke gate。只读DB复核五个测试账号52–56各有4条`account_instance_times`；这与先前rate gate同型，但本轮没有授权做破坏性清理。cycle82静态确认live `AccountInstancesPerHour=5`，core对non-raid dungeon以`_instanceResetTimes.size() < 5`放行，否则仅允许已在集合的instance；`enter_reason=8`正是该路径。52–56四行的最早releaseTime为14:00:59（审计时225秒后），故不作清理，等待其自然过期并在重新登录时由正常更新移除；之后才可重试仍未消费的同一timing smoke。四行却被拒仍提示内存/登录时序可能保留第五记录，故重试前须再次只读核对自然过期后DB行数与FIFO IDLE。cycle82等待至14:01:59自然越过最早release后，FIFO仍IDLE；一次只读差值SQL因unsigned下溢报错，未写DB。随后重试未消费的timing smoke为run781，12秒日志确认5人preflight、全员map599与`prerequisites_start`，故natural expiry已恢复正常入口。run781仍永久排除所有cohort，尚未达到Gaze关联gate或终态。cycle83一次65秒有界等待后，run781/attempt`1788428004`完成前置（167.975秒）、recovery并经真实gossip0（175.148秒）进入observing（182.377秒，hp_min=100%）；尚无Gaze timing action，符合未遇spawn窗口，不能判gate失败。随后run781终态为468.984秒、hp_min=100%、5-death wipe，仍永久排除所有cohort。timing gate闭合：826的28265 tick `ms=886020`后有其action `ms=886447`，827的tick `ms=901020`前有其action `ms=900691`，故同一clock/GUID可关联；但伤害仍发生，既不能证明时机/12码的效果，也不能直接授权行为改动。按用户指示停止此Gaze诊断链、不得再启动diagnostic/cohort；暂停交接见`../../HANDOVER-2026-09-23-HOS-TRIBUNAL-PAUSE.md`。

因此本轮不以“再跑一场”替代假说：只有出现能限定一个正常规则 playerbot 决策、预先定义执行指标且不与 r34 混淆的新证据，才可构建并先跑排除 lifecycle 的 execution smoke。否则保持 r32、IDLE 和现有 cohort；不得从 `interrupt_watch`、单场死亡窗口或未 dispatch 的 r34 节点反推动作/死因，更不得由 `mod-raidtest` 代打或代选目标。

## 2026-09-23 恢复：Holy Shield uptime 单变量（已关闭，0/5）

- **假说来源（只读）**：run745–781 保留事件中，圣骑士坦克动态段神圣之盾 48952 仅 4–10 次/场（覆盖率上限 18–48%），kill 与 wipe 相同；静态审计显示 `TankPaladinStrategy` 只在 `medium health` 以 ACTION_HIGH+4 推盾，被 tank assist(50) 压住。14/15 场近期 wipe 为动态段 165–215 秒内全队 ~10–15 秒级联崩溃，8/15 坦克首死。治疗蓝量已排除：首死时通常仍有 2–7k，两场 kill 均近乎耗尽仍撑过。
- **变量**：新增 `holy shield uptime` trigger（战斗中、盾不在身上且可施放）→ `holy shield` 51（高于 tank assist 50、低于奉献 52）。binary = r32 等价：playerbots `a846c3da` 去除 r34 `tribunal los reacquire` 注册 + 本变量（worktree `/tmp/mod-playerbots-tribunal-hs`，未提交）；raidtest `5c1a28f`（无 survivor-retry、无 timing telemetry）。隔离 build `/tmp/azerothcore-tribunal-retry-build` 增量 `worldserver -j4` 通过，SHA-256 `063a1416…d9941`；原 live timing binary 备份 `/tmp/wow335-worldserver-timing-before-holy-shield`。
- **执行门槛（smoke run782，排除所有 cohort）**：动态段神圣之盾 21（门槛 ≥15）、奉献 16（守护 ≥12）；515.002 秒 5-death wipe。门槛通过。
- **效果 cohort（预声明最多 7 次启动取 5 场合格）**：**0/5 DONE**。

| run | 结果 | 动态段首死 | 神圣之盾 | 奉献 |
|---|---|---:|---:|---:|
| 783 | 482.112s wipe | 188s | 17 | 13 |
| 784 | 456.029s wipe（hp_min 76%） | 197s | 17 | 12 |
| 785 | 448.439s wipe | 176s | 15 | 15 |
| 788 | 494.939s wipe | 205s | 18 | 17 |
| 789 | 465.843s wipe | 175s | 15 | 14 |

  run786（前置 roster casualty 中止）与 run787（前置 300 秒超时）为诊断，不入分母。
- **结论**：神圣之盾覆盖率已从 4–10 提到 15–18 次/场，但首死时点 175–205 秒与旧基线 165–215 秒重合，击杀 0/5。**坦克神圣之盾覆盖不是 Tribunal 瓶颈**；关闭该变量，不重开、不与 r32 1/5 合算。该改动未提交、未带回主工作树。

## 2026-09-23 远程 DPS 空转调查（只读 + telemetry smoke run790）

- **只读量化（run774–789，12 场）**：动态段 ±2 秒无伤害时间 法师 43% / 萨满 43% / 盗贼 21% / 坦克 16%；施法者空转多为站立（34%/31%），非读条、非移动、非没蓝（蓝<10% ≤1%），且 77–79% 时有活小怪。盗贼不缺能量，反而 10–32% 时间能量 ≥95。
- **vmap 两遍 LOS 探针**（施法者位置→同刻坦克位置）：空转样本 50–53% 无视线（出伤样本 14–17%）；被挡点集中在施法者 (920–930,355–360,z≈204) 对坦克 (950–960,380,z≈206)。
- **telemetry**：`tribunal ranged idle probe` 永不激活，只每秒对远程 DPS 记 attackers/adds/LOS/current/casting/mgen；binary = r32 等价（a846c3da 去 r34 注册）+ 该 probe，SHA `577a95fa…`。排除所有 cohort 的 smoke run790：474.565 秒 5-death wipe，437 行。
- **结果（有小怪存活的采样，法师 138 / 萨满 140）**：无目标 38%/32%；有目标且可见、射程内但未读条 25%/53%（可能含瞬发后 GCD，待拆）；读条 30%/7%。无目标站立中 **最近小怪不可见占 91%/83%**（多在 36 码内），attackers 为空，bot 不移动；站位集中 (930,360)。即“LOS 过滤掉候选 → 远程无目标 → 不补位”的已知共享缺陷形态。
- **框架旁证**：`EventFollowStarter=true` 使 `AttemptRunner::TickScriptedEvent` 每秒对**非战斗** bot `MoveFollow(Brann)`，该 FOLLOW 生成器会延续到战斗中；有小怪时 FOLLOW 占法师 13% / 萨满 4%，是次要来源，但属于 raidtest 代移，须单独评估。
- **下一候选（未实施）**：远程 DPS（非治疗/坦克）战斗中 attackers 为空、而 40 码内有攻击本组的 Tribunal 小怪不可见时，向坦克移动至恢复视线；执行门槛为 action 实际 dispatch，中间量为“无目标且最近小怪不可见”占比从 ~35% 降至 <15%。须与 r34（坦克专用、未 dispatch）分开记账。

### 远程补视线 r35 执行 smoke（run791–793，均排除 cohort）

- **变量**：`tribunal ranged los regain`（HoS，ACTION_RAID+4）：map 599、远程非治疗非坦克、战斗中、未读条、attackers 与 current target 均空，且 40 码内有攻击本组、对 bot 不可见的 27983/4/5 时，`MoveNear(main tank, 8)`；不选目标、不改仇恨。实际 action 写 `tribunal-ranged-los-regain` INFO。保留 `tribunal ranged idle probe` telemetry。
- **binary**：playerbots `/tmp/mod-playerbots-tribunal-hs`（a846c3da，去 r34 注册，+probe +本变量，未提交）；raidtest 首版 `5c1a28f` 下 run791/792 均因盗贼前置阵亡后共同接近停摆而 300 秒 clearing timeout（动作 0 行，与变量无关）；经用户同意改用 survivor-retry `4751ef8`（只影响前置恢复），SHA `2159cd83…`。
- **run793**：493.653 秒 5-death wipe，动态段首死 210 秒。action 9 次（6 moved=true / 3 false）。**执行门槛通过**：有小怪存活时“无目标且最近小怪不可见”法师 34%→9%、萨满 26%→13%（run790 基线 → 本场，门槛 <15%）；读条 30%→39%、7%→13%。动态段前 150 秒伤害：法师 129,970→167,440（+29%）、萨满 194,963→209,616（+8%）、盗贼 142,020→126,325（单场，不推断）。
- 下一步为独立 r35 effect cohort（binary 同上，含 survivor-retry，不与 r32 1/5 合算）。

### r35 远程补视线 effect cohort（已关闭，0/5）

binary 同 smoke（SHA `2159cd83…`，含 survivor-retry，不与 r32 合算）；run794–798 全部首次启动即合格。

| run | 结果 | 动态段首死 |
|---|---|---:|
| 794 | 505.542s wipe | 171s |
| 795 | 442.296s wipe（hp_min 83%） | 172s |
| 796 | 478.791s wipe | 206s |
| 797 | 531.924s wipe | 235s |
| 798 | 387.809s wipe | 0s（法师在首波即死于 Brann 跟随点 898,338） |

- **中间量达标**：有小怪存活时“无目标且最近小怪不可见”法师 34%→10%、萨满 26%→11%（含 793，n≈810/bot）；los-regain action 28 次（14 true/14 false）。
- **输出只小幅变化**：动态前 150 秒伤害/场 法师 132k→150k（+13%）、萨满 193k→228k（+18%），但坦克 155k→142k、盗贼 141k→122k，四人合计 621k→642k（约 +3%）。150 秒后 hit→death：Protector 15.4→11.9s、Stormcaller 20.2→10.8s（n=26/12，样本小）。
- **结论**：机制按设计执行且施法者空转显著下降，但全队总输出几乎未变、首死时点未右移，击杀 0/5。关闭 r35，不重开；它与 Holy Shield 一样只证明单项改善不足以跨过约 200 秒叠波。run798 另显示 Brann 跟随点的首波暴毙，仍记为框架偏差、未处理。

### 框架修正：EventFollowStarter 只在 starter 走动时生效（smoke run799，排除 cohort）

- **缺陷**：`AttemptRunner::TickScriptedEvent` 每秒对非战斗 bot `MoveFollow(Brann)`，该 FOLLOW 生成器延续进战斗，使施法者被钉在 Brann 身边（有小怪时 FOLLOW 占法师 11–13% / 萨满 4–6%；run798 法师首波死于跟随点 898,338）。这是 raidtest 在战斗中代移，越过“只编排与观察”边界。
- **修正**（raidtest worktree `/tmp/mod-raidtest-tribunal-r32`，基于 `4751ef8`，未提交）：仅当 `ctx.boss->isMoving()` 且 bot 不在战斗时下发跟随；否则若 bot 当前生成器是以 Brann 为目标的 FOLLOW，则 `MovementExpired()` 交还 bot AI，并记 `escort-follow-release` INFO。不影响 bot 自己的 follow（目标非 Brann）。binary = r35 + 本修正，SHA `2793375d…`。
- **run799**：前置 170.597 秒完成，gossip 0/1 于 173.252/197.472 秒到达；Brann 站定后 205.162 秒对五人各释放一次跟随；有小怪存活时 FOLLOW 法师/萨满 0%/0%（此前 11%/6%），“无目标且不可见”9%/8%；502.953 秒 5-death wipe，动态段首死 229 秒。执行门槛（有 release、FOLLOW≈0、事件照常推进）全部通过。单场不推断效果。

## 2026-09-23 装备档 cohort：heroic5gear-n5talents-v1（场景 `heroic-hos-tribunal-event-h5g`）

- **口径变更**：新阵容 `mod-raidtest-roster-heroic5gear-n5talents-v1.conf` = normal5-v1 的种族/职业/天赋/雕文/补给 + heroic5-disc-v1 的 ilvl 200 装备/宝石/附魔；刺杀盗贼武器改为 37181 Dagger of Betrayal / 37856 Librarian's Paper Cutter（heroic5 原为斧/剑，毁伤不可用）。新角色 831–835 实测 17 件全 200、天赋行数与雕文与 826–830 一致。binary 同 r35+跟随修正（SHA `2793375d…`）。**不与 normal5 任何 cohort 合算。**
- **结果**：合格 5 场 **2/5 DONE**——run800 kill（491.005s，0 死）、run804 kill（484.080s，2 死）；run801 wipe（433.683s，首死 166s）、run802 wipe（291.302s）、run805 wipe（444.429s，首死 190s）。run803 为前置 roster casualty 中止，不入分母。
- **run802 是框架回归**：本次跟随修正只在 Brann 走动时下发跟随；该场前置 recovery 长达 11.6s，治疗 832 与萨满 835 在 Brann 行走期间未满足条件，之后 Brann 站定便不再被带走，分别滞留 (1012,441)/(1037,475)，距战斗区约 100 码，治疗在首波即死。旧代码“非战斗即跟随”不会遗留掉队者。据实保留为 wipe；若剔除该框架缺陷场为 2/4。
- 动态前 150 秒全队对敌伤害（不含 802）：h5g 666k/场 vs normal5 635k/场（+5%）。

### 装备档 cohort 2（跟随修正 v2：掉队 >20 码的非战斗 bot 仍被带回 Brann；SHA `f571c0ae…`）

- **结果 3/5 DONE**：run809 kill（491.347s，0 死）、run810 kill（480.608s，0 死）、run811 kill（510.600s，1 死）；run806、run807 为 900s timeout，run808 为前置 roster casualty 中止（不入分母）。
- **两场 timeout 实为动态 wipe**：806 五人于 463–478s 全部死亡、萨满复生后存活；807 四人于 482–495s 死亡、法师存活。两场小怪事件分别在 478s/495s 后消失（事件已失败重置），但因仍有一名存活者，all-dead 判定未触发，拖到 900s。按未完成计。旧代码同样会让复生者跟随 Brann，非本修正引入。
- **跟随修正 v2 验证**：五场动态段前 30 秒无任何 bot 距 Brann 点 >60 码（cohort 1 的 run802 掉队未再出现）。
- **装备档合计**：cohort1 2/5（含 run802 框架回归）+ cohort2 3/5 = **5/10 DONE**，全部首死/崩溃点右移到 230–257s；对比 normal5 同期（Holy Shield / r35 等）0/15。两 cohort 框架版本不同，分别记账。
- **待办（框架）**：事件失败重置（小怪消失、boss state 退回）而仍有存活者时应立即判 wipe，避免 900s 超时。

### 2026-09-25 上游同步后 ilvl 200 档复测（cohort 3，0/5）

- binary：core `69f271af6`、playerbots `aabfd58f`、raidtest `f92961f`；场景 `heroic-hos-tribunal-event-h5g` 不变（未开 `MasterlessAvoidAoe`）。
- **结果 0/5 DONE**：run1032/1034/1036/1037/1038 均动态段 5 死 wipe（412–473 秒）；run1033/1035 前置 roster casualty 中止（不入分母），两次都是**盗贼**约 75 秒被 27971/27972 打死。
- **不是回归**：按 cohort1/2 同一口径（首次 27983–27985 伤害起 150 秒、831–835 对非玩家伤害），本轮 639–672k/场，旧 666k；首死在 gossip1 后 226–267 秒，旧 230–257 秒。三个 cohort 合计 **5/15**，上游合并后击杀率的差异在噪声内（0/5 在 1/3 基率下约 13%）。
- **承伤分解（动态段，4 场均值）**：Dark Rune Protector 27983 近战+顺劈+冲锋 **约 52%**，其中 **53.5% 落在非坦克**（萨满 19%、盗贼 12%、法师 12%、牧师 10%）；Stormcaller 闪电箭 13.6%；Kaddrak 注视 12.7%（不可躲）；可躲地面 AoE（Searing Gaze 6.7% + Dark Matter 4.4%）约 11%——`MasterlessAvoidAoe` 上限小，暂不作为单变量。
- 下一步候选：先量 Protector 打非坦克是 AoE 仇恨（坦克拿不住）还是坦克够不着（多门刷怪）；run749 已否定简单 TankTarget 强制优先级。

### 2026-09-25 cohort 4（前置阵亡等复活的 binary，5/7）

- run1039–1045：**5/7 DONE**（1039/1041/1042/1043/1044 kill，1040/1045 wipe），7 次启动全部合格，前置无人阵亡。与 cohort3 同配置，仅框架恢复阶段规则不同（未触发），差异视为噪声。
- **ilvl 200 档四个 cohort 合计 10/22（45%）**。判断：Tribunal 处在当前 bot 能力边缘，瓶颈是多精英同时上来时单坦克拿不住仇恨（Protector 承伤过半落在非坦克），历史 bot 层单变量均无效；暂按此记账。
