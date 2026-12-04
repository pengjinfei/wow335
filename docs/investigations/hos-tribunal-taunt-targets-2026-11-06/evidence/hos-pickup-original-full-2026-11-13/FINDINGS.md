# 局部清算54同版原入口五场：1/5，尚未稳定

2026-11-13，18:06:17–18:47:55。固定realm1–5各一次，五场均自然结束，无补跑、重编或中途改策略。这个1/5独立于旧二进制原入口3/5、历史4/5和Brann检查点，不合并分母，也不以五场差异证明单项改动导致回退。

| realm / run / attempt | 终态 | 秒 | 死亡角色 / 事件 | 最终失败或完成阶段 |
|---|---|---:|---:|---|
| 1 / 2511 / 1788429734 | wipe | 2013.636 | 5 / 7 | Tribunal，先失萨满 |
| 2 / 2489 / 1788429712 | wipe | 399.722 | 5 / 6 | 原入口前段静态怪群 |
| 3 / 2503 / 1788429726 | kill | 2470.676 | 3 / 4 | 正常Brann离场，Sjonnir完成 |
| 4 / 2505 / 1788429729 | wipe | 829.329 | 5 / 6 | Krystallus |
| 5 / 2467 / 1788429690 | wipe | 1922.287 | 5 / 6 | Tribunal，先失法师 |

原始终态见[runs.json](runs.json)，角色死亡与伤害见[全场解析](analysis.json)及各realm的death-review.json。realm3的3表示不同死亡角色，四次死亡包含法师两次，末战盗贼2401950ms死亡；不能写成零死亡通关。其终态为`boss state completion`，不是拿最后一笔Boss伤害当击杀。

## 被测条件和环境

沿用既有`ws-hos-pickup-1113`，SHA-256 `b6df896f06aad9c88ab160ec6cb888dff6b607b6ea20c3cddd1ef3ac7e67ca89`。`heroic-hos-run-h5g`原入口、Heroic、heroic5gear-n5talents-v2、cheat0、原路线与4500秒时限不变。25份阵容指纹匹配；二进制实际进程来源见[runtime-provenance.json](runtime-provenance.json)。未预清怪、改变重置表、装备、难度或使用框架处理机制。

[预声明计划](PLAN.md)、[冻结输入](inputs.json)、[四库和35配置起点](before-state.json)、[重置预检](initial-reset-checks.json)、[五份派发前重置检查](realm1/dispatch-reset-check.json)及同名realm2–5文件保留完整边界。五槽派发前均有完整预算，仅五条`raidtest run ... --attempts 1`，无提前停止/替换。服务器顺序启动后并行运行，诊断负载与并发形态保留；不声称不同批次性能等价。

18:48:29独立收尾通过：八库未闭合0，45000–45007无监听，自启五个服务器、五个relay和caffeinate已退出；35份原配置、五个pmon状态恢复，73冻结输入和三个产品库完整差异不变，四库分支/HEAD不变。私有凭据、配置备份和FIFO已删除，未处理用户既有进程。[独立核验](final-verification.json)。运行区间真实Sleep/Wake/DarkWake为0，原生事件最大间隔819ms；四个wipe均保留为战斗失败。[睡眠审计](system-sleep-audit.json)

## 清算动作有真实覆盖，但不能代表全队稳定

三个到达Tribunal的槽共99只27983护卫。新动作14次提案，12OK/2USELESS；12次OK均在日志区间内唯一对齐真实62124、同帧67485正伤害和非坦克受害者样本，随后均有坦克受害者样本。各realm为1：5OK，3：3OK/1USELESS，5：4OK/1USELESS。[汇总与逐次对齐](pickup-summary.json)、各realm的pickup-action-windows.json及guard-chains.json.gz。

其中11次前次奉献施放间隔不足8秒；新增realm3/1607230ms窗口：奉献前次施放已过去23.603秒，同轮PUSH54/52/27，先成功54，635ms后奉献实际施放。说明出现了比前次“奉献仍冷却”更接近竞争验收的样本，但同一帧没有奉献自身predicate TRACE；可用性仍含推断，没有配对反事实或生存净收益证明。[该窗口原始队列与限制](realm3/pickup-consecration-window.json)。USELESS仍缺自己的原因/精确app_ms，不能把附近已持有样本当直接分支证明。

局部普通治疗移动18启动、14有6秒内到点样本、14有后续主坦实际治疗；缺样本不全等于导航失败，也不把重叠观察窗当独立生存收益。pmon保留各槽实际Trigger/Action计数与耗时；Action计时不涵盖全部isUseful/触发检查，不宣称性能等价。

