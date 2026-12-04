# HoS当前交接（2026-11-13，A4对照五槽收尾）

**A4本轮原始4/5，四个到达Tribunal的槽全部通过；存在合盖DarkWake/FullWake转换，严格干净对照未接受。当前C1最后无电源污染五槽仍为1/5。** 不混分母、不替换本轮失败、不以四个成功直接宣称恢复稳定。[本轮完整结果/环境限制](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/FINDINGS.md) · [预声明](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/PLAN.md)

| realm / run | 原始终态 | 秒 | 不同死亡角色 / 事件 |
|---|---|---:|---:|
| 1 / 2512 | kill | 2476.395 | 3 / 3 |
| 2 / 2490 | 前段wipe | 151.110 | 5 / 5 |
| 3 / 2504 | kill | 2290.720 | 1 / 1 |
| 4 / 2506 | kill | 2258.678 | 1 / 1 |
| 5 / 2468 | kill | 2224.163 | 4 / 4 |

## 事实、限制和下一步

22:53:28–23:34:44，五场自然结束、无补跑。23:16:06合盖进入DarkWake，23:16:11恢复FullWake，当时realm1/3/4/5在飞，realm2早已失败。最大原生事件间隔1024ms，没有相应5秒断档；不等同于证实world暂停5秒，也不能声称与无转换批次条件相同。原始4/5完整保留，按事前协议将环境限制单列，不用于严格稳定性回归验收。[环境分类](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/environment-review.json)

前段realm2坦克123.882秒被spawn126700击杀，与历史A4 realm1的125.942秒同spawn首死对应，支持该风险在旧版已存在。Krystallus四槽均通过，realm1/3仍有法师碎裂死亡。132护卫与12个第7/8/10批窗口无当窗死亡；realm5最后一批后Custodian击杀萨满，后段再失牧师/法师，最终盗贼死亡；零死亡/首次接手安全均不能由通关外推。A4缺后来交怪trace，不能据此确认某一动作因果。

**下一步先在保持开盖、接电且无电源转换的条件下，以新授权完成独立A4五槽，不补本批。** 干净对照成立后再评审最小单变量隔离，例如仅停用C1交怪89入口；本轮不叠加恢复/治疗权重，不实施新候选。当前问题是干净对照尚未完成，而不是需要先重新编译。[三版源码/配置审计](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-version-regression-audit-2026-11-13/README.md)

## 输入、收尾与授权

被测A4 `ws-hos-recall-self-target-1109` SHA `300b77b72ab5391d8720093de0c0ad43e1c8074154a7c7ec8a00a2a1958a6594`，旧路线SHA `adaddd67f0700b0507874f7391054b7a54a561aebe2726c507a9cc2f4134b7bc`。隔离目录经子进程环境配置覆盖，自动数据库更新/建库关闭；旧logger，不补新trace。当前源码仍是C1混合工作树，无源码回退、构建、装备/策略调整或提交。25份实战阵容与历史A4一致，cheat0。

[23:35:14独立收尾](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/final-verification.json)：八库未闭合0，45000–45007无监听，本轮server/relay/caffeinate退出；35配置及五个pmon恢复；74冻结输入、三产品完整diff和四库HEAD保留；本轮私有凭据/备份/FIFO删除，用户既有进程未处理。五场授权全部用完，无在飞场次。后续构建/运行遵循新授权，构建默认MTHREADS=4。

四库：管理`codex/post-merge-stalls-1105` / `88388713ae24380265325f49fe0f72344688df8f`；核心`main` / `162f697b64e4cd17097218a99d9157072407809e`；playerbots同名codex分支 / `33d334a0dd15410c238d8df993d1e9bdc091d3ab`；raidtest`codex/hos-knockback-floor-1105` / `cfc87ac1c3560877b6826d67fb2aca4a6c3315ef`。不reset/整体提交混合改动或自动同步上游。HEAD不等于被测源码，冻结程序/源码审计分别保留。

## 历史入口

- [收尾前完整交接](archive/HANDOVER-2026-11-13-before-a4-control-closure.md)：C1的1/5、九窗复盘、三版回归审计及授权历史保留，其中运行中/待授权为当时状态。
- [C1无电源污染1/5](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/FINDINGS.md) · [B3的3/5](../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-original-full-2026-11-13/FINDINGS.md) · [11-12交接](HANDOVER-2026-11-12-HOS.md)
- [HoS整本](bosses/heroic-hos-run/README.md) · [Tribunal](bosses/heroic-hos-tribunal/README.md) · [台账](BOSS-LEDGER.md)
