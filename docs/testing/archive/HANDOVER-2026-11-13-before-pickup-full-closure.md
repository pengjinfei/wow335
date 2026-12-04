# HoS当前交接（2026-11-13，已收尾）

**当前在飞批次：用户已授权同版原入口realm1–5各一场，无重编/补跑。** realm1/2511、2/2489、3/2503、4/2505、5/2467均已注册，25阵容指纹匹配、cheat0，同一b6df…冻结二进制。[计划与输入](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/PLAN.md) · [运行清单](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/runs.json)。下方结论为前次已完成证据；当前须跟进全部自然终态，不能重复派发或提前恢复运行配置。

**本版原入口3/5通关，尚未稳定；五场全部自然闭合。** 不能沿用历史4/5作为当前候选成功率，也不能把差异归因于单个修复。

## 最新离线结论：Brann返程未清前段包，下一步回原入口

run2510首死三来源按spawn_id归入前段pack200/202，随后pack204也加入。检查点日志从1451码加入路线，NextItem跳过更早包节点而没有清除NPC；“2030码”只是返程进度。三场旧原入口成功样本中，同8个spawn均先在前段接战，正常离场后没有新增正伤害，支持原入口世界状态不可由检查点返程直接替代；NPC死亡未全采，仍不拿最后伤害冒充击杀确认。

本场pack200→202首次接战仅10.464秒，旧原入口成功场为56.006/77.986/79.426秒；成功场也存在邻怪加入，不描述为绝对分包。牧师775314ms为恢复LOS靠近，778532ms从Warrior25后退5码，落点采样已到；新包在移动附近加入。59152本地DBC为Forked Lightning前向锥形、非链式弹跳，不能把顺劈/锥形多人伤害全归嘲讽漏接；无朝向/完整仇恨，暂不推导确定安全点或提高自疗权重。[四归档复盘与边界](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-post-exit-review-2026-11-13/README.md)

下一步建议[同版原入口5槽验证](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-post-exit-review-2026-11-13/NEXT-VALIDATION.md)，复用b6df…二进制、原阵容/路线/cheat0，不重编、不预杀NPC或修改检查点来获取击杀。新批次尚未授权/启动，旧3/5和检查点分母不变。本轮纯离线，四库产品差异及73冻结输入保持原值，无新增提交。

## 最新实测：局部清算54构建完成，后段怪群仍失败

用户明确授权38项边界/负对照、MTHREADS=4增量构建及唯一realm1原Brann单场，均已完成。新二进制ws-hos-pickup-1113，SHA-256 b6df896f06aad9c88ab160ec6cb888dff6b607b6ea20c3cddd1ef3ac7e67ca89；四个候选方法符号齐全。38项通过，负对照按预期not HoS失败；服务替身不等于技能集成测试。

realm1/run2510/attempt1788429733，16:11:49–16:25:14，804190ms自然wipe、5人5死亡。Tribunal零死亡，正常Brann离场区间608233–657359ms；后段2030码采样附近牧师782219ms首死，1258ms内42724伤害7172及两笔59152共13821，总20993。RD在782142ms只命中23，未覆盖伤害来源25/32/29；不据此认定放宽RD能防止顺劈/法术爆发。[全场复盘与证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-pickup-action-2026-11-13/brann-checkpoint/FINDINGS.md)

新动作4提案、2OK/2USELESS，两次OK分别360433/480369ms对170/205施放真实清算，额外伤害各1312，后续采到坦克受害者；同轮54在52/27之前执行。两次奉献当时均仍冷却，缺少同帧双方均可施放的净收益对照，不因阶段通过宣布稳定。局部治疗5启动、4到点/后续主坦治疗，另有16次no_safe_intersection及3次smash控制中movement_blocked，独立保留。

16:26:09独立核验八库0、端口/专用进程消失、35配置/pmon/73输入恢复，私有凭据/FIFO已删；无睡眠，最大事件间隔816ms。[独立收尾](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-pickup-action-2026-11-13/brann-checkpoint/final-verification.json)。本轮授权用完，无补跑/提交。下一步先离线按spawn_id对齐后段静态怪群、牧师移动/治疗及混合伤害链；旧原入口3/5不变。

## 实施阶段历史（后续构建/实测见上）

用户同意候选后，仅七份HoS源码新增71行。新触发器在英雄HoS/Tribunal进行中、圣骑坦克当前近身护卫追同队非坦克且技能可用时提案54；新动作独立名称，取目标与Execute前重新核对局部范围，再走原清算规则。保留RD55、全局27、奉献52及所有避险，不改核心/raidtest/路线/阵容/cheat。[实施差异与核验](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-pickup-action-2026-11-13/README.md)

