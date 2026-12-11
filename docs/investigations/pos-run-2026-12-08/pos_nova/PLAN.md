# pos_nova：Poison Nova 读条时 20 码外不走动（2026-12-10，home-mbp）

- 依据：pos_amb r7 牧师在 36 码外，Ick 读 Poison Nova（70434）时用"reach party member to heal"追西撤的坦克，穿过 Ick 停在 13 码处，吃 28.8k 死。原乘数只管 20 码内的人。
- 改动：IckAndKrickMultiplier 在 Nova 读条期间把所有 MovementAction（Toxic Waste 逃离、avoid aoe 除外）置 0。
- 输入：ws-pos-nova（e92a124e + 本 diff）；路线同 pos_amb。本批同时是 e92a124e 的确认批。
- 指标：Nova 命中次数/伤害、Krick 段死亡；整本击杀与零死亡。
- 风险：Nova 期间治疗够不着坦克（5 s）。
