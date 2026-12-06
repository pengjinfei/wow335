# HoS round 2 反应延迟 250 ms 回归 · 2026-12-05

**依据**：`../hos-react250-1205/FINDINGS.md`。HoS 首批 tick 640 → 390 ms，Tribunal 慢接手 35% → 25%。

**改动（唯一变量，不编译）**：`Playerbots.DynamicReactDelay = 1 → 0`。

**设计**：
- 和首批相同：同一二进制 `ws-noprogress-1205`。
- realm1–5 处理组，realm6–8 同时段对照组。
- 场景 `heroic-hos-run-h5g`，从入口打整本。

**指标**：
- 坦克 tick 间隔（机制是否生效）。
- 击杀、团灭段和死亡（`segments.py`），处理组对对照组。
- Tribunal 接手（`compare.py`），与首批合并看。

**风险**：
- 全局反应变快，可能带来躲避或走位抖动。
- 对照组只有 3 场，整本成绩只作参考。
