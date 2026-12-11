# pos_tlane：Tyrannus 坦克远离 Fallen Warrior 路线（2026-12-10，home-mbp）

- 依据：pos_necro 两场团灭坦克被击退进 FW 路线后原地不动；32 场里坦克吃 FW 伤害只出现在进入路线 18 码内的场次。
- 改动：TyrannusAction 对坦克也调用 KeepOutOfSlaveFight（离路线 < 24 码时走回落点一侧 34 码处，Tyrannus 跟随）。
- 输入：ws-pos-tlane（sha b71a6198…）= d634b3d0 + 本改动；路线 1f19fe44…。
- 指标：坦克离路线 18 码内时间占比、坦克吃 FW 伤害（tankseg.py，对比 necro/icicle/icyesc/appr3）；Tyrannus 段死亡与团灭；整本击杀与零死亡。
- 风险：坦克来回走、Tyrannus 移动中近战掉输出；坦克走回途中穿冰面。
