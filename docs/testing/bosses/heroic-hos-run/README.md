# 英雄岩石大厅整本：当前状态

[第 74 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round74.md) 八场全部零死亡通关。盗贼不再盯着打不到的召唤者，贴身时间 81 秒升到 112 秒；新怪没拉稳时不放范围技能，转打法师每场 1.62 次降到 0.12 次。

[第 73 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round73.md) 六场全部零死亡通关。远程上前到射程内打风暴召唤者，召唤者平均存活 22.2 秒降到 18.5 秒。

[第 72 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round72.md) 十二场通关十一场，一场法庭团灭：法师对刚落地的守护者放暴风雪，盗贼盯着打不到的召唤者（H5-75、H5-74）。叉状闪电每场命中 3.6 次降到 1.3 次。

[第 71 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round71.md) 十一场全部通关，一人死亡。圣女震荡达标。

[第 70 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round70.md) 十一场全部通关，一场法庭死四人：召唤者停在楼梯顶没人打。

[第 64 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round64.md) 五场全部零死亡通关。

[第 63 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round63.md) 八场全部零死亡通关。

[第 62 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round62.md) 十场全部通关，一人死于法庭。

[第 61 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round61.md) 四场三场零死亡通关。504 与 549 连拉 0/4，11 次碎裂无伤。realm3 法庭双顺劈击杀牧师后团灭。

[第 59 轮](../../../investigations/heroic-unified-2026-12-16/fix31/FINDINGS-round59.md) 六场通关，碎裂一死。法师在引导暴风雪，石化后同刻受伤 20673。

[第 58 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round58.md) 四场全通，两场有人死亡。法庭嘲讽过后牧师被追死，克莱斯塔卢斯碎裂同刻三人合计对盗贼造成 16998。斯约尼尔无死亡。

[第 57 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round57.md) 七场斯约尼尔无人死亡。另有 611 支配萨满闪电链击杀法师。

[第 56 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round56.md) 斯约尼尔短环与闪电链叠加，盗贼死亡。

[第 55 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round55.md) 5 场全击杀，零死亡。未触发危险复生。

[第 54 轮](../../../investigations/heroic-unified-2026-12-16/fix30/FINDINGS-round54.md) 法庭萨满被看守者追上，叠加顺劈致死，复生后再中地面猛击。

2026-11-14。**稳定目标未达到；本轮只整理交接，不继续编译/开场。** [主交接](../../HANDOVER-2026-11-14-HOS.md)记录四库/授权/代码清单，当前工作树仍为C1。

| 独立版本/批次 | 整本 | 到达Tribunal / 通过 | 限制 |
|---|---:|---:|---|
| 历史A4 | 4/5 | 4 / 4 | 历史基线，不证明稳定80% |
| B3 | 3/5 | 5 / 3 | 累计行为变更后 |
| 当前C1 | 1/5 | 3 / 1 | 当前源码对应版本 |
| A4晚间复测 | 原始4/5 | 4 / 4 | 电源转换，严格干净对照未接受 |

## 场景与边界

英雄难度、heroic5gear-n5talents-v2、cheat0、原入口`heroic-hos-run-h5g`，包含前段→Krystallus→Maiden→Tribunal→Sjonnir。检查点、重置中断、隔离/fixture结果不混入整本分母。装备/难度/路线变更另立基线，不用mod-raidtest代打。

## 当前未解决

前段混群/坦克死亡、Krystallus碎裂减员、Tribunal首次接手及交怪无进展、后段治疗/锥形伤害分别保留。A4复测显示旧版也有前段风险；132护卫与12个第7/8/10批窗口无当窗死亡不能证明单项修复有效。

## 证据入口

- [当前C1完整结果](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-pickup-original-full-2026-11-13/FINDINGS.md)
- [A4复测与电源限制](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-a4-control-full-2026-11-13/FINDINGS.md)：有5秒间隔的电源状态转换，未见相应5秒原生断档，不声称world暂停5秒。
- [三版差异/冻结程序](../../../investigations/hos-tribunal-taunt-targets-2026-11-06/evidence/hos-version-regression-audit-2026-11-13/README.md)
- [完整逐轮历史](HISTORY-through-2026-11-13.md)：旧“下一步/待授权”为当时状态，不是当前开场指令。

恢复工作时先复核交接和单变量边界；原建议为新授权的干净A4独立五槽，不补本批，不继续盲加权重。当前无续跑授权。

## 历史链接兼容入口

原链接锚点保留，详情已移至历史原文。

<a id="2026-11-12-run2506后续怪群离线复盘"></a>

[历史记录：2026-11-12-run2506后续怪群离线复盘](HISTORY-through-2026-11-13.md#2026-11-12-run2506后续怪群离线复盘)
