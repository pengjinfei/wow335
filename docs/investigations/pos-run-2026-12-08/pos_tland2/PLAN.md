# pos_tland2：Tyrannus 坦克离 FW 路线 44 码（2026-12-10，home-mbp）

- 依据：60 次 Forceful Smash 中落点离 FW 路线 ≤24 码的 6 次有 5 次吃 FW 伤害（6–26k），两次导致团灭/坦克死（toxic2 r2、forced r5）；>29 码 0 次。击退约 20 码，起跳点 36–40 码。
- 改动：KeepOutOfSlaveFight 对坦克 keepAway 24→44、停点 34→54 码；远程不变（24/34），"主坦克在路线里时远程不躲"判据仍用 24。
- 输入：ws-pos-tland2（sha 9a1ebf9a…）= f6ce785f + 本改动；路线不变。
- 指标：击退落点离路线距离、落点 ≤24 码次数、FW 对坦克伤害、Tyrannus 段死亡；整本击杀与零死亡。
- 风险：坦克来回走带 Tyrannus 移动，远程/近战跟随；离治疗更远。
