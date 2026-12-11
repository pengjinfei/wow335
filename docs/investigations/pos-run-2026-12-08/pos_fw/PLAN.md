# pos_fw：Tyrannus 治疗绕冰面的落点避开 Fallen Warrior 路线（2026-12-10，home-mbp）

- 依据：pos_pull r4 团灭。Forceful Smash 把坦克击退到 (985,142)，牧师在 (1039.8,145.6) 离坦克 54 码；ApproachAroundPatches 因直线要穿 Icy Blast 冰面，选了西南的候选点，走到 (1033.7,133.8) 时离 FW 路线 21 码，三只 36841 冲牧师，团灭。KeepOutOfSlaveFight 只看当前位置，不看要去的点。
- 改：ApproachAroundPatches 跳过离 FW 路线（(1061,103)→(1052,123) 线段）< 24 码的候选点；KeepOutOfSlaveFight 改用同一个距离函数（行为不变）。
- 其余同 pos_pull（未提交）。追踪改为单独 Appender.TribunalTaunt（级别 6），run.py 归档 TribunalTaunt.log。
- 指标：整本击杀/0 死亡；打 Tyrannus 时 FW 进战次数；拉怪锁段；第一波伏击；正义防御追踪中「队友挨近战、RD 就绪却没放」的拒绝原因。
- 与 pos_pull 合计 16 场后判断是否稳定；稳定后统一跨副本回归（用户 2026-12-10 要求）。
