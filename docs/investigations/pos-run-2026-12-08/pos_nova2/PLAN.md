# pos_nova2：Poison Nova 逃离第二版（2026-12-10，home-mbp）

- 依据：pos_nova r8（见 pos_nova/FINDINGS.md）。
- 改动：pos_nova 的乘数 + PoisonNova() 外圈分支停下终点在 22 码圈内的移动 + Nova 环与 Pursuit 圆的 MoveTo 改 MOVEMENT_FORCED。
- 输入：ws-pos-nova2（sha a6a8a1a1…）；路线同 pos_amb。
- 指标：Nova 命中；Krick 段死亡；整本。
