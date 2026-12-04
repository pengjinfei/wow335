# HoS收尾交接（2026-11-14）

## 先看结论

**稳定击杀目标未达到，单项回归根因未确认。用户本轮要求整理交接，当前不继续排查、编译或开场。** 产品工作树保留C1全部混合改动；最后一次运行的是留存A4旧程序，源码没有回退成A4。

| 独立批次 | 整本原始结果 | 到达Tribunal / 通过 | 口径 |
|---|---:|---:|---|
| 历史A4，11-10 | 4/5 | 4 / 4 | 历史基线，不是稳定80%胜率证明 |
| B3，11-13 | 3/5 | 5 / 3 | 治疗/移动等累计变更后的原入口批次 |
| C1，11-13 | 1/5 | 3 / 1 | 当前源码对应版本，最后无电源转换的五槽 |
| A4复测，11-13晚 | 4/5 | 4 / 4 | 原始结果保留；有电源转换，严格干净对照未接受 |

不合并这些分母、不删除失败、不将复测改写为0/5；也不把最后旧程序的4/5记到当前C1源码上。[A4历史证据](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/recall-self-full-2026-11-10/n1-runs.json) · [B3](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-original-full-2026-11-13/FINDINGS.md) · [C1](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/FINDINGS.md) · [A4复测](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/FINDINGS.md)

## 已做过什么，为什么不能宣布完成

- A4→B3冻结源码并集有20文件变化，涉及萨满碎裂准备、交怪89/凝视逃离、治疗避砸击/靠近、全局奉献、Brann离场门禁及观测。B3→C1仅9文件新增78行：全局清算isUseful守卫7行，加HoS补拉54的71行。不能把多个累计变量的结果归功或归罪于最后一项。[版本审计和可还原差异](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-version-regression-audit-2026-11-13/README.md)
- 三版15/24/24份显式源码指纹已还原匹配。A4其余9个比较路径为同HEAD/当时dirty清单支持的干净文件或不存在推断，不能冒充显式快照。共有34份基础配置与75份同槽阵容指纹一致，不代表每一帧初态/负载完全相同。
- C1中交怪89在某些受阻分支返回true，Engine记OK后结束该轮，不等于启动移动。realm5第8批法师至少14条OK，死亡前441ms才启动路径；realm1第10批萨满至少13条OK、距坦克约40.48码且无交怪路径启动。是优先隔离风险，不是唯一根因证明；成功窗口也有no_safe_path。[九窗27护卫离线复盘](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-first-contact-review-2026-11-13/README.md)
- 前段和Krystallus有独立风险。A4复测realm2坦克123.882秒被spawn126700击杀，历史A4 realm1也曾125.942秒被同一spawn击杀后恢复；故前段不全是C1引入。复测四槽通过Krystallus，仍有法师碎裂死亡，不能称散开安全已验收。
- A4复测132护卫，第7/8/10批12个完整窗口无当窗死亡，四槽之后均到Sjonnir；realm5仍有Custodian致死、后段牧师/法师及最终盗贼死亡。局部覆盖和最终kill均不等于稳定。
- 复测23:16:06进入合盖DarkWake、23:16:11恢复FullWake；当时四个成功槽在飞，realm2早已结束。最大原生事件间隔1024ms，没有对应5秒断档，**不能写成已证实world暂停5秒**。本批保守隔离为带环境限制的观察，不用来证明干净回归恢复。[电源分类](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/environment-review.json)

## 代码交接：先读清单，不要reset

[CODE-STATE：变更分组、完整文件清单及冻结程序](handover/2026-11-14-hos/CODE-STATE.md) · [四库逐文件状态/指纹](handover/2026-11-14-hos/before-state.json)

