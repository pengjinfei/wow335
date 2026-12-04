# 新会话接手

**本轮A4五槽对照已获授权，预检通过，正在启动。** 复用留存4/5完整程序及隔离旧路线，最多五次原入口派发，无编译/源码回退；本批未闭合前不报胜率。旧C1的1/5与历史4/5分别保留。[本轮预声明](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/PLAN.md)

更新：2026-11-13。当前工作面为英雄岩石大厅（HoS）；先读本页，再读[11-13交接](testing/HANDOVER-2026-11-13-HOS.md)。

## 当前状态

**最新同版原入口固定五槽为1/5，五场均已自然闭合，尚未稳定。** realm3/run2503完成Sjonnir；realm2前段怪群、realm4 Krystallus、realm1/5 Tribunal自然wipe。原入口旧版3/5、历史4/5和Brann检查点分别保留，不合并分母，不以五场差异证明某项改动造成回退。[逐场结果与下一步](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/FINDINGS.md)

- 三个到达Tribunal的槽共99只护卫，新动作14提案、12OK/2USELESS；12OK均有真实62124/67485及后续坦克受害者样本。动作可执行，仍不足以保证全波接手。
- **4/5→3/5→1/5版本回归审计已完成，暂停继续叠加交怪恢复/权重。** 三版源码显式指纹15/24/24全部还原匹配；三批共有34份基础配置一致，75份阵容同槽指纹一致。4/5之后已加入交怪/凝视/治疗/全局奉献等行为，3/5之后另增全局清算守卫7行和局部54的71行。下一步复用留存4/5完整二进制及旧路线，先做固定五槽原入口对照；无须先编译，不覆盖当前工作树。运行计划已写明，尚未授权/启动；五场不能证明单项因果。[审计、候选隔离与运行计划](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-version-regression-audit-2026-11-13/README.md)
- 前段怪群也是独立风险：realm2八个pack200/202/204 spawn在13.075秒内加入后wipe；realm3更在2.013秒加入、坦克死亡后恢复。不能再把混群只归因Brann检查点。拉200包后多次reach pull/FAILED的具体分支待离线确认。
- Krystallus四槽到达，realm4首轮碎裂法师/萨满同死、后续牧师死亡，最终wipe；realm1/3另有侧边杂兵死亡。旧版法师4/5首轮死亡不沿用为本批事实。
- realm3正常Brann离场、同八个前段spawn在Tribunal开始后无新增正伤害，最终3名角色/4次死亡通关；其余四槽未覆盖正常返程。最后伤害不视为NPC死亡确认。
- 普通局部治疗移动18启动/14有到点样本/14后续主坦治疗，缺样本不全算导航失败。一个新窗口清算先于635ms后奉献，仍缺同帧奉献predicate和生存净收益对照。

## 环境与授权边界

- 本轮复用`ws-hos-pickup-1113`，SHA-256 `b6df896f06aad9c88ab160ec6cb888dff6b607b6ea20c3cddd1ef3ac7e67ca89`；无重编、新策略、装备/cheat/难度/路线改动或补跑，未新增提交。
- **无在飞场次。** 18:48:29独立核验八库未闭合均0、端口与自启进程退出，35原配置/五个pmon恢复，73冻结输入和产品差异不变，私有凭据/备份/FIFO已删；既有用户进程未处理。[独立核验](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/final-verification.json)
- 25份阵容匹配、cheat0；运行期真实Sleep/Wake/DarkWake为0，最大原生事件间隔819ms。五场新增授权已完成用完；下一项为旧4/5版原入口对照，运行计划待新授权，不自动开场或编译。需构建时遵循新授权、默认`MTHREADS=4`。
- 四个独立Git仓库分支/HEAD与混合改动保留，不整体reset/提交或自动同步上游。mod-playerbots在正常规则内决策，mod-raidtest只编排/观察；新单变量策略先评审。

## 文档入口

- [11-13当前交接](testing/HANDOVER-2026-11-13-HOS.md) · [最新五场证据](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/FINDINGS.md)
- [Boss台账](testing/BOSS-LEDGER.md) · [HoS整本](testing/bosses/heroic-hos-run/README.md) · [Tribunal](testing/bosses/heroic-hos-tribunal/README.md)
- [当前调查](investigations/hos-tribunal-taunt-targets-2026-11-06/README.md) · [清算54候选与检查点](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-pickup-action-2026-11-13/README.md)
- [旧版原入口3/5](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-original-full-2026-11-13/FINDINGS.md) · [检查点世界状态复盘](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-post-exit-review-2026-11-13/README.md)
- [11-12历史交接](testing/HANDOVER-2026-11-12-HOS.md) · [本次收尾前完整入口](testing/archive/START-HERE-2026-11-13-before-pickup-full-closure.md) · [本次收尾前完整交接](testing/archive/HANDOVER-2026-11-13-before-pickup-full-closure.md)
- [文档规则](testing/README.md) · [测试流程](testing/WORKFLOW.md) · [经验](testing/LESSONS.md) · [其他待办](testing/BACKLOG.md)
