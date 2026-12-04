# 已授权：N1 石化前散开阈值 20→25 码，原入口五槽（2026-11-15）

离线（`../krystallus-shatter-2026-11-15/FINDINGS.md` 起点间距一节）：石化开始时最近队友 <15 码的 Shatter 30% 有人 >12k，≥15 码 9%；石化中只能再拉开约 8 码。

改动：`ShatterSpreadAction` `radius = slammed ? 40 : 25`（原 20）。其余同 M1。二进制 `ws-hos-prespread-1115`。

判读：`start_spacing.py` 的起点间距分布与 >12k 比例（M1 前 30 场 16/92）；Krystallus 段死亡/团灭；治疗是否因站远出现治疗断档（坦克死亡）。
