# 死亡表：docs/investigations/pos-ambush-2026-12-15/a1

8 场，10 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | a1/realm1 | 2521 s (42:01) | rogue_assassination:1133 | pack 1352 1xWrathbone Skeleton (hold/from at node 1343, 6.5 yd off: pulled from 12 yd the tank walked back down to 987,-140 and the Skeleton never left its spot 15 yd above, in combat on heal threat, 100-130 s in pos_open/icyfw/forge2 and 300 s to an abort in pos_open2 r4; pack 1376 is 27 yd on) (2 yd) | damage in window: TARGETED 怒骨骷髅 melee 21951 (100%)<br>gap 43.9 yd at 2515 s -> 35.2 at death; closed by the victim +2.1 yd, by the tank +6.6 yd | replay/a1-realm1.html#t=2518 (数据目录截图 `replay/a1-realm1-2518.png`) | 2411.9 坦克避冰柱下坡，骷髅两次无路脱战，盗贼独留高处吃五次普攻 21951 | B 坦克避冰柱时优先向已开战的上坡骷髅靠近 |
| 2 | a1/realm2 | 2356 s (39:16) | shaman_elemental:1135 | pack 1352 1xWrathbone Skeleton (hold/from at node 1343, 6.5 yd off: pulled from 12 yd the tank walked back down to 987,-140 and the Skeleton never left its spot 15 yd above, in combat on heal threat, 100-130 s in pos_open/icyfw/forge2 and 300 s to an abort in pos_open2 r4; pack 1376 is 27 yd on) (12 yd) | damage in window: TARGETED 阵亡的战士 melee 14705 (75%); TARGETED 阵亡的战士 Arcing Slice 4941 (25%)<br>gap 12.4 yd at 2341 s -> 3.4 at death; closed by the victim +11.8 yd, by the tank -2.0 yd | replay/a1-realm2.html#t=2353 (数据目录截图 `replay/a1-realm2-2353.png`) | 第二拉萨满跟过坦克，两战士先锁萨满，4.43 秒 19646 | B 在 1343 留队，坦克独自到 1360 开怪 |
| 3 | a1/realm3 | 524 s (8:44) | mage_fire:1134 | pack 194 6xSkeletal Slave, 1xDeathwhisper Necrolyte; the Necrolyte patrols (path 2022730) from (610.9,99.5) past the ghoul pack to (622.8,183.7): pulled first, at the south end, from node 193 (35 yd from the ghouls) (19 yd) | damage in window: CAST 亡语者暗影法师 Shadow Bolt 10561 (72%); TARGETED 饥饿的食尸鬼 melee 4104 (28%)<br>gap 25.3 yd at 513 s -> 14.4 at death; closed by the victim +14.6 yd, by the tank -3.6 yd | replay/a1-realm3.html#t=521 (数据目录截图 `replay/a1-realm3-521.png`) | 518.802 法师先变羊，四只先锁法师，4104 普攻加 10561 暗影箭 | B 只关 196 开怪前控制 |
| 4 | a1/realm3 | 1530 s (25:30) | priest_disc:1132 | pack 844 1xPlagueborn Horror (19 yd) | damage in window: SPLASH 爆裂之珠 Explosive Barrage 22503 (100%)<br>gap 24.9 yd at 1516 s -> 3.6 at death; closed by the victim +20.3 yd, by the tank +4.1 yd | replay/a1-realm3.html#t=1527 (数据目录截图 `replay/a1-realm3-1527.png`) | 坦克躲球绕到建筑另一边，返位穿楼，牧师为治疗走到坦克脚下，五次溅射 22503 | B 坦克躲球优先在固定坦位周围的安全点落脚 |
| 5 | a1/realm4 | 2228 s (37:08) | paladin_prot:1131 | summoned 1040 second ambush, upper (8 yd) | damage in window: TARGETED 阵亡的战士 melee 29704 (45%); TARGETED 阵亡的战士 Arcing Slice 19964 (30%); TARGETED 怒骨冰骸 Frostbolt 15397 (23%); TARGETED 怒骨冰骸 melee 1574 (2%)<br>gap 0.0 yd at 2213 s -> 0.0 at death; closed by the victim -26.8 yd, by the tank -26.8 yd | replay/a1-realm4.html#t=2225 (数据目录截图 `replay/a1-realm4-2225.png`) | 坦克回头追已嘲住的冰骸，四战士在背后五帧，19.6 秒交自救，27 秒两斩超过剩余 7219 | B 三名以上战士贴身时暂不追打自己的远处冰骸 |
| 6 | a1/realm4 | 2236 s (37:16) | priest_disc:1132 | summoned 1040 second ambush, upper (29 yd) | damage in window: TARGETED 阵亡的战士 Arcing Slice 10754 (55%); TARGETED 阵亡的战士 melee 8867 (45%)<br>gap 22.6 yd at 2229 s -> 22.6 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/a1-realm4.html#t=2233 (数据目录截图 `replay/a1-realm4-2233.png`) | 倒坦后战士 504 等追上牧师，2236 秒斩杀 | 同第 5 行，先防止倒坦 |
| 7 | a1/realm4 | 2242 s (37:22) | rogue_assassination:1133 | summoned 1040 second ambush, upper (8 yd) | damage in window: TARGETED 阵亡的战士 melee 28671 (100%)<br>gap 17.8 yd at 2229 s -> 7.9 at death; closed by the victim +9.9 yd, by the tank +0.0 yd | replay/a1-realm4.html#t=2239 (数据目录截图 `replay/a1-realm4-2239.png`) | 倒坦后盗贼留在坡上，501 等战士转火 | 同第 5 行，先防止倒坦 |
| 8 | a1/realm4 | 2244 s (37:24) | mage_fire:1134 | summoned 1040 second ambush, upper (26 yd) | damage in window: TARGETED 阵亡的战士 melee 40023 (100%)<br>gap 19.1 yd at 2229 s -> 19.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/a1-realm4.html#t=2241 (数据目录截图 `replay/a1-realm4-2241.png`) | 倒坦后法师在坡下被 504 等战士接手 | 同第 5 行，先防止倒坦 |
| 9 | a1/realm4 | 2890 s (48:10) | shaman_elemental:1135 | summoned 1680 Scourgelord Tyrannus (20 yd) | damage in window: SPLASH 霜牙 Icy Blast 15572 (67%); DOT 霜牙 Icy Blast 7528 (33%)<br>gap 43.4 yd at 2884 s -> 38.2 at death; closed by the victim +3.1 yd, by the tank +2.1 yd | replay/a1-realm4.html#t=2887 (数据目录截图 `replay/a1-realm4-2887.png`) | 萨满为保射程沿冰面向北慢走，5 秒仍在圈内，第二发溅射 8087 | B 远程输出优先走短路出冰面 |
| 10 | a1/realm4 | 2893 s (48:13) | shaman_elemental:1135 | summoned 1680 Scourgelord Tyrannus (20 yd) | damage in window: SPLASH 霜牙 Icy Blast 15572 (55%); DOT 霜牙 Icy Blast 12522 (45%)<br>gap 43.4 yd at 2884 s -> 37.5 at death; closed by the victim +3.3 yd, by the tank +2.6 yd | replay/a1-realm4.html#t=2890 (数据目录截图 `replay/a1-realm4-2890.png`) | 2891.922 原地复生 21169 后仍在第二块冰面，连吃两跳 2497 | B 同第 9 行。复生时机未改，独立风险保留。事件表两死，结算只计一次 |

