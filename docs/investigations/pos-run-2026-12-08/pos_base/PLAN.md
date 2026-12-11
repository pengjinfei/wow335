# pos_base：萨隆矿坑英雄整本基线（2026-12-08，home-mbp）

- 依据：上次整本是 2026-10-07（本机线），第二波伏击 6 只精英卡在输出与生存总量（run 2284）；冰柱隧道和 Tyrannus 还没在整本里打过。之后合入的共享层改动（无主人 bot 战斗反应 100 ms、AutoAvoidAoeWithoutMaster、反射、首领战复活、等门跟随、GroupReady、PullTriggers）可能已经改变局面；这一批同时是它们的跨副本回归。
- 输入：二进制 `ws-vh-reflect2`（sha 375a1b0c…，构建时补丁与 main 的 playerbots a5c977f7、core 355e24fc6 逐行一致）；路线 `658-pit-of-saron.route`（main，sha e6535c81…）；场景 `heroic-pos-run-h5g`，名单 `heroic5gear-n5talents-v2`；8 lane 各 1 场，超时 4500 s。
- 不改：代码、路线、配置。
- 进本前提：英雄要求任务 24499（联盟）与平均装等 200。该场景首次使用会新建角色，新角色没有任务记录 → 需先建角色、再给 8 个库的新角色补 `character_queststatus_rewarded`（与 9 月给 851–855 补记录同法）。
- 指标：各段团灭分布（segments.py）、第二波伏击通过率、隧道与 Tyrannus 是否到达、卡住/中止原因（anomalies.py）。
- 风险：routecheck 在隧道段（along 1330+）标出一串 CAMP（相邻组 15–25 码），首次整本可能连带拉怪。
