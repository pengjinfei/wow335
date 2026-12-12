# an_fetch：AN x8（ws-an-1211f）

- 依据：an_ncaoe r4 牧师在坡道 (520.7,510.9,747.5) 挂着战斗、无人攻击、300 s 不动，领队等她到中止；她到坦克有 58 码导航路径（回放地形小窗）；旧基线 xd_an r5 同形。
- 改动（共享层 DungeonRunActions FetchStillStragglers）：领队因某人 35 码外而等待时，该人活着、无攻击者、不坐着、不施法、原地 >=8 s、移动已结束且受控槽空、导航路径完整 -> 领队给他下受控槽 MovePoint 到自己位置。日志 fetching。
- 洞口改动 v2 已撤（an_drop2 落水次数翻倍、等待不降），本批基于 an_ncaoe（ws-an-1211c）只加这一项。
- 指标：fetching 次数与结果；456 码 / 洞底等待时长；无进展中止；其余段不退化。
