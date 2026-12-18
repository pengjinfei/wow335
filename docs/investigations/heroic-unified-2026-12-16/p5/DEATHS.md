# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/p5

8 场，3 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | p5/realm2 | 665 s (11:05) | rogue_assassination:1158 | pack 561 1xYmirjar Savage, 1xYmirjar Flesh Hunter, 1xBloodthirsty Tundra Wolf (29 yd) | damage in window: TARGETED 伊米亚猎血者 Shoot 10214 (54%); TARGETED 伊米亚野蛮者 melee 4602 (24%); TARGETED 嗜血的苔原狼 melee 4084 (22%)<br>gap 29.1 yd at 651 s -> 4.6 at death; closed by the victim +25.3 yd, by the tank -0.7 yd | replay/p5-realm2.html#t=662 ([截图](replay/p5-realm2-662.png)) | 乌特加德之巅上层平台，路线上 pack 650 之后的那组怪（野蛮者、两只猎血者、狼，站在 (240,-446) 到 (245,-456)）。坦克打完上一组后沿路线又走了 8 码，在离最近的猎血者 17 码处停下喝水，盗贼贴在他身边，牧师在后面 4 码，法师和萨满还在 25 码外。11 秒后四只怪同时进战斗，第一目标都是盗贼（16–26 码），两发射击加两下近战 0.5 秒内 18902，盗贼从满血死亡。回放 662 秒截图已看：全队脱战，坦克和盗贼站在平台边上，四只怪在东边地砖上。真人：打完一组后退到下一组怪的仇恨范围外再休整。 | 不在本批改，和本轮无关：这组怪在 43 场里从来不是拉到的，都是队伍走近被发现（接战时第一目标离怪 8–25 码），第一目标是非坦克 11 次，各版本比例相同（基线 1/8，fix4–5 与确认批 6/21，fix6 2/6，本批 2/8）。属于共性分析里“休整点在怪的仇恨半径内”，记入路线清单：这组怪要加集合点和拉怪点。 |
| 2 | p5/realm2 | 1040 s (17:20) | shaman_elemental:1160 | boss 838 1xSkadi the Ruthless (60 yd) | damage in window: DOT Flame Breath Trigger (Skadi) Freezing Cloud 17500 (100%)<br>gap 23.2 yd at 1036 s -> 21.4 at death; closed by the victim +0.0 yd, by the tank +1.8 yd | replay/p5-realm2.html#t=1037 ([截图](replay/p5-realm2-1037.png)) | 斯卡迪的通道。小怪清完后全队脱战，领队因“萨满蓝量低”原地等，萨满坐在通道里喝水，位置正好在格拉夫下一次吐息的冰霜云线上（最近的吐息触发点 2 码）。吐息来时萨满的“躲冰霜云”触发了但动作失败，2 秒吃 17500 死亡。回放 1037 秒截图已看：法师和萨满并排站在通道南段，萨满身上有饮水，北侧是一串冰冻之云。真人：通道里不坐下喝水，吐息的那半边不站人。 | 不在本批改，没有查清：“躲冰霜云”为什么这两秒走不开（坐着喝水、还是没有落点）没查到底。和本轮的关系：没有证据有关——躲冰霜云的成功/失败次数本批与此前各批同一量级（每场成功 1–22 次、失败 370–730 次），本轮改动只在队员带狼的锁定光环时生效。此前 43 份死亡表没有冰霜云致死，这是第一次；记入之巅副本层清单。 |
| 3 | p5/realm7 | 1567 s (26:07) | priest_disc:1157 | pack 1317 1xYmirjar Dusk Shaman, 2xYmirjar Berserker (17 yd) | damage in window: SPLASH 伊米隆国王 Bane 16684 (100%)<br>gap 33.1 yd at 1552 s -> 20.0 at death; closed by the victim +0.0 yd, by the tank +13.0 yd | replay/p5-realm7.html#t=1564 ([截图](replay/p5-realm7-1564.png)) | 伊米隆国王。牧师站在房间中部离坦克 20 码处没有动，国王走向祖灵船时经过她身边（6 码），此时放出灾祸；他身上的持续伤害在 0.3 秒内连续触发三次灾祸溅射共 16684，牧师从 16000 死亡。灾祸从放出到三次溅射只有 0.3 秒，“灾祸期间离开 10 码”的规则来不及走。回放 1564 秒截图已看：牧师在地毯中段，坦克和盗贼在西侧，法师、萨满在她东侧读条。真人：国王走位时远程和治疗提前让开他要经过的路线；灾祸期间停手。 | 不在本批改，没有查清：国王走向哪条船、路线能否提前预判没查。和本轮的关系：没有证据有关——灾祸走出规则的触发与成功次数本批与此前同一量级（每场触发 7–40 次、成功 1–6 次）。此前 43 份死亡表没有灾祸致死；记入之巅副本层清单。 |

