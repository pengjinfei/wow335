# HoS 反应延迟 250 ms · 2026-12-05

**依据**：`../FINDINGS.md` 第 6 节。
- Tribunal 慢接手波次里，坦克窗口内有 3–4 个 AI tick，每个 640 ms。
- 原因：没有真人主人时，战斗中的 tick 为 ReactDelay × 5 = 500 ms。

**改动（唯一变量，不编译）**：`Playerbots.DynamicReactDelay = 1 → 0`。没有主人的 bot 战斗中 tick 变为 250 ms，脱战 1 s。

**设计**：
- 同一二进制 `ws-noprogress-1205`（core 3be23f8db / playerbots 6881781e / raidtest 770185a，全部干净）。
- 8 个 realm 共用一份 playerbots.conf。realm1–5 启动时为 0（处理组）；realm5 起来后还原文件，realm6–8 用原配置（同时段对照，3 场）。
- 场景 `heroic-hos-run-h5g` 入口整本。

**指标**：
1. **机制**：Tribunal 段坦克 tick 间隔（期望约 640 → 约 390 ms）。
2. **主指标**：接手延迟分布（`tribunal_pickup.py`），≥1 s 波次占比；基线 39%（HoS 24 批）。
3. 法师死亡、Tribunal 团灭、整本击杀（5 场只作参考）。
4. 全局：`segments.py` / `anomalies.py` 看别段有无退化（如躲技能抖动、追击）。

**风险**：
- 全局行为改动，所有 bot 都更快：躲避类动作可能更抖，移动重算更频繁。
- 8 路 realm 同跑，CPU 负载升高，可能拉长 tick。对照组同时段跑，可抵消这一点。
- 对照只有 3 场，整本成绩没有判断力，只看机制和接手延迟。
