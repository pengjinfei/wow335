# 新会话接手

更新：2026-11-13。当前工作面为英雄岩石大厅（HoS）；先读本页，再读[11-13交接](testing/HANDOVER-2026-11-13-HOS.md)。

## 当前状态

**当前C1最后无电源污染的原入口五槽仍为1/5。留存A4本轮原始4/5、Tribunal 4/4，但受合盖电源转换影响，严格干净对照未接受。** 五场均自然闭合，无在飞场次，不改写任何原始终态、不补跑或混合分母。[本轮结果与环境限制](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/FINDINGS.md)

- A4本轮realm1/3/4/5通关，realm2前段151.110秒wipe。23:16:06合盖进入DarkWake、23:16:11恢复FullWake；四个成功槽当时在飞。最大原生事件间隔1024ms，未见对应5秒断档，不能据此证明环境等价或把全部局部取证丢弃。
- 前段风险在A4已存在：本轮realm2坦克123.882秒被spawn126700击杀，历史A4 realm1也曾125.942秒被同一spawn击杀后恢复。本次失败在电源转换前结束，不能归因于后来的电源事件。
- 四槽共132护卫，第7/8/10批到下一护卫批生成前12个完整窗口无玩家死亡；realm5最后一批之后仍有Custodian致死萨满，后段牧师/法师及最终盗贼另有死亡。通关不等于安全散开/零死亡，更不能单独确认交怪89为根因。
- **下一步先做无电源转换的独立A4五槽对照，暂停叠加修复/权重。** 保持开盖、接电；新的整批须新运行授权，不补本批。若取得干净对照，再评审仅停用当前C1交怪89入口等最小隔离候选；尚未实施。
- [版本回归审计](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-version-regression-audit-2026-11-13/README.md)已还原15/24/24份显式源码指纹。历史A4 4/5、B3 3/5、C1 1/5独立保留；共有34基础配置与75份同槽阵容一致，单项因果仍未确定。

## 环境与授权边界

- 本轮仅复用`ws-hos-recall-self-target-1109`，SHA `300b77b72ab5391d8720093de0c0ad43e1c8074154a7c7ec8a00a2a1958a6594`，配隔离A4旧路线/旧logger。子进程环境覆盖路线目录并关闭数据库自动更新/建库，五服启动验证通过；无编译、源码回退或策略/装备修改，未提交。
- [23:35:14独立收尾](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/final-verification.json)：八库未闭合0、端口及本轮server/relay/caffeinate退出；35配置、五个pmon原状态恢复；74输入与产品完整差异/四库HEAD保留；私有凭据/备份/FIFO已删除。25阵容匹配历史A4，实际cheat0。
- 本轮五场授权已完成用完，无补跑。后续构建/开场按新授权，需构建时默认`MTHREADS=4`；不自动同步上游、改变装备/cheat/难度或reset混合改动。mod-playerbots负责正常规则内策略，mod-raidtest只编排/观察。

## 文档入口

- [11-13交接](testing/HANDOVER-2026-11-13-HOS.md) · [本轮A4原始结果/限制](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/FINDINGS.md) · [当前C1无电源污染1/5](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/FINDINGS.md)
- [Boss台账](testing/BOSS-LEDGER.md) · [HoS整本](testing/bosses/heroic-hos-run/README.md) · [Tribunal](testing/bosses/heroic-hos-tribunal/README.md)
- [当前调查](investigations/hos-tribunal-taunt-targets-2026-11-06/README.md) · [九窗护卫离线复盘](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-first-contact-review-2026-11-13/README.md)
- [收尾前入口](testing/archive/START-HERE-2026-11-13-before-a4-control-closure.md) · [收尾前交接](testing/archive/HANDOVER-2026-11-13-before-a4-control-closure.md) · [11-12历史交接](testing/HANDOVER-2026-11-12-HOS.md)
- [文档规则](testing/README.md) · [测试流程](testing/WORKFLOW.md) · [经验](testing/LESSONS.md) · [其他待办](testing/BACKLOG.md)