## 仍然失败在哪里

**Tribunal：高优先级只覆盖“当前近身目标”，仍漏掉更早的首次接触。** [三场首次阶段减员对照](tribunal-first-loss-comparison.json)均显示不同的接手空档，不把三个案例都归为冷却或治疗权重：

- realm3/第7波：1723083ms三护卫314/315/316同毫秒普攻15500，加上此前凝视568，法师1723084ms死亡，死前10秒无实际治疗。1722588ms三护卫还在追萨满，未进坦克attackers、14.31码且guard_los=false，当前目标为旧313；清算0冷却也不使当前近身候选成立。314首次真实清算/坦克伤害到1723861ms，已晚777ms。转向法师的确切仇恨触发未采，不能据此声称某个法术独立致死。
- realm5/第8波：法师1850970ms死亡，死前10秒普攻20592、顺劈1249、凝视1206，实际治疗10993。护卫366到1850467ms虽有LOS，但仍未进attackers，当前372；首次RD命中1851739ms、坦克正伤害1851859ms，分别晚769/889ms。不能继续只解释成治疗没有执行。
- realm1/第10波：萨满1980484ms先死，死前10秒普攻11351、凝视1157、实际治疗0。护卫364未记录嘲讽，首次坦克奉献伤害1984814ms，晚4.330秒；此前current356/363、outside_melee，后变teammate_range。坦克到萨满36.58码且LOS=false只说明坦克视线，不能拿它冒充牧师到萨满的LOS证据。

**前段静态怪群：原入口本身也能混群。** realm2八个pack200/202/204 spawn在348491–361566ms内接入，盗贼2.485秒内顺劈5507及两笔59152合计20362，萨满0.608秒内三笔59152共21661，随后团灭；致死施法者当时仍以坦克为目标，不能全记成嘲讽漏接。realm3同八spawn更在342386–344399ms接入，374921ms坦克死亡，后来恢复并完成整本。原入口不能保证分包。[五槽精确spawn对照](pack-comparison-current.json)

realm2日志明确`pull item=8 along=200`，随后多轮`reach pull OK / pull action FAILED`，请求目标32未记录坦克的原生施法命中。六次真实36936与recall-action顺序配对所得时钟偏移12915ms，各对相差≤1ms；但拉怪动作的现有日志锚点区间较宽，FAILED没有直接原因/动态技能名，尚不能定性为某个距离分支bug。[拉怪链和时钟限制](realm2/pull-clock-review.json)。下一轮离线须核对动态拉怪技能、范围和接近回落，不能直接删除邻怪或改测试路线来获得击杀。

**Krystallus：仍有独立机制/杂兵风险。** 四槽实际到达，realm4首轮746076ms碎裂使法师承受16137、萨满承受13852并于下一毫秒同时死亡，牧师766970ms又被61547击杀，最终wipe。realm1萨满首死于858956ms的Controller27966普攻，在首轮碎裂861200ms之前；realm3法师805042ms被Shardling27973击杀，已晚于首轮719345ms；realm5该阶段无死亡。不能照抄旧版“法师4/5首轮碎裂死亡”作为本批结论。[未改历史解析器的四槽碎裂复盘](first-shatter.json)

realm3正常Brann item39对话位于2108503–2233665ms宽时钟区间，不能编造精确离场毫秒。八个相关前段spawn在该槽首次Tribunal召唤之后已无新增正伤害，正常返程也没有该来源新增伤害；不把NPC最后伤害冒充死亡确认。其余四槽未正常离场，后段覆盖写为未覆盖，不用零计数冒充安全。

## 下一步

停止叠加实战和权重修复，先用现有归档离线对齐第7/8/10波：新护卫从生成、进入视线/attackers、切为current，到普通普攻与实际接手之间为何存在空档；同时核对坦克/被追者的移动、治疗目标LOS和伤害范围。重点从“当前目标提案优先级”移到“波次首次发现、合法目标选择、持续可见阵型”，完成单变量方案后再评审，不绕过正常LOS、施法或RD效果池。

前段拉怪范围/接近回落、Krystallus碎裂与侧边杂兵作为独立风险保留，不与Tribunal一起盲改。新增代码/构建/场次均未执行；本轮五场授权已全部完成用完，无补跑或新增提交，混合改动全部保留。

解析器历史对照和异realm映射自检见[analysis-selfcheck.json](analysis-selfcheck.json)、[mechanics-selfcheck.json](mechanics-selfcheck.json)；收尾边界自检见[closure-selfcheck.json](closure-selfcheck.json)。最终归档完整性和SHA清单见[verification.json](verification.json)。
