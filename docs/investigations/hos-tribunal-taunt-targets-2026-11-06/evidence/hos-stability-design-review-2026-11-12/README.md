# HoS稳定性设计重新评估（2026-11-12）

这是设计评估和后续排序，尚不是获批实施的技术方案。**局部避险确有执行证据，但当前缺少同版、同起点、可比较的整本结果；继续按最近一条拒绝日志追加修复，未必改善整本成功率。优先校正验证口径，再检查坦克接手与治疗任务能否持续完成。** 本轮未改产品源码、配置或路线，未编译或开场。

## 先校正两个前提

11-13后续：用户确认后的同版原入口五场已完成，当前版3/5、两场Tribunal团灭，优先继续对齐护卫接手全过程。见[本批次结论](../hos-original-full-2026-11-13/FINDINGS.md)；下述“尚无同版批次”是11-12评估时状态，不再作为当前事实。

1. **4/5是历史冻结版本的整本批次，不能充当当前候选胜率。** 当前`cf733717…`版本只有run2506检查点的局部覆盖；其他版本的检查点结果不能拼成一组稳定性样本。
2. **布莱恩检查点不等于原入口整本后半段的世界状态。** 原场景仅将起点移到Brann附近，未配置前段清怪夹具；路线从最近节点加入，并跳过起点之前的任务。run2506后段实际遇到的pack96/146属于入口前段，仍存活并接战。原入口通常会先处理这些组，但每场是否清过、是否重生仍须从对应整本证据确认，不能假定两种起点完全等价。

检查点的正常战斗、伤害、LOS和移动拒绝仍是真实证据；它支持机制复现，不能单独证明新版整本退步，也不应为让检查点通关而擅自删怪/改路线。需要不同世界状态的隔离实验时另行标记，不混入正常整本分母。

入口依据：[当前检查点配置](/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/env/dist/etc/modules/mod-raidtest-scenario-heroic-hos-run-from-brann-h5g.conf)、[原入口配置](/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-raidtest/conf/mod-raidtest-scenario-heroic-hos-run-h5g.conf.dist)、[StartAlong](/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Base/Actions/DungeonRunActions.cpp:1439)、[跳过早期任务](/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Base/Actions/DungeonRunActions.cpp:1579)。

## 保留已经有用的设计

- 实际导航路径/末点复核、正常碰撞与控制规则、砸击和凝视安全约束应保留；run2506六次普通局部移动均到点并取得后续实际治疗，说明实现有价值。
- 副本机制留在playerbots，raidtest继续只编排和观察；现有PullStrategy、追敌锚点、治疗no-los目标和MovementIntent都可复用，无需新建全局战斗规划框架。
- 当前没有证据需要继续微调12/14码、增加搜索圈，或以降低安全门槛/提高全局权重换取击杀；选择器本场最高401µs也没有显示它是当前稳定性瓶颈。

## 优化空间和证据强度

| 方向 | 当前规则的缺口 | 优化原则 | 证据边界 |
|---|---|---|---|
| 拉怪与战场范围 | 已有拉回和追敌距离护栏，但主要按治疗距离限制追敌，距离内仍可能碰到邻组或隔台阶失去视线。 | 先核对现有PullStrategy和追敌入口的覆盖，维持坦克、治疗可协作的作战区域；意外接战也要能回收。 | run2506两组相隔7.477秒接战；盗贼首目标不等于已证明由某技能引怪。 |
| 坦克接手排序 | 智能选怪先比较是否持仇恨，同档未持仇恨时按最近距离，未区分其受害者风险。 | 在正常可接近范围内，优先处理实际威胁治疗/濒危队友的怪，再考虑距离和持续接手；不把召唤物一概排除。 | 坦克打近处召唤物时多只精英打萨满；具体错误换目标仍缺当帧候选/仇恨快照。 |
| 治疗补位与输出仲裁 | 待治疗目标有LOS过滤，no-los目标驱动另一条靠近链；戒律默认Shoot可在治疗暂不可用时继续入队。 | 有未完成的紧急治疗补位时，低价值输出不能仅因可施放就终止补位；可立即执行的救命治疗和机制避险仍可接管。 | 源码确认默认Shoot和POINT让位；日志中的Shoot让位无精确独立时间戳。 |
| 移动的中断与完成 | 已停步、等待归零仍可能因旧目的地在5秒内被拒绝；普通安全点只保证派发时条件。 | 到点且目标可服务才算补位完成；中断、目标失效或环境变险后重评，仍在执行的同一条移动继续去重。 | 三次停止后的duplicate_destination已直接确认；它发生在坦克/法师死亡以后。 |
| 治疗需求与可施法性 | 不可见伤员可能从施法候选消失，空目标health按100处理；有no-los需求不代表当前能施法。 | “有人需要救”与“现在能对谁施法”分别判断；补位失败时仍允许救可见伤员，避免无限走路或永久禁止输出。 | 已有no-los候选可复用；不能由单帧LOS失败解释全部8.106秒恢复间隔。 |

本轮核实到一个需撤回的归因：主坦身份取值**已经**在子类Check里去掉LOS，不能再建议重复修复，也不能沿用“主坦看不见就消失”的结论。[已更正原复盘](../tribunal-healer-smash-2026-11-12/brann-checkpoint/late-pack-review/README.md)

关键源码：[坦克同档取最近](/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Base/Value/TankTargetValue.cpp:73)、[已有追敌约束](/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Base/Actions/ReachTargetActions.cpp:73)、[戒律默认Shoot](/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Class/Priest/Strategy/DiscPriestStrategy.cpp:16)、[施法让位](/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Bot/PlayerbotAI.cpp:4686)、[重复目的地](/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Base/Actions/MovementActions.cpp:1248)。

## 调整后续顺序

**撤回“先把重复目的地作为稳定性主线”的排序。** 它可独立修复，但不能以已发生在崩盘后的缺陷替代首死问题。

1. 冻结当前候选及原入口配置，先明确下一轮同版原入口验证计划：对齐前段清怪、Krystallus首轮、Tribunal首次减员和离场后静态怪群；检查点只承担机制复现。不在本次评估中启动测试。
2. 以代表性失败选择第一个变量。若非坦克近战泄漏复现，先设计坦克接手风险排序/现有拉回覆盖；若先出现治疗补位被输出终止，则先设计角色内的补位仲裁与中断恢复。保留证据通过的避险逻辑。
3. 任何方案只改变一个可解释的行为，列明谁能中断、何时完成、无路如何回落；先小范围机制覆盖，再冻结版本做至少五场原入口整本。改变站位/节奏或夹具基线需单独记录并回归，不能复用旧4/5作为新结果。

五场是最低批量验收，不是高可靠性的统计证明。除了击杀结果，持续看首次减员原因、非坦克被多只近战同时命中的窗口、坦克治疗可达性/实际恢复间隔以及补位中断后恢复；分别统计空档的LOS、冷却、控制、引导和目标选择原因。危险源到点的6秒治疗窗口不能代替整本生存收益。

这里的调整是让原有职责持续到完成：坦克先接住危险敌人，DPS在可控范围内攻击，治疗恢复能施法的位置；角色紧急避险正常抢占。先在现有策略、取值和动作边界修正，不把所有角色套进统一停手/后退规则，不一次重写调度器。

## 本轮核验

只读核对四库分支/HEAD及产品差异，72冻结输入保持一致；修正原复盘的主坦LOS表述。没有产品实现、编译、运行或新增提交。输入与工作树证据见[verification.json](verification.json)。
