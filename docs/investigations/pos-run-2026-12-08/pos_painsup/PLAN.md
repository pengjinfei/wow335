# pos_painsup：戒律痛苦压制给坦克（2026-12-08，home-mbp）

- 依据：同行为 4 批 57 段第二波伏击里 9 段失败；坦克前 20 s 承伤失败/通过都约 6 万，差在坦克拿到的治疗；9 段里 8 段坦克在 <50% 停留 ≥5 s 才死。戒律痛苦压制几乎不用（2/57）：`protect party member` 的目标值 `party member to protect` 排除坦克（为圣骑士保护祝福设计，牧师共用）。真人打法：坦克掉血时给痛苦压制（减伤 40%、8 s、3 分钟冷却）。
- 改动（唯一变量，共享层）：牧师新触发 "pain suppression on main tank"（main tank 活着、在战斗、血量 < LowHealth 45%、身上没有痛苦压制、法术不在冷却）→ 动作 "pain suppression on main tank"，挂在戒律策略，优先级 ACTION_EMERGENCY + 2（高于自保的 +1 和给队友的 +0）。基于 mymac/pos 2fcee0ec（pos_kill 同一 C++，去掉 pos_focus 的集火实验）。diff 在 playerbots.diff。
- 输入：二进制 ws-pos-painsup（sha d4652a65…）；路线、场景、配置与 pos_kill 相同。
- 指标：伏击各段痛苦压制落在坦克上的次数与时刻（坦克血量）；坦克 <50% 后存活时长；伏击上下层通过率（对比同行为合计下层 13/16、上层 10/13）；整本击杀数；Garfrost/Ick/Tyrannus 段是否有新死亡。
- 风险：3 分钟冷却，用在第一波或开场小怪后第二波时可能还在冷却；牧师只有一个，触发时会占一个 GCD 不治疗；共享层改动影响所有副本的戒律牧师，合并前要跨副本回归。
