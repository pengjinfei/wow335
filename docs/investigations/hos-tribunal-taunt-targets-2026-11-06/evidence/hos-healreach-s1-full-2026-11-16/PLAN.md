# S1：Krystallus 治疗回到能看见坦克的位置

依据：R1 realm3（run 2523）团灭，见 ../hos-water-r1-full-2026-11-16/FINDINGS.md。
- 约 16.4 s Ground Slam 击退把牧师推到坎下（z 201 → 195），之后散开只能爬 2 码、评分不看视线，牧师一直留在坎下。
- 静态视线探针：牧师→坦克 los=false 时 53% 落在脱战引擎（los=true 时 12%）。realm3 20–138 s 全程 los=false，坦克 0 治疗死亡。

改动（只在 HoS）：
1. 新触发/动作 `krystallus healer reach tank`（ACTION_RAID+4）：治疗、在战斗、Krystallus 在战斗、自己不在 Ground Slam 中、主坦活着，且治疗距离外或看不见主坦 → `ReachCombatTo(主坦, >25 码时 20 码，否则 8 码)`。HoS 策略在两个引擎都有，不依赖引擎切换。
2. `shatter spread`：治疗当前能看见主坦时，丢弃终点看不见主坦的候选（日志 `los_rejected`）。

指标：Krystallus 战斗中牧师 los=false 时刻占比（klos.py 重测）、牧师对坦克治疗量、坦克死亡、整本击杀率、`krystallus-healer-reach` 日志次数。
风险：Ground Slam 中视线过滤可能让治疗无点可散 → 看治疗 Shatter 伤害。
二进制 `ws-hos-healreach-1116`。
