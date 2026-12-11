# pos_tyrwait：Tyrannus 触发圈等待点（2026-12-08，home-mbp）

- 依据：pos_cwmult 5/8 过了第二波伏击，5 场全部在路线 1630 码"300 s 无进展"中止（坦克 1042.2,132.7,628.2）。
  Tyrannus 开场靠区域触发器 5633（中心 1006.9,179.0，半径 51.5），1630 节点离中心 58 码在圈外；路线把 Tyrannus 当
  `summoned` 条目，80 码内看到他（开场前 UNIT_FLAG_NON_ATTACKABLE）就算已清 → `route cleared progress=1630`，领队原地不动。
  pos_base realm6 能进圈是巧合：1611 码时离条目 81.4 码 > 80，继续走到 1646 才判，已在圈内。
- 改动（唯一变量）：路线加 `wait 1662 1024.1 159.1 628.7 ms=2000`（圈内 26 码），同 8e568fbf 的 `wait 990`（伏击触发器 5579）做法。
  二进制仍为 ws-pos-cwmult。route.diff 在本目录。
- 指标：到达 1662 后 Gorkun 开场是否触发、Tyrannus 战斗是否开始、击杀与否；第二波伏击通过率作为 pos_cwmult 的第二批样本。
- 风险：Tyrannus 战本身（pos_base realm6 打到 98% 后锁在 Rimefang 上）仍未处理，可能换成在 Tyrannus 战里中止。