## 逐次倒推

### 1. p5/realm2 665 s (11:05) rogue_assassination:1158

```
== rogue_assassination:1158 died at 665.1 s; tank paladin_prot:1156; window 650.1-665.1 s
  650 hp 18524/18524 gap  29.1 | tank did: dungeon run advance
  651 hp 18524/18524 gap  29.1 moved v 8.1 t 8.1 (gap -0.0) | tank did: add all loot
  652 hp 18524/18524 gap  21.9 moved v 8.1 t 0.7 (gap -7.2) | tank did: drink
  653 hp 18524/18524 gap  14.1 moved v 8.1 t 0.0 (gap -7.8)
  654 hp 18524/18524 gap   6.8 moved v 7.4 t 0.0 (gap -7.3)
  655 hp 18524/18524 gap   1.8 moved v 5.3 t 0.0 (gap -4.9)
  656 hp 18524/18524 gap   1.8 moved v 0.0 t 0.0 (gap -0.0)
  657 hp 18524/18524 gap   1.8 moved v 0.0 t 0.0 (gap -0.0)
  658 hp 18524/18524 gap   1.8 moved v 0.0 t 0.0 (gap -0.0)
  659 hp 18524/18524 gap   1.8 moved v 0.0 t 0.0 (gap -0.0)
  660 hp 18524/18524 gap   1.8 moved v 0.0 t 0.0 (gap -0.0)
  661 hp 18524/18524 gap   1.8 moved v 0.0 t 0.0 (gap -0.0)
  662 hp 18524/18524 gap   1.8 moved v 0.0 t 0.0 (gap -0.0)
  663 hp 18524/18524 gap   1.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: apply stone
  664 hp 18524/18524 gap   1.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: drop target
      664.6 hit   5164 伊米亚猎血者#31 Shoot TARGETED
      664.8 hit   5050 伊米亚猎血者#30 Shoot TARGETED
  665 hp     0/16384 gap   4.6 moved v 5.9 t 0.0 (gap +2.8) | near: 嗜血的苔原狼#35@6->priest_disc:1157, 伊米亚猎血者#31@8->0, 伊米亚野蛮者#27@8->0
      665.1 hit   4084 嗜血的苔原狼#35 melee TARGETED
      665.1 hit   4602 伊米亚野蛮者#27 melee TARGETED
   damage in window: TARGETED 伊米亚猎血者 Shoot 10214 (54%); TARGETED 伊米亚野蛮者 melee 4602 (24%); TARGETED 嗜血的苔原狼 melee 4084 (22%)
   gap 29.1 yd at 651 s -> 4.6 at death; closed by the victim +25.3 yd, by the tank -0.7 yd
```

### 2. p5/realm2 1040 s (17:20) shaman_elemental:1160

