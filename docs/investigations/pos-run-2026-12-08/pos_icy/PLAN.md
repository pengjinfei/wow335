# pos_icy：Icy Blast 最短路径出圈 + 通道规则滞回（2026-12-09 夜，home-mbp）

- 依据：pos_lane2 8/8 击杀、4 场 0 死亡；剩 4 次死亡里 2 次是 Rimefang Icy Blast（pos_lane r3 再 1 次）。冰面 69628 半径 7、60 s、减速 76%、约 2.5k/s；bot 进去要 4 s 以上才出来。lane2 r2 牧师：通道规则（32 码触发、停在固定点 35 码）把她拉回停车点上的冰面，"avoid aoe" 往南推、规则往北拉，12 s 内反复进出直到死。lane2 r3 萨满：移动中走进旧冰面，在两片重叠处停住。
- 改动：
  1. PoS 新触发 "icy blast"（身上有 69628/69238）→ "move out of icy blast"：从冰面中心径向直线走到半径 +2 码处，优先级 ACTION_EMERGENCY + 4（高于 avoid aoe）。
  2. 通道规则加滞回：离 (1052,123) 24 码内才触发（FW 打人的距离是 13–21 码），停在 34 码。
- 输入：ws-pos-icy（sha ff9692db…）；路线同 pos_lane2（da0894c4…）。
- 指标：Icy Blast（69628）对队伍的伤害与死亡、在冰面里停留时长；Tyrannus 段 FW 是否回来（通道触发距离变小）；整本击杀与 0 死亡场次。
- 风险：径向出圈可能走进另一片冰面或通道；坦克带着 Tyrannus 出圈会挪动 boss。