## 逐次倒推

### 1. a1/realm1 2521 s (42:01) rogue_assassination:1133

```
== rogue_assassination:1133 died at 2521.1 s; tank paladin_prot:1131; window 2506.1-2521.1 s
 2506 hp 18524/18524 gap  39.0 | near: 怒骨骷髅#29@2->paladin_prot:1131
 2507 hp 18524/18524 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨骷髅#29@2->paladin_prot:1131
 2508 hp 18524/18524 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨骷髅#29@2->paladin_prot:1131
 2509 hp 18524/18524 gap  39.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨骷髅#29@2->paladin_prot:1131
      2509.6 hit   4567 怒骨骷髅#29 melee TARGETED
 2510 hp 13957/18524 gap  36.2 moved v 0.0 t 3.1 (gap -2.8) | near: 怒骨骷髅#29@2->rogue_assassination:1133 | tank did: collapsing icicle
 2511 hp 13957/18524 gap  38.8 moved v 0.0 t 3.5 (gap +2.6) | near: 怒骨骷髅#29@2->rogue_assassination:1133
      2511.6 hit   3870 怒骨骷髅#29 melee TARGETED
 2512 hp 10087/18524 gap  36.4 moved v 0.0 t 3.0 (gap -2.4) | near: 怒骨骷髅#29@2->rogue_assassination:1133
 2513 hp 10087/18524 gap  39.4 moved v 0.0 t 3.0 (gap +3.0) | near: 怒骨骷髅#29@2->rogue_assassination:1133
 2514 hp 10087/18524 gap  40.7 moved v 0.0 t 1.8 (gap +1.3) | near: 怒骨骷髅#29@2->rogue_assassination:1133
 2515 hp 10087/18524 gap  43.9 moved v 0.0 t 3.5 (gap +3.2) | near: 怒骨骷髅#29@2->rogue_assassination:1133
      2515.6 hit   4002 怒骨骷髅#29 melee TARGETED
 2516 hp  6085/18524 gap  42.8 moved v 0.0 t 1.8 (gap -1.1) | near: 怒骨骷髅#29@2->rogue_assassination:1133
 2517 hp  6085/18524 gap  41.7 moved v 0.0 t 1.7 (gap -1.1) | near: 怒骨骷髅#29@2->rogue_assassination:1133
      2517.6 hit   4536 怒骨骷髅#29 melee TARGETED
 2518 hp  1549/18524 gap  35.1 moved v 0.0 t 6.8 (gap -6.6) | near: 怒骨骷髅#29@2->rogue_assassination:1133
 2519 hp  1549/18524 gap  35.7 moved v 0.0 t 0.6 (gap +0.6) | near: 怒骨骷髅#29@2->rogue_assassination:1133
 2520 hp  1658/18524 gap  37.3 moved v 0.0 t 1.7 (gap +1.6) | near: 怒骨骷髅#29@2->0
 2521 hp     0/16384 gap  35.2 moved v 2.3 t 0.0 (gap -2.1) | near: 怒骨骷髅#29@4->0
      2521.1 hit   4976 怒骨骷髅#29 melee TARGETED
   damage in window: TARGETED 怒骨骷髅 melee 21951 (100%)
   gap 43.9 yd at 2515 s -> 35.2 at death; closed by the victim +2.1 yd, by the tank +6.6 yd
```

### 2. a1/realm2 2356 s (39:16) shaman_elemental:1135

