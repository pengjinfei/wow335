# an_ncaoe：AN ×8（ws-an-1211c）

- 依据：an_keep r7/r8 哈多诺克斯死后脱战站在酸云里死 4 人；32 场几乎每场脱战吃酸云。
- 改动（共享层）：非战斗引擎按与战斗引擎相同条件加 avoid aoe（AiFactory AddDefaultNonCombatStrategies）。
- 指标：脱战酸云伤害/死亡（acid.py）；整本推进不卡（无进展中止、route stalled）；其他段不退化。
- 风险：脱战走路线时躲地面效果/陷阱物件可能与路线来回拉扯 → 跨副本回归必须覆盖。
