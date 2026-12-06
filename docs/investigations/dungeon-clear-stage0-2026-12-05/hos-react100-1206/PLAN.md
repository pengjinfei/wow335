# HoS 反应延迟 100 ms · 2026-12-06

**依据**：`../FINDINGS.md` 第 7 节。250 ms（`DynamicReactDelay = 0`）四批回归 16/20 对 8/12，未见退化，用户已同意定为默认（2026-12-06）。实测 tick = 标称 + 约 140 ms，推算 100 ms 实测约 240 ms。

**改动（唯一变量，需编译）**：
- playerbots 新增配置项 `Playerbots.CombatReactDelayWithoutMaster`，补丁见 `playerbots-react100.patch`。
- 该项只在 `DynamicReactDelay = 0`、没有真人主人、战斗中这三个条件同时满足时生效；取值 0 时等于原来的 `ReactDelay × 2.5`。
- `ReactDelay` 的其他用途（移动等待、施法后等待等）不变。
- 处理组 realm1–5 设为 100；对照组 realm6–8 设为 0（即 250 ms）。

**设计**：二进制 `ws-react100-1206`，同时段对照，场景 `heroic-hos-run-h5g` 从入口打整本。

**指标**：
- 坦克 tick 间隔（`tribunal_ticks.py`）：机制是否生效，100 ms 实测多少。
- Tribunal 接手（`compare.py`，与 250 ms 的两批合并对照）。
- 击杀、团灭段（`segments.py`）。

**风险**：
- 8 个服同时以 100 ms 跑，CPU 可能成为瓶颈，tick 反而拉长。看 pmon 与 tick 实测。
- 动作更频繁，可能带来躲避或走位抖动。
- 对照组只有 3 场，整本成绩只作参考。