```
== shaman_elemental:1135 died at 2356.6 s; tank paladin_prot:1131; window 2341.6-2356.6 s
 2341 hp 15343/17239 gap  12.4 | near: 怒骨骷髅#56@4->paladin_prot:1131 | tank did: reach melee
 2342 hp 15343/17239 gap   9.6 moved v 0.0 t 3.7 (gap -2.7) | near: 怒骨骷髅#56@9->paladin_prot:1131
 2343 hp 15343/17239 gap   9.5 moved v 0.0 t 0.1 (gap -0.1) | near: 怒骨骷髅#56@7->paladin_prot:1131
 2344 hp 15343/17239 gap   9.5 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨骷髅#56@7->paladin_prot:1131
 2345 hp 15343/17239 gap   9.5 moved v 0.0 t 0.0 (gap -0.0)
 2346 hp 15400/17239 gap   7.5 moved v 0.0 t 2.2 (gap -2.0) | tank did: dungeon run advance
 2347 hp 15400/17239 gap   3.4 moved v 0.0 t 6.7 (gap -4.1)
 2348 hp 15457/17239 gap   3.4 moved v 0.0 t 0.2 (gap -0.0) | tank did: dungeon run advance
 2349 hp 15457/17239 gap   7.5 moved v 6.5 t 5.8 (gap +3.2) | near: 塌落的冰锥#721@7->0 | tank did: dungeon run advance
 2350 hp 15514/17239 gap  11.3 moved v 3.0 t 7.1 (gap +3.8) | tank did: drop target
 2351 hp 15514/17239 gap   7.0 moved v 5.4 t 0.7 (gap -4.3)
 2352 hp 15571/17239 gap   1.7 moved v 7.3 t 0.0 (gap -5.3) | tank did: pull end
 2353 hp 15571/17239 gap   3.4 moved v 2.6 t 0.0 (gap +1.6) | near: 阵亡的战士#72@10->shaman_elemental:1135
      2353.7 hit   2958 阵亡的战士#72 melee TARGETED
 2354 hp 12613/17239 gap   3.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#72@3->shaman_elemental:1135, 阵亡的战士#47@5->shaman_elemental:1135 | tank did: dungeon run advance
      2354.1 hit   3393 阵亡的战士#47 melee TARGETED
 2355 hp 12368/17239 gap   3.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#47@3->shaman_elemental:1135, 阵亡的战士#72@3->shaman_elemental:1135 | tank did: drop target
      2355.7 hit   6110 阵亡的战士#72 melee TARGETED
 2356 hp  6258/17239 gap   3.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#47@3->shaman_elemental:1135, 阵亡的战士#72@3->shaman_elemental:1135
      2356.1 hit   2244 阵亡的战士#47 melee TARGETED
      2356.6 hit   4941 阵亡的战士#47 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 melee 14705 (75%); TARGETED 阵亡的战士 Arcing Slice 4941 (25%)
   gap 12.4 yd at 2341 s -> 3.4 at death; closed by the victim +11.8 yd, by the tank -2.0 yd
```

### 3. a1/realm3 524 s (8:44) mage_fire:1134

```
== mage_fire:1134 died at 524.3 s; tank paladin_prot:1131; window 509.3-524.3 s
  509 hp 14385/16473 gap   0.0
  510 hp 14436/16473 gap   4.1 moved v 4.8 t 8.8 (gap +13.6) | tank did: dungeon run advance
  511 hp 14436/16473 gap  16.6 moved v 3.7 t16.1 (gap +13.3)
  512 hp 14487/16473 gap  21.7 moved v 2.9 t 2.3 (gap +5.1)
  513 hp 14487/16473 gap  25.3 moved v 3.7 t 0.0 (gap +3.6)
  514 hp 14538/16473 gap  18.9 moved v 6.6 t 0.0 (gap -6.4)
  515 hp 14538/16473 gap  18.9 moved v 0.0 t 0.0 (gap -0.0)
  516 hp 14589/16473 gap  11.6 moved v 7.5 t 0.0 (gap -7.2)
  517 hp 14589/16473 gap  10.8 moved v 1.0 t 0.0 (gap -0.9) | tank did: trash cc mark
  518 hp 14640/16473 gap  10.8 moved v 0.0 t 0.0 (gap -0.0)
  519 hp 14640/16473 gap  10.8 moved v 0.0 t 0.0 (gap -0.0)
  520 hp 14640/16473 gap  10.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: drop target
  521 hp 14640/16473 gap  15.1 moved v 0.0 t 4.5 (gap +4.4) | tank did: reach melee
  522 hp 14640/16473 gap  15.1 moved v 0.0 t 0.0 (gap -0.0) | near: 饥饿的食尸鬼#204@7->mage_fire:1134 | tank did: check mount state
      522.6 hit   4104 饥饿的食尸鬼#204 melee TARGETED
  523 hp 10536/16473 gap  15.1 moved v 0.0 t 0.0 (gap -0.0) | near: 饥饿的食尸鬼#204@7->paladin_prot:1131 | tank did: tank assist
  524 hp 10536/16473 gap  14.4 moved v 0.0 t 0.9 (gap -0.7) | tank did: tank assist
      524.3 hit  10561 亡语者暗影法师#141 Shadow Bolt CAST(on him; meleeing paladin_prot:1131)
   damage in window: CAST 亡语者暗影法师 Shadow Bolt 10561 (72%); TARGETED 饥饿的食尸鬼 melee 4104 (28%)
   gap 25.3 yd at 513 s -> 14.4 at death; closed by the victim +14.6 yd, by the tank -3.6 yd
```

### 4. a1/realm3 1530 s (25:30) priest_disc:1132

