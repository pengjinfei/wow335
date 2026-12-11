# pos_lowatk：低血且被打时盗贼斗篷 / 法师冰箱（2026-12-11，home-mbp）

- 依据：pos_p1352 r8 盗贼被 Wrathbone Coldwraith 两发寒冰箭（9.9k+9.0k）从满血到死，46% 停留 3.4 s；斗篷只挂在 critical health（25%）上，从 46% 一下到 0 没机会开。法师两次（pos_open2 r8、pos_hold1441 r7）被 FW 两下（9.5k+7k）打死，冰箱同样只挂 25%。
- 改（职业共享层）：新触发器 low health attacked（低于 LowHealth 45% 且 getAttackers 非空）；盗贼 → cloak of shadows（ACTION_HIGH+10，高于闪避），法师 → ice block（88，低于 critical 的 90）。
- 路线同 pos_p1352。
- 指标：死亡；斗篷/冰箱施放次数与时机；整本击杀 / 0 死亡 / 无中止。开回归门槛：最终配置连续 16 场全击杀零死亡无中止。
