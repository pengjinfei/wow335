# pos_rock：Garfrost 坦克带 boss 去任意岩石（2026-12-09，home-mbp）

- 依据：最后一次跳熔炉后岩石离 boss 39–49 码，躲藏点 35 码上限让全员无点可躲，层数到 18–29；18 层时深度冻结爆发 80k 打死牧师（pos_appr3 r6）。Garfrost 跟着坦克走，坦克可以去更远的岩石。
- 改动（唯一变量）：GarfrostHideBehindRockAction 对坦克的上限 35 → 80 码（等于岩石搜索半径）。
- 输入：ws-pos-rock（sha 66f7c35c…）= 6cdcc50e + 本改动；路线 1f19fe44…。
- 指标：Garfrost 跳熔炉后非坦克 Permafrost 峰值（dfstack.py，对照 glac/glac2/appr2/appr3 的 18–29 层场次）；深度冻结爆发伤害；Garfrost 段死亡。
- 风险：坦克带 boss 走 40 码，期间近战追不上；岩石在远离治疗的一侧。