```
== priest_disc:1132 died at 1530.8 s; tank paladin_prot:1131; window 1515.8-1530.8 s
 1515 hp 17050/17050 gap  18.1 | near: 爆裂之珠#481@5->0
 1516 hp 17050/17050 gap  24.9 moved v 6.7 t 2.4 (gap +6.8) | tank did: ick and krick
 1517 hp 17050/17050 gap  18.9 moved v 6.0 t 0.0 (gap -6.0) | near: 爆裂之珠#481@6->0, 爆裂之珠#486@6->0
 1518 hp 17050/17050 gap  19.0 moved v 5.4 t 0.0 (gap +0.1) | near: 爆裂之珠#481@8->0, 爆裂之珠#486@9->0, 爆裂之珠#474@10->0
 1519 hp 17050/17050 gap  18.9 moved v 2.6 t 0.0 (gap -0.1) | near: 爆裂之珠#491@3->0, 爆裂之珠#481@6->0, 爆裂之珠#486@7->0
 1520 hp 17050/17050 gap  17.8 moved v 3.4 t 0.0 (gap -1.2) | near: 爆裂之珠#481@5->0, 爆裂之珠#491@7->0, 爆裂之珠#486@7->0
 1521 hp 17050/17050 gap  10.0 moved v 6.5 t 2.5 (gap -7.4) | near: 爆裂之珠#481@3->0, 爆裂之珠#496@6->0
 1522 hp 17050/17050 gap   9.6 moved v 6.0 t 5.2 (gap +0.4) | near: 伊克#153@7->paladin_prot:1131, 科瑞克#154@7->0, 爆裂之珠#487@8->0, 爆裂之珠#492@8->0, 爆裂之珠#497@8->0, 爆裂之珠#481@8->0 ...
 1523 hp 17050/17050 gap   2.5 moved v 7.2 t 2.4 (gap -6.6) | near: 科瑞克#154@4->0, 伊克#153@4->paladin_prot:1131, 爆裂之珠#502@5->0, 爆裂之珠#501@6->0, 爆裂之珠#487@7->0, 爆裂之珠#492@7->0 ...
 1524 hp 17050/17050 gap   0.0 moved v 2.5 t 0.0 (gap -2.5) | near: 科瑞克#154@2->0, 伊克#153@2->paladin_prot:1131, 爆裂之珠#502@2->0, 爆裂之珠#487@5->0, 爆裂之珠#492@5->0, 爆裂之珠#497@5->0 ...
      1524.8 hit   5587 爆裂之珠#497 Explosive Barrage SPLASH(on 0)
 1525 hp 11463/17050 gap   3.1 moved v 3.1 t 0.0 (gap +3.1) | near: 伊克#153@1->paladin_prot:1131, 科瑞克#154@1->0, 爆裂之珠#492@2->0, 爆裂之珠#497@2->0, 爆裂之珠#502@3->0, 爆裂之珠#507@3->0 ...
 1526 hp 11463/17050 gap   3.1 moved v 2.0 t 0.0 (gap -0.0) | near: 伊克#153@2->paladin_prot:1131, 科瑞克#154@2->0, 爆裂之珠#507@3->0, 爆裂之珠#506@3->0, 爆裂之珠#492@4->0, 爆裂之珠#497@4->0 ...
      1526.8 hit   5587 爆裂之珠#502 Explosive Barrage SPLASH(on 0)
 1527 hp  7072/17050 gap   1.4 moved v 2.7 t 3.4 (gap -1.1) | near: 爆裂之珠#497@2->0, 伊克#153@2->paladin_prot:1131, 科瑞克#154@2->0, 爆裂之珠#511@3->0, 爆裂之珠#502@3->0, 爆裂之珠#507@4->0 ... | tank did: ick and krick
 1528 hp  7072/17050 gap   3.1 moved v 2.5 t 1.8 (gap +2.9) | near: 爆裂之珠#502@3->0, 爆裂之珠#497@3->0, 伊克#153@4->paladin_prot:1131, 科瑞克#154@4->0, 爆裂之珠#506@5->0, 爆裂之珠#507@5->0 ... | tank did: ick and krick
      1528.8 hit    155 爆裂之珠#507 Explosive Barrage SPLASH(on 0)
      1528.8 hit   5587 爆裂之珠#506 Explosive Barrage SPLASH(on 0)
 1529 hp  1330/17050 gap   3.4 moved v 4.2 t 2.3 (gap -4.3) | near: 爆裂之珠#511@1->0, 伊克#153@1->paladin_prot:1131, 科瑞克#154@1->0, 爆裂之珠#507@2->0, 爆裂之珠#512@2->0, 爆裂之珠#506@2->0 ...
 1530 hp  1330/17050 gap   3.6 moved v 3.2 t 2.2 (gap -1.8) | near: 科瑞克#154@2->0, 伊克#153@2->paladin_prot:1131, 爆裂之珠#511@3->0, 爆裂之珠#502@5->0, 爆裂之珠#507@5->0, 爆裂之珠#512@5->0 ... | tank did: ick and krick
      1530.8 hit   5587 爆裂之珠#512 Explosive Barrage SPLASH(on 0)
   damage in window: SPLASH 爆裂之珠 Explosive Barrage 22503 (100%)
   gap 24.9 yd at 1516 s -> 3.6 at death; closed by the victim +20.3 yd, by the tank +4.1 yd
```

### 5. a1/realm4 2228 s (37:08) paladin_prot:1131

