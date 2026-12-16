# AN 主干复验
四库起点见 before-state.json。a1 因会话中断，仅三路启动，全部退出，不计成绩。恢复四份追加日志的配置，库中仅排除三条已逐一核对进程退出的旧 ID（2798/2784/2794），不写库。a2 用 ws-an-1216a，原英雄入口、200 档、默认 100 ms，8 路独立运行。不改装备、难度、补给、cheat、重置。查库只读。以相同最终输入连续两批 8/8 零死亡零中止及机制计数验收。
- 按脚本推断，真人等第三点织网才接王。旧 r4 在第三段行走中 551.655 正义防御，552.234 已掉头，553.816 才直接嘲讽。r3 在 +111 s 到点，原 110 秒窗口偏短。检验既有 core 6bc2192eb。用下列命令比较开碾压者后 130 秒内距第三点最小值、最后门怪参战秒数及 130 秒后门怪数。130 秒是历史 78–96 秒外的长尾筛查线，不作为封门判据。
- 真人保持远程距离，甲虫死后也不穿正面。r2 法师和萨满同时跟随，践踏命中两人。查 59432 非坦命中和 59433 读条前后站位、移动与切引擎。用 segments / anomalies / nearmiss 检查全段，deathtable 回放逐死核对。
- 从管理库运行 python3 docs/investigations/an-regress-2026-12-16/count.py docs/investigations/an-regress-2026-12-16/a2 。历史输入用原工作区 regress-hos-2026-12-15 下 r1/realm4 r2/realm3 r3/realm8 r4/realm8。
r1 realm4 closest 0.2 last/adds after 130s 90 0 Pound 1 [] deaths []
r2 realm3 closest 0.2 last/adds after 130s 91 0 Pound 1 [(876.3, '1074'), (876.3, '1075')] deaths [876, 876]
r3 realm8 closest 0.2 last/adds after 130s 121 0 Pound 1 [] deaths []
r4 realm8 closest 12.8 last/adds after 130s 547 253 Pound 0 [] deaths [931, 965, 989, 1011, 1015, 1019]
