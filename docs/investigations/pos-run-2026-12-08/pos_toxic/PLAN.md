# pos_toxic：Ick 战离开 Krick 的 Toxic Waste（2026-12-10，home-mbp）

- 依据：Toxic Waste（69024/70436，4 码池，5–6k/跳）每批 90–107 跳、300–420k，坦克 16 场 300k；坦克通用 avoid aoe 多 FAILED；32 场 Ick 死亡 4 次中 2 次有它；pos_tlane r3 坦克死后 Ick 复位、路线跳过 Ick 导致中止。
- 改动：PoS 触发/动作 "krick toxic waste"（ACTION_EMERGENCY+1）：离毒池中心 < 5.5 码时走到离所有毒池 ≥ 6 码的最近点（共用 NearestClearSpot；近战/远程靠 Ick、治疗靠主坦克、坦克不受限）；被 Pursuit 追的人与 Poison Nova 读条中不触发。
- 输入：ws-pos-toxic（sha 6b18e636…）= 864d3368 + 本改动；路线 1f19fe44…。
- 指标：70436/69024 跳数与伤害（对比 necro 91/389k、tlane 107/421k）、坦克部分；Ick 段死亡；整本击杀与零死亡。
- 风险：坦克挪动带 Ick 走位、近战掉输出。