```
== paladin_prot:1131 died at 2228.8 s; tank paladin_prot:1131; window 2213.8-2228.8 s
 2213 hp 12937/26874 gap   0.0 | near: Frostbite Invisible Stalker#527@2->0, 怒骨冰骸#506@3->shaman_elemental:1135, 阵亡的战士#502@3->paladin_prot:1131, 阵亡的战士#501@3->paladin_prot:1131, 阵亡的战士#503@3->paladin_prot:1131, 阵亡的战士#504@3->paladin_prot:1131
 2214 hp 16921/26874 gap   0.0 moved v 8.1 t 8.1 (gap +16.1) | near: 阵亡的战士#501@3->paladin_prot:1131, 阵亡的战士#503@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131, 阵亡的战士#504@3->paladin_prot:1131
      2214.1 hit   1182 阵亡的战士#504 Arcing Slice TARGETED
      2214.2 hit   1221 阵亡的战士#501 Arcing Slice TARGETED
 2215 hp 19304/26874 gap   0.0 moved v 3.2 t 3.2 (gap +6.3) | near: 阵亡的战士#501@1->paladin_prot:1131, 阵亡的战士#503@1->paladin_prot:1131, 阵亡的战士#502@1->paladin_prot:1131, 阵亡的战士#504@1->paladin_prot:1131
      2215.3 hit    721 阵亡的战士#504 melee TARGETED
 2216 hp 18583/26874 gap   0.0 moved v 0.9 t 0.9 (gap +1.7) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#502@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131, 阵亡的战士#501@2->paladin_prot:1131 | tank did: tank assist
      2216.4 hit   1939 怒骨冰骸#505 Frostbolt TARGETED
 2217 hp 16644/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@2->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131, 阵亡的战士#501@2->paladin_prot:1131 | tank did: tank assist
      2217.3 hit    711 阵亡的战士#504 melee TARGETED
 2218 hp 22161/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#502@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131, 阵亡的战士#501@2->paladin_prot:1131 | tank did: reach melee
      2218.9 hit   1075 阵亡的战士#502 melee TARGETED
 2219 hp 21086/26874 gap   0.0 moved v 0.7 t 0.7 (gap +1.4) | near: 阵亡的战士#502@1->paladin_prot:1131, 阵亡的战士#501@2->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131 | tank did: holy shield
      2219.3 hit   1404 阵亡的战士#504 melee TARGETED
 2220 hp 19682/26874 gap   0.0 moved v 8.0 t 8.0 (gap +16.0) | near: 阵亡的战士#503@3->paladin_prot:1131, 阵亡的战士#504@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131, 阵亡的战士#501@3->paladin_prot:1131, 怒骨冰骸#506@8->paladin_prot:1131
      2220.4 hit   1145 怒骨冰骸#506 melee TARGETED
      2220.8 hit   2285 阵亡的战士#502 Arcing Slice TARGETED
      2220.9 hit   1155 阵亡的战士#502 melee TARGETED
 2221 hp 16728/26874 gap   0.0 moved v 3.4 t 3.4 (gap +6.8) | near: 阵亡的战士#501@1->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131, 阵亡的战士#502@2->paladin_prot:1131, 怒骨冰骸#506@4->paladin_prot:1131
      2221.1 hit   3771 阵亡的战士#503 Arcing Slice TARGETED
      2221.1 hit   2599 阵亡的战士#501 melee TARGETED
      2221.2 hit   2365 阵亡的战士#503 melee TARGETED
      2221.3 hit   2064 阵亡的战士#504 melee TARGETED
      2221.3 hit   4091 阵亡的战士#501 Arcing Slice TARGETED
      2221.3 hit      0 阵亡的战士#504 Arcing Slice TARGETED
 2222 hp 13868/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@1->paladin_prot:1131, 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#501@1->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 怒骨冰骸#506@4->shaman_elemental:1135
      2222.9 hit      0 阵亡的战士#502 melee TARGETED
 2223 hp 18953/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#501@1->paladin_prot:1131, 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#502@2->paladin_prot:1131, 怒骨冰骸#506@4->shaman_elemental:1135 | tank did: righteous defense
      2223.2 hit      0 阵亡的战士#501 melee TARGETED
      2223.2 hit   2472 阵亡的战士#503 melee TARGETED
      2223.3 hit   2573 阵亡的战士#504 melee TARGETED
      2223.5 hit    429 怒骨冰骸#506 melee TARGETED
      2223.6 hit   6256 怒骨冰骸#505 Frostbolt TARGETED
 2224 hp 12299/26874 gap   0.0 moved v 0.3 t 0.3 (gap +0.6) | near: 阵亡的战士#503@1->paladin_prot:1131, 阵亡的战士#501@1->paladin_prot:1131, 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#502@1->paladin_prot:1131, 怒骨冰骸#506@5->paladin_prot:1131
      2224.9 hit   2583 阵亡的战士#502 melee TARGETED
 2225 hp 13416/26874 gap   0.0 moved v 1.0 t 1.0 (gap +1.9) | near: 阵亡的战士#501@1->paladin_prot:1131, 阵亡的战士#503@1->paladin_prot:1131, 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131 | tank did: tank assist
      2225.2 hit   3035 阵亡的战士#501 melee TARGETED
      2225.3 hit    645 阵亡的战士#504 melee TARGETED
 2226 hp 14269/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#501@1->paladin_prot:1131, 阵亡的战士#503@1->paladin_prot:1131, 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131
      2226.9 hit   3413 阵亡的战士#502 melee TARGETED
 2227 hp  5285/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#501@1->paladin_prot:1131, 阵亡的战士#503@1->paladin_prot:1131, 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131 | tank did: tank assist
      2227.1 hit   7202 怒骨冰骸#505 Frostbolt TARGETED
      2227.2 hit   2184 阵亡的战士#501 melee TARGETED
      2227.2 hit    705 阵亡的战士#503 melee TARGETED
 2228 hp  7219/26874 gap   0.0 moved v 1.4 t 1.4 (gap +2.8) | near: 阵亡的战士#501@1->paladin_prot:1131, 阵亡的战士#502@1->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131
      2228.6 hit   3996 阵亡的战士#503 Arcing Slice TARGETED
      2228.8 hit   3418 阵亡的战士#504 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 melee 29704 (45%); TARGETED 阵亡的战士 Arcing Slice 19964 (30%); TARGETED 怒骨冰骸 Frostbolt 15397 (23%); TARGETED 怒骨冰骸 melee 1574 (2%)
   gap 0.0 yd at 2213 s -> 0.0 at death; closed by the victim -26.8 yd, by the tank -26.8 yd
```

