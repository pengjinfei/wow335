# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/s14

1 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | s14/realm1 | 1396 s (23:16) | paladin_prot:1116 | pack 988 1xDrakkari Frenzy (side=1 as the other 21: in the pool 21 yd under the platform of node 988, never reached - a 127 s detour or 60 s standing, then skipped; heroic-unified 2026-12-16 3/3) (6 yd) | damage in window: DOT 莫拉比 Determined Gore 12555 (99%); TARGETED 莫拉比 melee 85 (1%)<br>gap 0.0 yd at 1381 s -> 0.0 at death; closed by the victim -2.4 yd, by the tank -2.4 yd | - | TODO | TODO |

## 逐次倒推

### 1. s14/realm1 1396 s (23:16) paladin_prot:1116

```
== paladin_prot:1116 died at 1396.1 s; tank paladin_prot:1116; window 1381.1-1396.1 s
 1381 hp  1911/26294 gap   0.0 | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@7->0 | tank did: holy shield
      1381.1 hit    824 莫拉比#65 Determined Gore DOT
 1382 hp  1911/26294 gap   0.0 moved v 2.2 t 2.2 (gap +4.4) | near: 莫拉比#65@4->paladin_prot:1116, 达卡莱狂鱼#103@6->0
 1383 hp  1911/26294 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0
      1383.7 hit     62 莫拉比#65 melee TARGETED
 1384 hp 10210/26294 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0
      1384.1 hit      0 莫拉比#65 Determined Gore DOT
      1384.9 hit     23 莫拉比#65 melee TARGETED
 1385 hp 10187/26294 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0
 1386 hp  8645/26294 gap   0.0 moved v 0.0 t 0.0 (gap +0.1) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0 | tank did: hammer of the righteous
      1386.1 hit   1542 莫拉比#65 Determined Gore DOT
 1387 hp  6586/26294 gap   0.0 moved v 0.1 t 0.1 (gap +0.2) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0
      1387.1 hit   2059 莫拉比#65 Determined Gore DOT
 1388 hp  6586/26294 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0
 1389 hp  6586/26294 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0
 1390 hp  4527/26294 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0
      1390.1 hit   2059 莫拉比#65 Determined Gore DOT
 1391 hp  4527/26294 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0
 1392 hp  4527/26294 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0
 1393 hp  2468/26294 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 莫拉比#65@6->paladin_prot:1116, 达卡莱狂鱼#103@6->0
      1393.1 hit   2059 莫拉比#65 Determined Gore DOT
 1394 hp   927/26294 gap   0.0 moved v 0.0 t 0.0 (gap +0.1) | near: 达卡莱狂鱼#103@6->0, 莫拉比#65@6->paladin_prot:1116 | tank did: consecration
      1394.1 hit   1541 莫拉比#65 Determined Gore DOT
 1395 hp   927/26294 gap   0.0 moved v 0.1 t 0.1 (gap +0.2) | near: 达卡莱狂鱼#103@6->0, 莫拉比#65@6->paladin_prot:1116
 1396 hp     0/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱狂鱼#103@6->0, 莫拉比#65@6->rogue_assassination:1118
      1396.1 hit   2471 莫拉比#65 Determined Gore DOT
   damage in window: DOT 莫拉比 Determined Gore 12555 (99%); TARGETED 莫拉比 melee 85 (1%)
   gap 0.0 yd at 1381 s -> 0.0 at death; closed by the victim -2.4 yd, by the tank -2.4 yd
```