1453份模块源码仅七份变化，其他1446指纹一致；去掉新增段后七文件逐字恢复起点。模块C++规范、新增段clang-format、Python检查及git diff --check通过，独立只读审查未见确认缺陷。38项真实方法边界夹具/负对照已准备，**未编译执行、未构建worldserver或开新场**，不能写成测试已通过或整本已稳定。旧b2e9…二进制仍是上轮已测版，无本轮新行为。

下一步需明确授权小型边界编译/运行、MTHREADS=4服务器构建及唯一原Brann检查点；先核对重置余量。独立动作只接一只，奉献延后与后续冷却/持续仇恨风险仍须验收。四库HEAD和混合改动保留，无新增提交，原入口旧版3/5不变。

## 最新离线排查：清算提案未被轮到

run2509首死前408987–409633ms动作轮次内，行58159 lose aggro触发、58167 PUSH清算27，58184奉献52 OK；整轮未检查清算，原生奉献409351ms早于首死587ms。引擎按相关性出队、一个成功后break；RD55当时chosen=0，说明首次接手空档由选择门槛与低优先级入口共同形成，不能再写“未触发清算”或把本窗口归因新isUseful拒绝。

7归档222护卫（首失前168）离线对照：RD合法但outside_melee的采样160条，新清算PUSH轮216个，其中66轮未检查清算便有其他OK（RD18、奉献16）；成功场也有同类，不全计为故障或因果收益。run2508第8波RD只中旧护卫212及新217/218，随机3目标不是全波确定覆盖；保留RD近战与提前接手池约束。[完整对照与证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-rd-gap-review-2026-11-13/README.md)

下一单变量[待评审候选](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-rd-gap-review-2026-11-13/RECOMMENDATION.md)：仅HoS当前近身护卫仍追同队非坦克、清算可施放时提案54，低于RD55/避险，高于奉献52/换目标50。复用现有清算及已持有USELESS守卫，非HoS27、RD门槛、治疗/移动/奉献逻辑不变；只有候选，未实施。单体接一只不保证救全波，延后奉献与后续冷却须验收。本轮纯离线，无数据库、服务器、编译、新场次或提交，四库产品差异和72输入保留。

## 最新同版单场：重置窗口外仍在Tribunal团灭

用户授权唯一新增realm1单场，复用原二进制，无重编。run2509/attempt1788429732，14:29:20–14:37:02，462255ms自然wipe、5人5死亡。法师409938ms被213/215/214三护卫在1ms内普攻14740击杀，未离场、未覆盖后续怪群。本场是有效战斗失败，检查点不进入旧版原入口3/5分母。[逐场复盘](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-hor-useful-2026-11-13/brann-after-reset/FINDINGS.md)

死前最近两次采样RD/HoR冷却及GCD均0，RD技能严格检查255=SPELL_CAST_OK，但候选outside_melee/current_target、chosen=0，effect_pool=5；不能再仅归因冷却浪费。三只护卫原追萨满，法师42917后才出现三笔致死普攻，转向确切触发缺连续仇恨/光环证据。下一步先离线对照成功场的RD门槛、三目标效果池和清算调度空档，形成单变量候选，不直接加场/叠加权重修复。

30护卫，3次护卫清算均同帧对法师且有67485/后续转坦克；6条USELESS均有附近持有样本，仍缺自身reason/app_ms，严格机制验收有限。局部治疗7启动、6到点、5后续主坦治疗，无生存净收益对照。启动重置余量77454秒；无真实睡眠，最大原生间隔779ms。14:38:16独立核验八库0、专用进程/端口清空、35配置/pmon/72输入恢复，私有凭据/FIFO已删。[独立核验](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-hor-useful-2026-11-13/brann-after-reset/final-verification.json)。本次唯一新增场次授权用完，无补跑/提交，四库HEAD及产品差异保留。

## 前次清算版检查点：重置中断，整场不计策略胜负

四线程构建`ws-hos-hor-useful-1113`完成，SHA-256 `b2e9b256172a8674eeb94c881cd67a3f3a7608a0fcae7efc0b83af2ff0ce11a2`。realm1/run2508/attempt1788429731原Brann单场，Tribunal零死亡并正常离场；后段萨满696020ms死亡，21169恢复，随后五人继续。900383ms五人满血脱战，900413–900414ms五人存活同步传出map599，900422ms框架按有过死亡+全员离图记wipe。重置表推进次日12:00、核心全局Reset立即传墓地与时刻高度吻合，保留DB原值但排除整场战斗胜负。场景实际时限4500秒，不是900秒timeout。[完整实测与审计](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-hor-useful-2026-11-13/brann-checkpoint/FINDINGS.md)