### 6. a1/realm4 2236 s (37:16) priest_disc:1132

```
== priest_disc:1132 died at 2236.4 s; tank paladin_prot:1131; window 2221.4-2236.4 s
 2221 hp 16110/16110 gap  21.1
 2222 hp 16110/16110 gap  21.1 moved v 0.0 t 0.0 (gap -0.0)
 2223 hp 16110/16110 gap  21.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: righteous defense
 2224 hp 16110/16110 gap  21.4 moved v 0.0 t 0.3 (gap +0.3)
 2225 hp 16110/16110 gap  22.3 moved v 0.0 t 1.0 (gap +0.9) | tank did: tank assist
 2226 hp 16110/16110 gap  22.3 moved v 0.0 t 0.0 (gap -0.0)
 2227 hp 16110/16110 gap  22.3 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 2228 hp 16110/16110 gap  22.6 moved v 0.0 t 1.4 (gap +0.3)
 2229 hp 16110/16110 gap  22.6 moved v 0.0 t 0.1 (gap +0.0)
 2230 hp 16110/16110 gap  22.6 moved v 0.0 t 0.0 (gap -0.0)
 2231 hp 16110/16110 gap  22.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@6->mage_fire:1134, 阵亡的战士#504@6->mage_fire:1134, 阵亡的战士#501@6->mage_fire:1134, 阵亡的战士#502@9->mage_fire:1134
 2232 hp 16110/16110 gap  22.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@6->mage_fire:1134, 阵亡的战士#504@6->mage_fire:1134, 阵亡的战士#501@6->mage_fire:1134, 阵亡的战士#502@7->mage_fire:1134
 2233 hp 16110/16110 gap  22.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@6->mage_fire:1134, 阵亡的战士#503@6->mage_fire:1134, 阵亡的战士#504@6->mage_fire:1134, 阵亡的战士#501@6->mage_fire:1134
 2234 hp 16110/16110 gap  22.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#501@5->priest_disc:1132, 阵亡的战士#503@5->priest_disc:1132, 阵亡的战士#504@5->priest_disc:1132, 阵亡的战士#502@5->priest_disc:1132
      2234.6 hit   1351 阵亡的战士#504 melee TARGETED
      2234.6 hit   3807 阵亡的战士#503 melee TARGETED
      2234.7 hit   3709 阵亡的战士#501 melee TARGETED
 2235 hp 10529/16110 gap  22.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@3->priest_disc:1132, 阵亡的战士#503@3->priest_disc:1132, 阵亡的战士#504@3->priest_disc:1132, 阵亡的战士#501@3->priest_disc:1132
      2235.3 hit      0 阵亡的战士#502 melee TARGETED
 2236 hp 10529/16110 gap  22.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@3->priest_disc:1132, 阵亡的战士#503@3->priest_disc:1132, 阵亡的战士#504@3->priest_disc:1132, 阵亡的战士#501@3->priest_disc:1132
      2236.3 hit   3981 阵亡的战士#501 Arcing Slice TARGETED
      2236.4 hit   6773 阵亡的战士#504 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 Arcing Slice 10754 (55%); TARGETED 阵亡的战士 melee 8867 (45%)
   gap 22.6 yd at 2229 s -> 22.6 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 7. a1/realm4 2242 s (37:22) rogue_assassination:1133

```
== rogue_assassination:1133 died at 2242.3 s; tank paladin_prot:1131; window 2227.3-2242.3 s
 2227 hp 18524/18524 gap   9.2 | near: 怒骨冰骸#505@7->paladin_prot:1131, 阵亡的战士#504@9->paladin_prot:1131, 阵亡的战士#503@9->paladin_prot:1131, 阵亡的战士#501@9->paladin_prot:1131 | tank did: tank assist
 2228 hp 18524/18524 gap  17.1 moved v 6.8 t 1.4 (gap +7.9) | near: 怒骨冰骸#505@2->paladin_prot:1131
 2229 hp 18524/18524 gap  17.8 moved v 0.7 t 0.1 (gap +0.8) | near: 怒骨冰骸#505@3->priest_disc:1132
 2230 hp 18524/18524 gap  17.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#505@3->priest_disc:1132
 2231 hp 18524/18524 gap  17.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#505@3->priest_disc:1132
 2232 hp 18524/18524 gap  17.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#505@3->shaman_elemental:1135
 2233 hp 18524/18524 gap  16.1 moved v 1.8 t 0.0 (gap -1.8) | near: 怒骨冰骸#505@5->shaman_elemental:1135
 2234 hp 18524/18524 gap  10.7 moved v 6.0 t 0.0 (gap -5.3) | near: 怒骨冰骸#505@6->shaman_elemental:1135
 2235 hp 18524/18524 gap   7.9 moved v 4.7 t 0.0 (gap -2.8) | near: 怒骨冰骸#505@1->shaman_elemental:1135
 2236 hp 18524/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#505@1->shaman_elemental:1135
 2237 hp 18524/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#505@1->shaman_elemental:1135
 2238 hp 18524/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#505@1->shaman_elemental:1135, 阵亡的战士#504@7->rogue_assassination:1133, 阵亡的战士#503@7->rogue_assassination:1133, 阵亡的战士#501@7->rogue_assassination:1133
      2238.3 hit   4207 阵亡的战士#504 melee TARGETED
      2238.3 hit   3683 阵亡的战士#501 melee TARGETED
      2238.3 hit   4526 阵亡的战士#503 melee TARGETED
 2239 hp  6108/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#505@1->shaman_elemental:1135, 阵亡的战士#504@3->rogue_assassination:1133, 阵亡的战士#503@3->rogue_assassination:1133, 阵亡的战士#501@3->rogue_assassination:1133
 2240 hp  6108/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#505@1->shaman_elemental:1135, 阵亡的战士#503@3->rogue_assassination:1133, 阵亡的战士#501@3->rogue_assassination:1133, 阵亡的战士#504@3->rogue_assassination:1133, 阵亡的战士#502@6->rogue_assassination:1133
      2240.3 hit   3488 阵亡的战士#504 melee TARGETED
 2241 hp  7389/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#505@1->shaman_elemental:1135, 阵亡的战士#502@3->rogue_assassination:1133, 阵亡的战士#503@3->rogue_assassination:1133, 阵亡的战士#501@3->rogue_assassination:1133, 阵亡的战士#504@3->rogue_assassination:1133
 2242 hp  7389/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#505@1->shaman_elemental:1135, 阵亡的战士#502@3->rogue_assassination:1133, 阵亡的战士#503@3->rogue_assassination:1133, 阵亡的战士#501@3->rogue_assassination:1133, 阵亡的战士#504@3->rogue_assassination:1133
      2242.3 hit   4337 阵亡的战士#504 melee TARGETED
      2242.3 hit   8430 阵亡的战士#501 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 28671 (100%)
   gap 17.8 yd at 2229 s -> 7.9 at death; closed by the victim +9.9 yd, by the tank +0.0 yd
