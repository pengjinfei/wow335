# pos_garfhide：Garfrost 全员躲岩石清永冻（2026-12-09，home-mbp）

- 依据：同行为 5 批 38 场 Garfrost 死 17 人次，全是不躲岩石的盗贼/牧师（层数 22–30）或深度冻结爆发时还带层数（70384 被永冻 aura 87 放大，4.8k→28–67k）。现策略只有坦克 8 层、远程 6 层躲。真人打法：所有人到岩石后清层，被点深度冻结的人在爆发前清干净。见 pos_painsup/FINDINGS.md。
- 改动（唯一新增变量，在 pos_painsup 之上）：PoS `garfrost permafrost` 触发对所有人生效：坦克 8 层、远程输出 6 层、近战和治疗 10 层躲；身上有深度冻结时 ≥2 层就躲、剩余 ≤6 s 时无论层数都躲到爆发。动作不变（"garfrost hide behind rock"，岩石后 3 码、离 boss ≤35 码）。diff 在 playerbots.diff（含 pos_painsup 的痛苦压制）。
- 输入：二进制 ws-pos-garfhide（sha ae4abe6c…）；路线、场景、配置与 pos_kill 相同。
- 指标：Garfrost 段死亡（基线 17/38 场次人次）、各人最大层数、深度冻结 70384 伤害、Garfrost 战斗时长（基线 84–133 s）；整本击杀与总死亡。
- 风险：近战离开损失输出（旧装备下 0/4，现 h5g 战斗 84–133 s 余量大）；治疗躲岩石时看不见坦克几秒；深度冻结目标反复进出岩石。
