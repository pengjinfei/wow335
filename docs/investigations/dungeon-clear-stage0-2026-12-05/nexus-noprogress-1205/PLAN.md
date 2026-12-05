# 魔枢整本 · raidtest 无进展判据（2026-12-05）

依据：[../FINDINGS.md](../FINDINGS.md) 第 1 节；设计 docs/09 阶段 3。

改动（唯一变量）：mod-raidtest `AttemptRunner::TickRouteRun` 加内容进展时钟，每秒采样一次。
- 进展信号：路线最远点再前进 ≥1 码；队伍进入或离开战斗；有怪第一次与队伍交战；交战的怪死亡；坦克当前目标血量创新低。
- 300 s 没有进展：写 `no_progress` 事件，记下战斗中的怪（`combat_holder` reason=no_progress），按 aborted 收尾。
- 只观察，不碰 bot。原有的 480 s 位移判据保留。

基线：二进制等于 ws-pullmargin-1117 的 C++，加上已合并的 raidtest 采样（024193c、06cc0a9），再加本改动。路线与配置都和 HEAD 相同。

指标：
- 击杀/团灭场次不得出现 `no_progress` 中止（误报 = 0）。
- 若出现卡住（如入口 Magus，历史 1/20），应在卡住后 300 s 以 `no_progress` 收尾，早于原判据。
- 整本击杀率只作参考（nexus644-1120 为 4/5）。

风险：Magus 卡死历史频率 1/20，5 场多半遇不到卡住，只能验证不误报；召回仍以离线回测为准。