| 仓库 | 分支 | HEAD | 本轮接手时工作树 |
|---|---|---|---|
| 管理库 | `codex/post-merge-stalls-1105` | `88388713ae24380265325f49fe0f72344688df8f` | 13个tracked变更，1426个untracked文件，含证据/脚本/历史文档 |
| 核心 | `main` | `162f697b64e4cd17097218a99d9157072407809e` | MotionMaster两文件；另有pmon_total.json、sync.sh、sync.since未跟踪 |
| playerbots | `codex/post-merge-stalls-1105` | `33d334a0dd15410c238d8df993d1e9bdc091d3ab` | 18个tracked变更，另有未跟踪HoSValueContext.h |
| raidtest | `codex/hos-knockback-floor-1105` | `cfc87ac1c3560877b6826d67fb2aca4a6c3315ef` | CombatEventBus.cpp；另有AK场景conf未跟踪 |

这是整理前快照计数，新增交接文件不在其中。现有未提交源码及无关AK/共享脚本改动全部保留，未重排/重构产品代码。三个产品库完整`git diff --binary HEAD`已落盘；**HoSValueContext.h不在普通diff中，另存原字节副本**。patch是归档，不应再次套到已有改动的当前工作树。当前大量证据仍未跟踪，只复制HEAD或重新clone无法复原这份工作现场；本轮未自动add、commit、push、fetch或创建stash。

## 运行现场和授权

- 本轮只离线整理/本地只读核验，不重建MySQL凭据、不查询/写入数据库，不启动服务、构建或新增测试场次。
- 最后数据库收尾证据为11-13 23:35:14：八库未闭合0、端口和本轮server/relay/caffeinate退出，35配置与五个pmon恢复，74输入及产品diff保留；私有凭据/备份/FIFO已删除。**这是上次时点的核验，不冒充本轮数据库实时查询。** [独立收尾](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/final-verification.json)
- 此前编译/单场/五槽授权均已用完。用户本轮仅要求交接，不构成续跑授权；旧“下一步”是建议，不是开场指令。
- 后续若用户继续：先确认目标版本和待验证单变量，再完成实时预检。选择A4对照需旧程序+旧路线/旧logger，并记录禁用自动数据库更新/建库的子进程覆盖；不能拿旧exe读当前路线后声称精确复现A4。持续开盖/接电及电源记录需要核验，不能仅凭caffeinate存在认定无转换。
- 不改变装备/cheat/难度、预清NPC、缩减场景或同步上游换取击杀。mod-playerbots在正常规则内决策；mod-raidtest只编排/观察。构建须新授权，默认`MTHREADS=4`。

## 尚未做的事与建议恢复顺序

1. 交怪受阻恢复方案、仅停用C1交怪89入口的隔离候选：**均未实施，后者也未完成设计评审**。不把本轮文档整理记作修复。
2. 先复核代码分组与证据，明确下一轮是补齐干净A4对照，还是评审一个有边界的回退变量；暂不继续叠加治疗/避险权重。原建议是新独立A4五槽，须用户新授权，不补本批失败。
3. 若之后验证一个变量，当前C1与A4组合差异要分开，不整体reset，也不一次撤除交怪、凝视、治疗、奉献和门禁后宣称某项有效。前段、Krystallus、Tribunal、后段分别验收。

## 可复制的新会话开场

```text
接手 /Users/nowcoder/IdeaProjects/github/wow335 的HoS任务。
先读 docs/START-HERE.md，再读 docs/testing/HANDOVER-2026-11-14-HOS.md
和 docs/testing/handover/2026-11-14-hos/CODE-STATE.md，逐库核对工作树。
稳定目标未达到：A4历史4/5、B3 3/5、当前C1 1/5；A4复测原始4/5有电源转换，独立保留。
当前源码仍为C1混合改动，未跟踪HoSValueContext.h也要保留；不要reset或套用归档patch。
本次先离线核对交接及待验证单变量，不编译、开场、同步上游或改变装备/cheat/难度。
旧运行/构建授权已用完。任何新执行先按用户当前授权，不能把历史“下一步”当授权。
```

[11-13交接历史](HANDOVER-2026-11-13-HOS.md) · [本轮整理校验](handover/2026-11-14-hos/verification.json)