```

### 8. a1/realm4 2244 s (37:24) mage_fire:1134

```
== mage_fire:1134 died at 2244.3 s; tank paladin_prot:1131; window 2229.3-2244.3 s
 2229 hp 16473/16473 gap  19.1
 2230 hp 16473/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#504@9->mage_fire:1134, 阵亡的战士#503@9->mage_fire:1134, 阵亡的战士#501@9->mage_fire:1134, 阵亡的战士#502@10->mage_fire:1134
      2230.6 hit   4410 阵亡的战士#504 melee TARGETED
      2230.6 hit   3505 阵亡的战士#503 melee TARGETED
      2230.7 hit   5190 阵亡的战士#501 melee TARGETED
 2231 hp  9068/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#501@3->mage_fire:1134, 阵亡的战士#502@6->mage_fire:1134
      2231.3 hit      0 阵亡的战士#502 melee TARGETED
 2232 hp 12214/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#501@3->mage_fire:1134, 阵亡的战士#502@3->mage_fire:1134
      2232.6 hit   2347 阵亡的战士#504 melee TARGETED
      2232.6 hit   4079 阵亡的战士#503 melee TARGETED
      2232.7 hit   4293 阵亡的战士#501 melee TARGETED
 2233 hp  4592/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@3->mage_fire:1134, 阵亡的战士#503@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#501@3->mage_fire:1134
      2233.3 hit   4077 阵亡的战士#502 melee TARGETED
 2234 hp  3697/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#501@1->priest_disc:1132, 阵亡的战士#503@2->priest_disc:1132, 阵亡的战士#504@2->priest_disc:1132, 阵亡的战士#502@2->priest_disc:1132
 2235 hp 10154/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#501@1->priest_disc:1132, 阵亡的战士#504@1->priest_disc:1132, 阵亡的战士#503@1->priest_disc:1132, 阵亡的战士#502@1->priest_disc:1132
 2236 hp 10154/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#501@1->priest_disc:1132, 阵亡的战士#503@1->priest_disc:1132, 阵亡的战士#502@1->priest_disc:1132, 阵亡的战士#504@2->priest_disc:1132
 2237 hp 10154/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@2->524, 阵亡的战士#501@4->rogue_assassination:1133, 阵亡的战士#503@4->rogue_assassination:1133, 阵亡的战士#504@5->rogue_assassination:1133
 2238 hp 10154/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@4->rogue_assassination:1133
 2239 hp 10154/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@8->rogue_assassination:1133
 2240 hp 10154/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0)
 2241 hp 10154/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0)
 2242 hp 10154/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0)
 2243 hp 10154/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0)
      2244.0 hit   3000 阵亡的战士#503 melee TARGETED
 2244 hp  7154/16473 gap  19.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#501@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#502@4->mage_fire:1134, 阵亡的战士#503@4->mage_fire:1134
      2244.2 hit   4299 阵亡的战士#502 melee TARGETED
      2244.3 hit   4823 阵亡的战士#504 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 40023 (100%)
   gap 19.1 yd at 2229 s -> 19.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 9. a1/realm4 2890 s (48:10) shaman_elemental:1135

