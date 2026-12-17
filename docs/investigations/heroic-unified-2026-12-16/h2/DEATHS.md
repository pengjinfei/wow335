# 死亡表：/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/h2

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h2/realm2 | 2301 s (38:21) | rogue_assassination:1068 | pack 2276 2xCrystalline Tender, 2xCrystalline Keeper (12 yd) | damage in window: TARGETED 晶化看护者 melee 17336 (79%); TARGETED 晶化守护者 melee 4658 (21%)<br>gap 15.5 yd at 2299 s -> 11.4 at death; closed by the victim +4.1 yd, by the tank +0.0 yd | replay/h2-realm2.html#t=2298 ([截图](replay/h2-realm2-2298.png)) | pack 2276（两只晶化看护者、两只晶化守护者）。领队在打控制标记，盗贼 2294.2 潜行、2296.4 扰乱，独自走向怪群去上控制；他不是被看穿的（更正，见 common/first-contact-on-non-tank.md）：闷棍动作失败后，盗贼脱战策略里常驻的 `unstealth` 立刻执行，他在离怪 8–12 码处自己解除了潜行（日志有 `unstealth - OK`，没有一次闷棍成功）；2298.5 四只怪一起打他，0.6 秒 13.7k。他交了消失、暗影斗篷、闪避，2301.5 死亡。坦克这几秒在 15 码外做路线推进，没有出手。回放 2298 秒截图已看：盗贼一个人站在怪群和队伍之间，其余四人在后面的坡上。真人：闷棍要从背后绕、保持在侦测范围外；被发现就往坦克身上跑，坦克立刻接。 | 不在本批改。属于控制链的问题：盗贼上闷棍的接近路线不看怪的侦测范围，被发现后也没有人接。不经过本轮改动的代码（没有拉怪，没有变形目标）。证据: 事件流 2298.5 四条 `creature_engage` 的 victim 都是盗贼，`victim_dist` 8.4–12.3 码；此前记录里灵魂洪炉“盗贼闷棍从不成功”是同一类。 |

## 逐次倒推

### 1. h2/realm2 2301 s (38:21) rogue_assassination:1068

```
== rogue_assassination:1068 died at 2301.5 s; tank paladin_prot:1066; window 2286.5-2301.5 s
 2286 hp 18524/18524 gap   5.6 | tank did: dungeon run advance
 2287 hp 18524/18524 gap   1.9 moved v 5.9 t 2.1 (gap -2.7)
 2288 hp 18524/18524 gap   6.9 moved v 0.2 t 5.5 (gap +5.0) | tank did: dungeon run advance
 2289 hp 18524/18524 gap  12.3 moved v 0.0 t 5.5 (gap +5.4) | tank did: dungeon run advance
 2290 hp 18524/18524 gap  13.4 moved v 4.4 t 5.5 (gap +1.0) | tank did: dungeon run advance
 2291 hp 18524/18524 gap  13.4 moved v 8.0 t 8.1 (gap -0.0)
 2292 hp 18524/18524 gap  10.1 moved v 8.0 t 4.6 (gap -3.3)
 2293 hp 18524/18524 gap   4.1 moved v 8.1 t 0.0 (gap -6.0) | tank did: dungeon run advance
 2294 hp 18524/18524 gap   3.9 moved v 1.3 t 0.0 (gap -0.2) | tank did: trash cc mark
 2295 hp 18524/18524 gap   4.0 moved v 1.3 t 0.0 (gap +0.1) | tank did: trash cc mark
 2296 hp 18524/18524 gap   5.5 moved v 2.9 t 0.0 (gap +1.5) | tank did: dungeon run advance
 2297 hp 18524/18524 gap   6.0 moved v 0.6 t 0.0 (gap +0.5)
 2298 hp 18524/18524 gap  11.3 moved v 5.7 t 0.0 (gap +5.4) | tank did: dungeon run advance
      2298.8 hit   4077 晶化看护者#8 melee TARGETED
      2299.0 hit    200 晶化守护者#19 melee TARGETED
      2299.0 hit   4458 晶化守护者#20 melee TARGETED
 2299 hp  4780/18524 gap  15.5 moved v 4.2 t 0.0 (gap +4.2) | near: 晶化看护者#8@1->rogue_assassination:1068, 晶化看护者#7@3->rogue_assassination:1068, 晶化守护者#19@4->rogue_assassination:1068, 晶化守护者#20@5->rogue_assassination:1068 | tank did: trash cc mark
      2299.1 hit   5009 晶化看护者#7 melee TARGETED
 2300 hp  4780/18524 gap  15.5 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化看护者#7@1->priest_disc:1067, 晶化看护者#8@1->priest_disc:1067, 晶化守护者#19@3->priest_disc:1067, 晶化守护者#20@5->priest_disc:1067 | tank did: drop target
 2301 hp     0/16384 gap  11.4 moved v 4.1 t 0.0 (gap -4.1) | near: 晶化守护者#19@1->priest_disc:1067, 晶化看护者#8@3->priest_disc:1067, 晶化看护者#7@4->priest_disc:1067, 晶化守护者#20@7->priest_disc:1067 | tank did: holy shield
      2301.5 hit   8250 晶化看护者#8 melee TARGETED
   damage in window: TARGETED 晶化看护者 melee 17336 (79%); TARGETED 晶化守护者 melee 4658 (21%)
   gap 15.5 yd at 2299 s -> 11.4 at death; closed by the victim +4.1 yd, by the tank +0.0 yd
```

