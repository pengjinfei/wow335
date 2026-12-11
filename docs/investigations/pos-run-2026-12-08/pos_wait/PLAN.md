# pos_wait：伏击前回冷却 + Tyrannus 只打 boss（2026-12-09 夜，home-mbp）

- 依据：pos_noaw 2/8。去掉坦克复仇之怒后下层伏击 8/8，但圣佑术/痛苦压制在下层用掉，上层坦克倒下 4/8；两半是同时召唤、各自站在原地等人靠近的（pit_of_saron.cpp EVENT_AMBUSH_2_SUMMON），中间可以等。Tyrannus 段 4 场团灭：友方将军每 3 s 补一只 Fallen Warrior（最多 3 只）去打奴隶，bot 的 dps assist 与群攻把它们拉到身上（一场 13 只、108 s）。
- 改动（在 pos_noaw 之上）：
  1. 路线：wait 990 由 2 s 改 90 s（第一波伏击后休息，痛苦压制 3 min）；新增 wait 1020 在下层等候点 120 s（两半之间）。
  2. PoS：TyrannusMultiplier 在 Tyrannus 战斗中把输出职业的 dps assist 与群攻乘 0，TyrannusAction 让输出职业把目标设为 Tyrannus（同 Coldwraith 写法）。
- 输入：ws-pos-wait（sha 93254ba2…）；路线 sha 见 run.py。
- 指标：伏击上下层坦克阵亡与圣佑术/痛苦压制可用性（ambcd.py）；Tyrannus 段 Fallen Warrior 被打数量与时长；整本击杀与每场死亡。
- 风险：每场多约 3.5 分钟；Tyrannus 段近战/远程不打 Fallen Warrior，若 FW 主动打人只能由坦克接；群攻乘 0 期间输出略降。
