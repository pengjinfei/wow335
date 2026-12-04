# 新会话接手

更新：2026-11-13。当前工作面为英雄岩石大厅（HoS）；先读本页，再读[11-13当前批次交接](testing/HANDOVER-2026-11-13-HOS.md)。

## 当前状态

**在飞：已授权同版原入口5槽，18:06–18:07顺序注册。** realm1/2511、realm2/2489、realm3/2503、realm4/2505、realm5/2467，均为`heroic-hos-run-h5g`、同一b6df…二进制，25阵容匹配、cheat0。仅各一次，不补跑；本轮不编译。以[批次runs](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/runs.json)、[最新状态](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/status-latest.json)和[计划](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/PLAN.md)为准，下方已完成结果为历史，不能当本批次收尾。

- **最近原入口五场仍为旧版3/5，尚未稳定。** realm1/3/5通关、realm2/4在Tribunal自然wipe，独立于历史4/5。新清算版只有下述检查点，不混入原入口分母。[原入口批次](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-original-full-2026-11-13/FINDINGS.md)。
- **最新局部清算54单场已收尾：Tribunal通过，后段静态怪群wipe。** realm1/run2510于804.190秒自然团灭，牧师782.219秒首死：1.258秒内顺劈7172及两笔59152合计13821，共20993伤害。Tribunal零死亡、正常Brann离场，不把检查点混入原入口3/5。[本场实测与收尾](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-pickup-action-2026-11-13/brann-checkpoint/FINDINGS.md)。run2509的Tribunal失败及run2508重置中断独立保留。
- **38项边界、负对照、四线程构建和唯一单场已完成。** 新独立动作4次提案、2OK/2USELESS；两次OK均对齐真实清算、1312额外伤害及后续转坦克。两次当时奉献仍在冷却，仅排序/接手覆盖成立，严格优先级净收益未验收。后段离线复盘已完成，下一步建议同版原入口5场；新增批次待明确授权。
- **后段离线复盘已完成：先回原入口验证，不叠加治疗修复。** 致死来源为前段pack200/202/204；Brann检查点从1451码加入，跳过前段拉怪节点但不清除世界NPC。三场旧原入口成功记录均在前段接战这些spawn，返程无新增正伤害；本场两组施法怪只隔10.464秒接入。59152已核为Forked Lightning前向锥形，不能全部归为嘲讽漏接。建议复用同版原入口5场，新批次待授权。[完整复盘及验证范围](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-post-exit-review-2026-11-13/README.md)。
- **局部治疗移动有覆盖，不能等同全队稳定。** 22次普通移动启动、18次取得到点样本、16次后续有主坦实际治疗；其余4次缺合格到点样本，需分开看中断与采样，不全部称导航失败。保留奉献、苦修和已测安全约束。
- **其他风险独立保留。** 四场法师死于Krystallus首轮碎裂，第五场稍后死于59750；realm3有263.193秒无伤害但保持战斗标志的区间，根因未定。三场离场后未记录前段pack96/146新增正伤害，支持检查点世界状态不可直接外推原入口。

## 环境与授权边界

- 最新冻结`ws-hos-pickup-1113`，SHA-256 `b6df896f06aad9c88ab160ec6cb888dff6b607b6ea20c3cddd1ef3ac7e67ca89`；七份HoS71行及原Paladin守卫进入二进制，所有旧冻结版保留。73输入收尾一致，原入口旧提示77计数笔误按历史说明保留。
- **前次run2510的收尾历史。** 当时八库未闭合均0、无前次进程/监听，35配置及原pmon恢复，私有凭据/备份/FIFO已删，既有用户进程未处理。[独立收尾核验](investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/tribunal-pickup-action-2026-11-13/brann-checkpoint/final-verification.json)。
- 五份阵容匹配run2506、cheat0；无真实Sleep/Wake/DarkWake，最大原生事件间隔816ms。本轮边界/四线程构建/唯一场次授权已完成用完，未新增提交；离线复盘已完成；建议的同版原入口5场尚未授权/启动，无需重编。
- 四库分支/HEAD和混合改动全部保留；不得整体reset/提交或自动同步上游。编译遵循新授权，默认`MTHREADS=4`；新策略先完成针对性方案评审。
- 正常游戏规则：mod-raidtest只编排/观察，不改装备、cheat、难度或路线获取击杀。原入口`heroic-hos-run-h5g`与Brann检查点分母分别统计。

## 文档入口

- [11-13同版原入口批次：当前运行与收尾边界](testing/HANDOVER-2026-11-13-HOS.md) · [11-12设计及检查点历史](testing/HANDOVER-2026-11-12-HOS.md)
- [Boss台账](testing/BOSS-LEDGER.md) · [HoS整本](testing/bosses/heroic-hos-run/README.md) · [Tribunal](testing/bosses/heroic-hos-tribunal/README.md)
- [当前调查和逐场证据](investigations/hos-tribunal-taunt-targets-2026-11-06/README.md)
- [文档组织规则](testing/README.md) · [测试流程](testing/WORKFLOW.md) · [可迁移经验](testing/LESSONS.md) · [其他待办](testing/BACKLOG.md)
- [11-09版本历史](testing/HANDOVER-2026-11-09-HOS.md) · [本次整理前完整入口快照](testing/archive/START-HERE-2026-11-12-before-handover.md) · [旧2026-09-21入口](testing/archive/START-HERE-2026-09-21.md)