33只护卫的3次清算均对非坦克、有67485伤害1312并后续转坦克；5条USELESS中2段有已持有护卫样本和零冷却，方向吻合但无自身reason/app_ms，严格机制验收有限。五份阵容匹配run2506、cheat0；无睡眠，最大事件间隔832ms。八库/35配置/pmon/72输入和专用进程均收尾，凭据/FIFO已删。本次构建与唯一场次授权用完，无补跑；下一场无需重编，先核对instance_reset覆盖预算，再遵循新场次授权。

## 版本与结果

二进制`ws-hos-healer-smash-1112`，SHA-256 `cf73371765ea32c954d0bcad165e613fb02242c4b14d4c71781b43c93993dd7f`。原入口`heroic-hos-run-h5g`、Heroic、同档五人、cheat0；25份阵容与run2506匹配。

| realm / run | 终态 | 时长（秒） | 死亡角色 / 事件 |
|---|---|---:|---:|
| 1 / 2507 | kill | 2435.185 | 2 / 2 |
| 2 / 2488 | Tribunal wipe | 1958.999 | 5 / 8 |
| 3 / 2502 | kill | 2558.603 | 3 / 6 |
| 4 / 2504 | Tribunal wipe | 1867.812 | 5 / 8 |
| 5 / 2466 | kill | 2265.696 | 1 / 1 |

[完整结论与下一步](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-original-full-2026-11-13/FINDINGS.md)、同目录PLAN.md、runs.json、analysis.json及各realm归档构成证据。不同realm可能具有相同run编号或角色GUID，引用时必须带realm。

## 当前主线

**代码状态：清算候选已获同意、实施并构建实测。** 仅PaladinActions.h/cpp新增7行，14项实际方法边界测试及旧类负对照通过；原isPossible/Execute、工厂和替代链未改。检查点结果及当前授权以上一节为准，旧原入口3/5不变。[实现阶段证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-hor-useful-2026-11-13/README.md)

1. [护卫接手五场离线对照](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-handoff-review-2026-11-13/README.md)已完成，159只护卫的44次清算中9次同帧已打坦克，无67485，仍消耗冷却；成功场也有再次转向。已同意实施[清算动作实时isUseful守卫](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-handoff-review-2026-11-13/RECOMMENDATION.md)，已持有则USELESS，避免isPossible拒绝后继续消耗RD；实施证据见本节首段。realm4首次接触过晚独立保留，不承诺一项同时修复两场。realm2死亡前坦克伤害应为2587，旧2905误含死亡后318，已更正原批次文字，原始列表保留。
2. 局部治疗移动22启动、18次有6秒内到点样本、16次后续有主坦实际治疗；不能将缺样本全记失败或把时间关联当生存净收益。保留奉献、苦修、现有安全约束，不直接调整全局权重。
3. Krystallus首轮法师4/5死亡、第五场稍后被59750击杀，但五场都继续到后续；Maiden三场盗贼减员，另作风险线。realm3有263.193秒无伤害但保持战斗标志，后来正常恢复通关，等待根因尚未定性。
4. 三场正常Brann离场后未记录前段pack96/146新增正伤害；不能把NPC最后受击当击杀确认。along因往返重叠可在前段跳到返程节点，不能据其判断遭遇阶段；以Boss事件和正常离场链为准。

## 收尾与授权

[独立核验](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-original-full-2026-11-13/final-verification.json)：八库未闭合均0，无本轮服务器/relay或监听；35原配置、五个pmon原状态恢复，72输入无漂移，私有凭据/配置备份/FIFO已删除。用户既有caffeinate未处理。

实际冻结72项已经包含五份完整场景，控制器人类提示的77为重复计数笔误，执行过的控制器未事后改写。原生事件最大间隔1.008秒，运行区间无Sleep/Wake/DarkWake。

**原五场、后续四线程构建及两次分别授权的唯一检查点均已完成用完，无在飞场次。** 后续未再改7行候选或新增提交，四库HEAD与混合改动保留。最新收尾见本页首节及新检查点独立核验；局部清算54已完成边界/构建/唯一检查点及后段离线复盘；下一步建议同版原入口5场，新增批次待明确授权。

## 四库与旧证据

- 管理库`codex/post-merge-stalls-1105` / `8838871`。
- 核心`main` / `162f697b6`。
- playerbots`codex/post-merge-stalls-1105` / `33d334a0`。
- raidtest`codex/hos-knockback-floor-1105` / `cfc87ac`。

HEAD不是全部已测源码，产品完整差异与run2506归档匹配。历史设计/检查点见[11-12交接](HANDOVER-2026-11-12-HOS.md)；此前主坦LOS基类误读已更正，实际子类已去掉LOS过滤，不重复修复。
