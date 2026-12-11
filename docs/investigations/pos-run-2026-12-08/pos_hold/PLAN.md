# pos_hold：撤掉 Icy Blast 动作；保留通道滞回 + 盗贼暗影斗篷；pack 195/1330 加集合点（2026-12-09，home-mbp）

- 依据：自写的两版 Icy Blast 出圈都比默认 avoid aoe 差（icy.py 冰面伤害 lane 276k / lane2 453k / icy 667k / icy2 904k；icy2 盗贼 275 跳、最长连续 42 跳）：Tyrannus 站在冰面上时近战出圈后被追击拉回；坦克出圈把 Tyrannus 拖向通道，icy2 有 3 场 FW 又来打人、r3 团灭。→ 整段撤掉，回到 avoid aoe。
- 相对 pos_lane2 的改动（diff 见 playerbots.diff）：
  1. 通道规则滞回：24 码内才触发、停在 34 码（lane2 r2 牧师被规则拉回停车点上的冰面、和 avoid aoe 来回拉扯致死）。
  2. 盗贼自己中深度冻结、剩 ≤2.5 s 开暗影斗篷（pos_icy r7 35.6k）。
  3. 路线 pack 1330（隧道 2 FW）加 hold=962.2,-103.3,596.0 from=981.4,-113.4,599.9 pull=33。
  4. 路线 pack 195（along 193，4 精英）加 hold=577.9,114.4,509.3（node 177）from=606.0,113.2,507.8 pull=33（坦克历来开怪的位置）：坦克身后的远程先出手、整组先咬远程，5 批 35 场几乎每场如此，pos_icy r2 团灭。
- 输入：ws-pos-icy3（sha f407cd73…）；路线 sha 7eaad553…。
- 指标：icy.py（应回到 lane/lane2 水平）、Icy Blast 死亡；pack 195/1330 首先咬的是谁、along 193/1307 死亡；Tyrannus 段 FW；整本击杀与 0 死亡场次。
- 风险：pack 195 拉怪点离 pack 197 约 7 码；拉回 28 码途中可能带上别的组。
