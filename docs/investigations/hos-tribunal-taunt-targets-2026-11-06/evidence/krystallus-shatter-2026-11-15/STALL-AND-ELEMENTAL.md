# Krystallus 段：死人后卡住、大火元素 Shatter（2026-11-15，离线）

## K2 r5 卡住（run 2482，route stalled at 2158）

- 法师被 Ground Slam 击退到坡下（距 boss 49 码，z 195），按 K1 的 15 码步长沿边界移到 (988.82,807.91,195.28)，在那里被萨满 Shatter 打死。
- 牧师 240 次 `resurrection` 全部 `Spell prepare failed ... result: 47`（SPELL_FAILED_LINE_OF_SIGHT）；
  `ReachPartyMemberToResurrectAction` 在尸体 3/6 码一圈 16 个点都找不到看得见尸体的地面，返回 false。
- 领队 `waiting: ... dead` 45 次、`rez_requested=false`，无超时 → 约 10 分钟后被批跑判 route stalled。
- 历史 75 场里复活视线失败只零星 1–4 次且自行恢复，卡死仅此一次；K1 已撤回（15 码步长不再出现）。

## 大火元素（15438）Shatter

- 75 场里 3 次（E2 r2 12k、G1 r5 22k、K1 r3 26k，K1 r3 一次打死盗贼+萨满）。
- 三次都是萨满在 Krystallus 前一组小怪（27966）上放了火元素图腾（app 752/768 s），此时 `find target krystallus`
  还找不到 boss（`boss_found=false`），`KrystallusMultiplier` 放行；27–43 s 后 Krystallus 开打，元素（2 分钟）仍在，被石化后 Shatter。

## 候选修法（未改）

1. 大火元素：`KrystallusMultiplier` 的召唤拦截再加一条——Krystallus 活着且在 100 码内（`FindNearestCreature(NPC_KRYSTALLUS, 100)`）就不放召唤。
2. 卡住：`ReachPartyMemberToResurrectAction` 找不到视线点时再试更大的半径（如 10/15 码），或领队等待死人超过一定时间且复活一直失败时继续前进。先做 1，2 待定。