```
== shaman_elemental:1160 died at 1040.1 s; tank paladin_prot:1156; window 1025.1-1040.1 s
 1025 hp 17239/17239 gap  18.7 | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ...
 1026 hp 17239/17239 gap  18.7 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ... | tank did: shield of righteousness
 1027 hp 17239/17239 gap  18.7 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ...
 1028 hp 17239/17239 gap  18.7 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ...
 1029 hp 17239/17239 gap  18.7 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ... | tank did: holy shield
 1030 hp 17239/17239 gap  18.7 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ...
 1031 hp 17239/17239 gap  18.7 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ... | tank did: judgement of wisdom
 1032 hp 17239/17239 gap  18.7 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ...
 1033 hp 17239/17239 gap  18.7 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ...
 1034 hp 17239/17239 gap  18.7 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ... | tank did: skadi tank pull next
 1035 hp 17239/17239 gap  18.7 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ... | tank did: drop target
 1036 hp 17239/17239 gap  23.2 moved v 0.0 t 5.3 (gap +4.5) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ... | tank did: skadi breath side
 1037 hp 17239/17239 gap  21.8 moved v 0.0 t 4.6 (gap -1.4) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ... | tank did: skadi tank pull next
 1038 hp  9739/17239 gap  21.0 moved v 0.0 t 0.9 (gap -0.8) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ...
      1038.1 hit   5000 Flame Breath Trigger (Skadi)#155 Freezing Cloud DOT
      1038.1 hit   2500 Flame Breath Trigger (Skadi)#155 Freezing Cloud DOT
 1039 hp  2239/17239 gap  21.0 moved v 0.0 t 0.0 (gap -0.0) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ...
      1039.1 hit   5000 Flame Breath Trigger (Skadi)#155 Freezing Cloud DOT
      1039.1 hit   2500 Flame Breath Trigger (Skadi)#155 Freezing Cloud DOT
 1040 hp     0/14149 gap  21.4 moved v 0.0 t 0.5 (gap +0.4) | near: Flame Breath Trigger (Skadi)#155@2->0, Flame Breath Trigger (Skadi)#154@3->0, Flame Breath Trigger (Skadi)#182@6->0, World Trigger (Large AOI, Not Immune PC/NPC)#89@7->0, Flame Breath Trigger (Skadi)#181@7->0, Flame Breath Trigger (Skadi)#156@7->0 ...
      1040.1 hit   2500 Flame Breath Trigger (Skadi)#155 Freezing Cloud DOT
   damage in window: DOT Flame Breath Trigger (Skadi) Freezing Cloud 17500 (100%)
   gap 23.2 yd at 1036 s -> 21.4 at death; closed by the victim +0.0 yd, by the tank +1.8 yd
```

### 3. p5/realm7 1567 s (26:07) priest_disc:1157

```
== priest_disc:1157 died at 1567.6 s; tank paladin_prot:1156; window 1552.6-1567.6 s
 1552 hp 16000/17050 gap  33.1 | near: World Trigger#120@7->0
 1553 hp 16000/17050 gap  33.1 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0
 1554 hp 16000/17050 gap  33.1 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0
 1555 hp 16000/17050 gap  33.1 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0 | tank did: holy shield
 1556 hp 16000/17050 gap  27.8 moved v 0.0 t 6.1 (gap -5.3) | near: World Trigger#120@7->0
 1557 hp 16000/17050 gap  22.1 moved v 0.0 t 7.4 (gap -5.7) | near: World Trigger#120@7->0 | tank did: judgement of wisdom
 1558 hp 16000/17050 gap  20.0 moved v 0.0 t 3.0 (gap -2.0) | near: World Trigger#120@7->0
 1559 hp 16000/17050 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0
 1560 hp 16000/17050 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0
 1561 hp 16000/17050 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0
 1562 hp 16000/17050 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0
 1563 hp 16000/17050 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0
 1564 hp 16000/17050 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0
 1565 hp 16000/17050 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0
 1566 hp 16000/17050 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: World Trigger#120@7->0
 1567 hp 16000/17050 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米隆国王#119@6->paladin_prot:1156, World Trigger#120@7->0
      1567.3 hit   5503 伊米隆国王#119 Bane SPLASH(on paladin_prot:1156)
      1567.3 hit   5720 伊米隆国王#119 Bane SPLASH(on paladin_prot:1156)
      1567.6 hit   5461 伊米隆国王#119 Bane SPLASH(on paladin_prot:1156)
   damage in window: SPLASH 伊米隆国王 Bane 16684 (100%)
   gap 33.1 yd at 1552 s -> 20.0 at death; closed by the victim +0.0 yd, by the tank +13.0 yd
```

