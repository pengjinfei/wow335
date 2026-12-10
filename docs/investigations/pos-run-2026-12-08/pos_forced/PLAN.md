# pos_forced：三个躲避动作用 MOVEMENT_FORCED（2026-12-10，home-mbp）

- 依据：Rimefang 冰面逃离每批 994–1795 次 FAILED 对 187–287 次 OK；toxic r8 牧师站在冰面 8 码内连续 FAILED 后死亡。MoveTo 的 IsWaitingForLastMove：新移动优先级不高于上次时，上次移动预计时长未到即拒绝；机器人停下读条后计时仍在。三个逃离都用 COMBAT，与接近/治疗走位同级。
- 改动：RimefangIcyBlast、CollapsingIcicle、KrickToxicWaste 三个动作的 MoveTo 改 MOVEMENT_FORCED（仅 PoS）。
- 输入：ws-pos-forced（sha 77497392…）= 58ff54d6 + 本改动；路线不变。
- 指标：三个动作 OK/FAILED 比；冰面 69628/69238、冰柱 70827/69425、毒池 70436/69024 跳数；整本击杀与零死亡。
- 风险：FORCED 期间其他战斗走位（治疗靠近、远程站位）被挡到逃离走完（≤18 码约 2.5 s）。