```
== shaman_elemental:1135 died at 2890.8 s; tank paladin_prot:1131; window 2875.8-2890.8 s
 2875 hp 17239/17239 gap  24.4
 2876 hp 17239/17239 gap  24.4 moved v 0.0 t 0.0 (gap -0.0)
 2877 hp 17239/17239 gap  24.4 moved v 0.0 t 0.0 (gap -0.0)
 2878 hp 17239/17239 gap  24.4 moved v 0.0 t 0.0 (gap -0.0)
 2879 hp 17239/17239 gap  24.4 moved v 0.0 t 0.0 (gap -0.0)
 2880 hp 17239/17239 gap  24.4 moved v 0.0 t 0.0 (gap -0.0)
 2881 hp 17239/17239 gap  29.3 moved v 0.0 t 6.1 (gap +4.9)
 2882 hp 17239/17239 gap  43.1 moved v 0.0 t15.6 (gap +13.8)
 2883 hp 17239/17239 gap  43.0 moved v 0.0 t 1.4 (gap -0.1)
 2884 hp 17239/17239 gap  43.4 moved v 0.0 t 1.7 (gap +0.3) | tank did: reach melee
 2885 hp 17239/17239 gap  42.2 moved v 0.0 t 1.2 (gap -1.1) | tank did: reach melee
      2885.5 hit   7485 霜牙#178 Icy Blast SPLASH(on 0)
 2886 hp  9754/17239 gap  40.8 moved v 1.0 t 1.0 (gap -1.5) | tank did: reach melee
      2886.5 hit   2592 霜牙#178 Icy Blast DOT
 2887 hp  8358/17239 gap  39.1 moved v 1.9 t 0.9 (gap -1.7) | tank did: reach melee
      2887.5 hit      0 霜牙#178 Icy Blast DOT
 2888 hp  8358/17239 gap  39.3 moved v 1.9 t 1.2 (gap +0.2) | tank did: holy shield
      2888.5 hit      0 霜牙#178 Icy Blast DOT
 2889 hp 12090/17239 gap  38.7 moved v 1.9 t 0.0 (gap -0.6)
      2889.5 hit   2344 霜牙#178 Icy Blast DOT
 2890 hp  9746/17239 gap  38.2 moved v 1.9 t 0.0 (gap -0.5)
      2890.5 hit   2592 霜牙#178 Icy Blast DOT
      2890.8 hit   8087 霜牙#178 Icy Blast SPLASH(on 0)
   damage in window: SPLASH 霜牙 Icy Blast 15572 (67%); DOT 霜牙 Icy Blast 7528 (33%)
   gap 43.4 yd at 2884 s -> 38.2 at death; closed by the victim +3.1 yd, by the tank +2.1 yd
```

### 10. a1/realm4 2893 s (48:13) shaman_elemental:1135

```
== shaman_elemental:1135 died at 2893.8 s; tank paladin_prot:1131; window 2878.8-2893.8 s
 2878 hp 17239/17239 gap  24.4
 2879 hp 17239/17239 gap  24.4 moved v 0.0 t 0.0 (gap -0.0)
 2880 hp 17239/17239 gap  24.4 moved v 0.0 t 0.0 (gap -0.0)
 2881 hp 17239/17239 gap  29.3 moved v 0.0 t 6.1 (gap +4.9)
 2882 hp 17239/17239 gap  43.1 moved v 0.0 t15.6 (gap +13.8)
 2883 hp 17239/17239 gap  43.0 moved v 0.0 t 1.4 (gap -0.1)
 2884 hp 17239/17239 gap  43.4 moved v 0.0 t 1.7 (gap +0.3) | tank did: reach melee
 2885 hp 17239/17239 gap  42.2 moved v 0.0 t 1.2 (gap -1.1) | tank did: reach melee
      2885.5 hit   7485 霜牙#178 Icy Blast SPLASH(on 0)
 2886 hp  9754/17239 gap  40.8 moved v 1.0 t 1.0 (gap -1.5) | tank did: reach melee
      2886.5 hit   2592 霜牙#178 Icy Blast DOT
 2887 hp  8358/17239 gap  39.1 moved v 1.9 t 0.9 (gap -1.7) | tank did: reach melee
      2887.5 hit      0 霜牙#178 Icy Blast DOT
 2888 hp  8358/17239 gap  39.3 moved v 1.9 t 1.2 (gap +0.2) | tank did: holy shield
      2888.5 hit      0 霜牙#178 Icy Blast DOT
 2889 hp 12090/17239 gap  38.7 moved v 1.9 t 0.0 (gap -0.6)
      2889.5 hit   2344 霜牙#178 Icy Blast DOT
 2890 hp  9746/17239 gap  38.2 moved v 1.9 t 0.0 (gap -0.5)
      2890.5 hit   2592 霜牙#178 Icy Blast DOT
      2890.8 hit   8087 霜牙#178 Icy Blast SPLASH(on 0)
 2891 hp     0/14149 gap  38.0 moved v 1.0 t 0.0 (gap -0.2)
 2892 hp  2829/14149 gap  38.0 moved v 0.0 t 0.0 (gap -0.0)
      2892.8 hit   2497 霜牙#178 Icy Blast DOT
 2893 hp   373/14149 gap  37.5 moved v 0.0 t 0.5 (gap -0.5)
      2893.8 hit   2497 霜牙#178 Icy Blast DOT
   damage in window: SPLASH 霜牙 Icy Blast 15572 (55%); DOT 霜牙 Icy Blast 12522 (45%)
   gap 43.4 yd at 2884 s -> 37.5 at death; closed by the victim +3.3 yd, by the tank +2.6 yd
```
