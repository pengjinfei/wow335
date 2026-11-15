# 已授权：E2 正义防御考虑尚未进入 attackers 的 Tribunal 护卫，原入口五槽（2026-11-15）

E1 r4（run 2514）：新一波护卫锁定萨满 2.3 s、距坦克 17 码、正义防御就绪，但候选判定 `gate=not_in_attackers`，
从未被考虑，萨满两轮攻击后死亡。

改动：`PaladinActions.cpp` `SelectMeleeAggroedPartyMember`——地图 599 的坦克把 40 码内存活、在战斗中、尚不在
attackers 列表里的护卫（27983）也加入候选，走原有的同一套拒绝条件（近战距离/提前窗口、队友 30 码、视线、非坦克）。
trace 的 `gate` 改为对所有护卫都给出真实拒绝原因，`listed` 仍表示是否在 attackers 里。二进制 `ws-hos-rdunlisted-1115`，基于 E1。

判读：Tribunal 通过数（E1 3/4，89 关闭后累计 24/27）；`listed=false gate=eligible` 的出现次数与随后的正义防御；
护卫波 15 s 内非坦克死亡数（E1 5 次/43 波）。
