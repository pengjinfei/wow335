# 死亡表：docs/investigations/hos-run-2026-12-14/h33

8 场，5 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h33/realm5 | 1747 s (29:07) | priest_disc:1142 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (29 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 15579 (58%); CAST 黑暗符文唤雷者 Lightning Bolt 7855 (29%); TARGETED 黑暗符文保卫者 Charge 2992 (11%); SPLASH 卡德拉克 Glare of the Tribunal 575 (2%); CAST 黑暗符文保卫者 Charge 0 (0%)<br>gap 27.0 yd at 1739 s -> 15.5 at death; closed by the victim +2.1 yd, by the tank +9.5 yd | replay/h33-realm5.html#t=1744 ([截图](replay/h33-realm5-1744.png)) | 两只唤雷者 SC307/SC308 从 1727 到 1747 s 连续对牧师读闪电箭约 10 发（3 s 读条，目标=当前 victim＝牧师，治疗仇恨），整段 0 次脚踢/风剪/法术反制（打断动作只针对各自当前目标），牧师 23k 闪电箭后被冲锋补刀 | 第 35 项：Tribunal 中萨满/法师/盗贼对正在给非坦克读闪电箭的唤雷者用打断（风剪 25 码、法术反制 30 码、脚踢近战），不要求它是当前目标；不带第 33 项的 h33 也团灭 → 团灭根因是唤雷者闪电箭无人打断，不是第 33 项 |
| 2 | h33/realm5 | 1774 s (29:34) | paladin_prot:1141 | gossip 1660 Brann: start the Tribunal of Ages (21 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 8777 (44%); TARGETED 黑暗符文保卫者 melee 2912 (15%); DOT 黑暗符文唤雷者 Shadow Word: Pain 2264 (11%); TARGETED 铁魔像看守者 melee 1969 (10%); TARGETED 黑暗符文保卫者 Charge 1560 (8%); TARGETED 黑暗符文保卫者 Cleave 1356 (7%); TARGETED 铁魔像看守者 Ground Smash 929 (5%); SPLASH 卡德拉克 Glare of the Tribunal 203 (1%)<br>gap 0.0 yd at 1759 s -> 0.0 at death; closed by the victim -2.8 yd, by the tank -2.8 yd | replay/h33-realm5.html#t=1771 ([截图](replay/h33-realm5-1771.png)) | 团灭连锁：首死见第 1 行 | 随第 1 行处理 |
| 3 | h33/realm5 | 1776 s (29:36) | mage_fire:1144 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (23 yd) | damage in window: TARGETED 黑暗符文保卫者 Charge 6397 (100%); SPLASH 卡德拉克 Glare of the Tribunal 8 (0%)<br>gap 24.6 yd at 1775 s -> 23.9 at death; closed by the victim +0.7 yd, by the tank +0.0 yd | replay/h33-realm5.html#t=1773 ([截图](replay/h33-realm5-1773.png)) | 团灭连锁：首死见第 1 行 | 随第 1 行处理 |
| 4 | h33/realm5 | 1784 s (29:44) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (27 yd) | damage in window: SPLASH 灼热凝视 Searing Gaze 4365 (41%); TARGETED 黑暗符文唤雷者 Lightning Bolt 3930 (37%); SPLASH 卡德拉克 Glare of the Tribunal 2327 (22%)<br>gap 16.6 yd at 1769 s -> 13.2 at death; closed by the victim +4.3 yd, by the tank -0.8 yd | replay/h33-realm5.html#t=1781 ([截图](replay/h33-realm5-1781.png)) | 团灭连锁：首死见第 1 行 | 随第 1 行处理 |
| 5 | h33/realm5 | 1785 s (29:45) | rogue_assassination:1143 | gossip 1660 Brann: start the Tribunal of Ages (17 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 3967 (73%); SPLASH 卡德拉克 Glare of the Tribunal 1181 (22%); TARGETED 黑暗符文唤雷者 melee 271 (5%)<br>gap 14.8 yd at 1777 s -> 2.8 at death; closed by the victim +12.0 yd, by the tank +0.0 yd | replay/h33-realm5.html#t=1782 ([截图](replay/h33-realm5-1782.png)) | 团灭连锁：首死见第 1 行 | 随第 1 行处理 |

## 逐次倒推

### 1. h33/realm5 1747 s (29:07) priest_disc:1142

```
== priest_disc:1142 died at 1747.2 s; tank paladin_prot:1141; window 1732.2-1747.2 s
 1732 hp 10200/17050 gap  20.6 | near: Dark Matter Target#319@5->0, Dark Matter#11@8->0, 灼热凝视#316@9->0 | tank did: reach melee
 1733 hp 10200/17050 gap  20.2 moved v 3.5 t 0.3 (gap -0.4) | near: Dark Matter#11@5->0 | tank did: reach melee
 1734 hp  7903/17050 gap  20.1 moved v 0.0 t 0.1 (gap -0.0) | near: Dark Matter#11@5->0
      1734.1 hit      0 黑暗符文唤雷者#308 Lightning Bolt TARGETED
      1734.6 hit   3538 黑暗符文唤雷者#307 Lightning Bolt TARGETED
 1735 hp 13525/17050 gap  17.0 moved v 0.0 t 5.4 (gap -3.1) | near: Dark Matter#11@5->0
 1736 hp 17050/17050 gap  15.2 moved v 0.0 t 5.9 (gap -1.8) | near: Dark Matter#11@5->0
 1737 hp 17050/17050 gap  17.8 moved v 0.0 t 5.1 (gap +2.6) | near: Dark Matter#11@5->0 | tank did: reach melee
 1738 hp 17050/17050 gap  20.9 moved v 0.0 t 3.9 (gap +3.1) | near: Dark Matter#11@5->0, 黑暗符文保卫者#323@8->paladin_prot:1141 | tank did: consecration
 1739 hp 14058/17050 gap  27.0 moved v 0.0 t 8.0 (gap +6.2) | near: 黑暗符文保卫者#324@2->priest_disc:1142, Dark Matter#11@5->0, 黑暗符文保卫者#323@7->paladin_prot:1141 | tank did: use trinket
      1739.0 hit      0 黑暗符文保卫者#323 Charge CAST(on him; meleeing paladin_prot:1141)
      1739.6 hit   2992 黑暗符文保卫者#324 Charge TARGETED
 1740 hp  9866/17050 gap  26.4 moved v 0.8 t 1.7 (gap -0.7) | near: 黑暗符文保卫者#324@2->shaman_elemental:1145, Dark Matter#11@5->0, 黑暗符文保卫者#322@7->shaman_elemental:1145 | tank did: reach melee
      1740.1 hit   4192 黑暗符文唤雷者#308 Lightning Bolt TARGETED
 1741 hp 12438/17050 gap  16.7 moved v 4.2 t 8.1 (gap -9.8) | near: Dark Matter#11@7->0, 黑暗符文保卫者#322@10->shaman_elemental:1145
      1741.3 hit    575 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1742 hp 12438/17050 gap  16.1 moved v 0.0 t 6.3 (gap -0.6) | near: Dark Matter#11@7->0 | tank did: tank assist
 1743 hp  8452/17050 gap  16.9 moved v 0.0 t 1.5 (gap +0.8) | near: Dark Matter#11@7->0 | tank did: tank assist
      1743.5 hit   3986 黑暗符文唤雷者#308 Lightning Bolt TARGETED
      1743.9 hit   3863 黑暗符文唤雷者#307 Lightning Bolt TARGETED
 1744 hp  5941/17050 gap  16.9 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@7->0 | tank did: hand of protection on party
 1745 hp  5941/17050 gap  16.9 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@7->0
 1746 hp  5941/17050 gap  16.9 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@7->0 | tank did: hand of reckoning
 1747 hp     0/13890 gap  15.5 moved v 0.0 t 1.8 (gap -1.4) | near: Dark Matter#11@7->0
      1747.2 hit   4244 黑暗符文唤雷者#308 Lightning Bolt CAST(on him; meleeing paladin_prot:1141)
      1747.2 hit   3611 黑暗符文唤雷者#307 Lightning Bolt CAST(on him; meleeing mage_fire:1144)
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 15579 (58%); CAST 黑暗符文唤雷者 Lightning Bolt 7855 (29%); TARGETED 黑暗符文保卫者 Charge 2992 (11%); SPLASH 卡德拉克 Glare of the Tribunal 575 (2%); CAST 黑暗符文保卫者 Charge 0 (0%)
   gap 27.0 yd at 1739 s -> 15.5 at death; closed by the victim +2.1 yd, by the tank +9.5 yd
```

### 2. h33/realm5 1774 s (29:34) paladin_prot:1141

```
== paladin_prot:1141 died at 1774.3 s; tank paladin_prot:1141; window 1759.3-1774.3 s
 1759 hp  8577/26874 gap   0.0 | near: 铁魔像看守者#330@1->paladin_prot:1141
 1760 hp  6185/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#338@2->rogue_assassination:1143, 铁魔像看守者#330@3->paladin_prot:1141
      1760.1 hit    832 铁魔像看守者#330 melee TARGETED
      1760.2 hit   1560 黑暗符文保卫者#338 Charge TARGETED
 1761 hp  3288/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#338@2->rogue_assassination:1143, 铁魔像看守者#330@6->shaman_elemental:1145, 黑暗符文保卫者#337@9->paladin_prot:1141, 黑暗符文保卫者#339@9->paladin_prot:1141 | tank did: judgement of wisdom
      1761.4 hit   2897 黑暗符文唤雷者#308 Lightning Bolt TARGETED
 1762 hp  3085/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#338@2->rogue_assassination:1143, 黑暗符文保卫者#337@3->paladin_prot:1141, 黑暗符文保卫者#339@3->paladin_prot:1141
      1762.1 hit    203 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1763 hp  3085/26874 gap   0.0 moved v 1.6 t 1.6 (gap +3.3) | near: 黑暗符文保卫者#338@2->paladin_prot:1141, 黑暗符文保卫者#339@2->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@6->paladin_prot:1141 | tank did: tank assist
 1764 hp  9137/26874 gap   0.0 moved v 0.3 t 0.3 (gap +0.7) | near: 黑暗符文保卫者#339@1->rogue_assassination:1143, 黑暗符文保卫者#338@2->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141
      1764.4 hit   1356 黑暗符文保卫者#337 Cleave TARGETED
      1764.4 hit   1137 铁魔像看守者#330 melee TARGETED
      1764.6 hit      0 黑暗符文保卫者#338 melee TARGETED
 1765 hp  9137/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#339@1->paladin_prot:1141, 黑暗符文保卫者#338@2->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141
 1766 hp  6877/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#339@1->paladin_prot:1141, 黑暗符文保卫者#338@2->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141
      1766.4 hit   1254 黑暗符文唤雷者#308 Lightning Bolt TARGETED
      1766.4 hit   1006 黑暗符文保卫者#337 melee TARGETED
 1767 hp  6877/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#339@1->paladin_prot:1141, 黑暗符文保卫者#338@2->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141
 1768 hp  5484/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#339@1->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141
      1768.0 hit    464 黑暗符文唤雷者#308 Shadow Word: Pain DOT
      1768.4 hit    929 铁魔像看守者#330 Ground Smash TARGETED
 1769 hp  5484/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#339@1->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141
 1770 hp  3171/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#339@1->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141 | tank did: holy shield
      1770.0 hit    407 黑暗符文唤雷者#308 Shadow Word: Pain DOT
      1770.4 hit   1026 黑暗符文保卫者#337 melee TARGETED
      1770.4 hit    880 黑暗符文保卫者#339 melee TARGETED
      1771.0 hit   1663 黑暗符文唤雷者#308 Lightning Bolt TARGETED
 1771 hp  1508/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#339@1->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141
 1772 hp  1044/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#339@1->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141
      1772.0 hit    464 黑暗符文唤雷者#308 Shadow Word: Pain DOT
 1773 hp  1044/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#339@1->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141
 1774 hp     0/24524 gap   0.0 moved v 0.8 t 0.8 (gap +1.7) | near: 黑暗符文保卫者#339@3->mage_fire:1144
      1774.0 hit    929 黑暗符文唤雷者#308 Shadow Word: Pain DOT
      1774.3 hit   2963 黑暗符文唤雷者#308 Lightning Bolt TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 8777 (44%); TARGETED 黑暗符文保卫者 melee 2912 (15%); DOT 黑暗符文唤雷者 Shadow Word: Pain 2264 (11%); TARGETED 铁魔像看守者 melee 1969 (10%); TARGETED 黑暗符文保卫者 Charge 1560 (8%); TARGETED 黑暗符文保卫者 Cleave 1356 (7%); TARGETED 铁魔像看守者 Ground Smash 929 (5%); SPLASH 卡德拉克 Glare of the Tribunal 203 (1%)
   gap 0.0 yd at 1759 s -> 0.0 at death; closed by the victim -2.8 yd, by the tank -2.8 yd
```

### 3. h33/realm5 1776 s (29:36) mage_fire:1144

```
== mage_fire:1144 died at 1776.1 s; tank paladin_prot:1141; window 1761.1-1776.1 s
 1761 hp  5057/16473 gap  19.1 | near: Dark Matter Target#334@8->0 | tank did: judgement of wisdom
 1762 hp  5057/16473 gap  17.8 moved v 6.1 t 0.0 (gap -1.3) | near: 铁魔像看守者#330@10->paladin_prot:1141
 1763 hp  5057/16473 gap  18.7 moved v 0.0 t 1.6 (gap +0.9) | tank did: tank assist
 1764 hp  5057/16473 gap  18.9 moved v 0.0 t 0.3 (gap +0.2)
 1765 hp  5049/16473 gap  18.9 moved v 0.0 t 0.0 (gap -0.0)
      1765.3 hit      8 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1766 hp  5049/16473 gap  18.9 moved v 0.0 t 0.0 (gap -0.0)
 1767 hp  5049/16473 gap  18.9 moved v 0.0 t 0.0 (gap -0.0)
 1768 hp  5049/16473 gap  18.9 moved v 0.0 t 0.0 (gap -0.0)
 1769 hp  5049/16473 gap  18.9 moved v 0.0 t 0.0 (gap -0.0)
 1770 hp  5049/16473 gap  18.9 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
 1771 hp  5049/16473 gap  19.6 moved v 3.6 t 0.0 (gap +0.7) | near: 灼热凝视#340@9->0
      1771.3 hit      0 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1772 hp  5049/16473 gap  20.5 moved v 1.0 t 0.0 (gap +0.9) | near: 灼热凝视#340@9->0, Dark Matter#11@10->0
 1773 hp  5049/16473 gap  23.4 moved v 3.5 t 0.0 (gap +2.9) | near: Dark Matter#11@7->0
 1774 hp  5049/16473 gap  23.4 moved v 4.2 t 0.8 (gap -0.0) | near: Dark Matter#11@8->0, 灼热凝视#340@9->0, 黑暗符文保卫者#337@9->mage_fire:1144
 1775 hp   876/16473 gap  24.6 moved v 1.2 t 0.0 (gap +1.2) | near: 黑暗符文保卫者#337@2->mage_fire:1144, Dark Matter#11@8->0, 灼热凝视#340@9->0, 黑暗符文保卫者#339@10->mage_fire:1144
      1775.1 hit   4173 黑暗符文保卫者#337 Charge TARGETED
      1775.8 hit      0 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1776 hp     0/13453 gap  23.9 moved v 2.4 t 0.0 (gap -0.7) | near: 黑暗符文保卫者#339@5->rogue_assassination:1143, 灼热凝视#340@7->0, Dark Matter#11@10->0
      1776.1 hit   2224 黑暗符文保卫者#339 Charge TARGETED
   damage in window: TARGETED 黑暗符文保卫者 Charge 6397 (100%); SPLASH 卡德拉克 Glare of the Tribunal 8 (0%)
   gap 24.6 yd at 1775 s -> 23.9 at death; closed by the victim +0.7 yd, by the tank +0.0 yd
```

### 4. h33/realm5 1784 s (29:44) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1784.4 s; tank paladin_prot:1141; window 1769.4-1784.4 s
 1769 hp  9152/16289 gap  16.6 | near: 灼热凝视#340@1->0
      1769.7 hit   1455 灼热凝视#340 Searing Gaze SPLASH(on 0)
 1770 hp  7697/16289 gap  11.0 moved v 7.6 t 0.0 (gap -5.6) | near: 铁魔像看守者#330@9->paladin_prot:1141, 灼热凝视#340@9->0 | tank did: holy shield
      1770.2 hit   1455 灼热凝视#340 Searing Gaze SPLASH(on 0)
 1771 hp  7697/16289 gap  12.6 moved v 1.9 t 0.0 (gap +1.6) | near: 灼热凝视#340@9->0
 1772 hp  7697/16289 gap  14.4 moved v 3.2 t 0.0 (gap +1.8)
 1773 hp  7697/16289 gap  14.7 moved v 4.0 t 0.0 (gap +0.3) | near: 灼热凝视#340@7->0
 1774 hp  7697/16289 gap  15.3 moved v 4.6 t 0.8 (gap +0.6)
 1775 hp  7697/16289 gap  15.4 moved v 3.9 t 0.0 (gap +0.1) | near: 灼热凝视#340@8->0
 1776 hp  7697/16289 gap  15.2 moved v 2.8 t 0.0 (gap -0.2)
 1777 hp  7124/16289 gap  15.2 moved v 1.2 t 0.0 (gap +0.0) | near: 灼热凝视#340@10->0
      1777.0 hit    573 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1778 hp  6533/16289 gap  15.5 moved v 2.3 t 0.0 (gap +0.3) | near: 灼热凝视#340@7->0
      1778.5 hit    591 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1779 hp  6533/16289 gap  16.2 moved v 2.7 t 0.0 (gap +0.7) | near: 灼热凝视#340@5->0
 1780 hp  5930/16289 gap  16.2 moved v 0.0 t 0.0 (gap -0.0)
      1780.1 hit    603 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1781 hp  5930/16289 gap  16.2 moved v 0.0 t 0.0 (gap -0.0)
 1782 hp  5930/16289 gap  16.2 moved v 0.0 t 0.0 (gap -0.0)
 1783 hp  5370/16289 gap  15.8 moved v 0.6 t 0.0 (gap -0.4) | near: 灼热凝视#349@1->0
      1783.1 hit    560 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1784 hp     0/14149 gap  13.2 moved v 4.4 t 0.0 (gap -2.6) | near: 黑暗符文保卫者#345@5->rogue_assassination:1143, 灼热凝视#349@5->0
      1784.2 hit   1455 灼热凝视#349 Searing Gaze SPLASH(on 0)
      1784.4 hit   3930 黑暗符文唤雷者#343 Lightning Bolt TARGETED
   damage in window: SPLASH 灼热凝视 Searing Gaze 4365 (41%); TARGETED 黑暗符文唤雷者 Lightning Bolt 3930 (37%); SPLASH 卡德拉克 Glare of the Tribunal 2327 (22%)
   gap 16.6 yd at 1769 s -> 13.2 at death; closed by the victim +4.3 yd, by the tank -0.8 yd
```

### 5. h33/realm5 1785 s (29:45) rogue_assassination:1143

```
== rogue_assassination:1143 died at 1785.2 s; tank paladin_prot:1141; window 1770.2-1785.2 s
 1770 hp  5172/18524 gap   3.4 | near: 黑暗符文保卫者#337@2->paladin_prot:1141, 黑暗符文保卫者#339@2->paladin_prot:1141, 铁魔像看守者#330@4->paladin_prot:1141 | tank did: holy shield
 1771 hp  5172/18524 gap   3.4 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#337@2->paladin_prot:1141, 黑暗符文保卫者#339@2->paladin_prot:1141, 铁魔像看守者#330@4->paladin_prot:1141
 1772 hp  5172/18524 gap   3.4 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#337@2->paladin_prot:1141, 黑暗符文保卫者#339@2->paladin_prot:1141, 铁魔像看守者#330@4->paladin_prot:1141
 1773 hp  5172/18524 gap   3.4 moved v 1.4 t 0.0 (gap +0.1) | near: 黑暗符文保卫者#337@1->paladin_prot:1141, 黑暗符文保卫者#339@2->paladin_prot:1141, 铁魔像看守者#330@3->paladin_prot:1141
 1774 hp  5172/18524 gap   4.7 moved v 2.0 t 0.8 (gap +0.9) | near: 黑暗符文保卫者#339@2->mage_fire:1144, 黑暗符文保卫者#337@10->mage_fire:1144
 1775 hp  5172/18524 gap   5.5 moved v 2.2 t 0.0 (gap +0.8)
 1776 hp  5172/18524 gap   9.6 moved v 4.8 t 0.0 (gap +4.1)
 1777 hp  5172/18524 gap  14.8 moved v 5.4 t 0.0 (gap +5.2) | near: 黑暗符文保卫者#339@2->rogue_assassination:1143, 灼热凝视#340@9->0
 1778 hp  5172/18524 gap  14.8 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#339@2->rogue_assassination:1143, 灼热凝视#340@9->0
 1779 hp  5172/18524 gap  14.7 moved v 0.1 t 0.0 (gap -0.1) | near: 灼热凝视#340@9->0
 1780 hp  5172/18524 gap   7.0 moved v 7.9 t 0.0 (gap -7.7) | near: 黑暗符文唤雷者#344@8->shaman_elemental:1145
 1781 hp  4605/18524 gap   2.9 moved v 4.2 t 0.0 (gap -4.1) | near: 黑暗符文唤雷者#344@4->rogue_assassination:1143
      1781.8 hit    567 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1782 hp  4605/18524 gap   2.7 moved v 3.2 t 0.0 (gap -0.2) | near: 黑暗符文唤雷者#344@2->shaman_elemental:1145
 1783 hp  4605/18524 gap   2.8 moved v 0.2 t 0.0 (gap +0.1) | near: 黑暗符文唤雷者#344@2->rogue_assassination:1143
 1784 hp  3991/18524 gap   2.8 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#344@2->rogue_assassination:1143, 黑暗符文保卫者#347@8->rogue_assassination:1143, 黑暗符文保卫者#346@8->rogue_assassination:1143
      1784.8 hit    614 卡德拉克#256 Glare of the Tribunal SPLASH(on 0)
 1785 hp  3991/18524 gap   2.8 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#344@2->rogue_assassination:1143, 黑暗符文保卫者#347@8->rogue_assassination:1143, 黑暗符文保卫者#346@8->rogue_assassination:1143
      1785.2 hit    271 黑暗符文唤雷者#344 melee TARGETED
      1785.2 hit   3967 黑暗符文保卫者#346 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 melee 3967 (73%); SPLASH 卡德拉克 Glare of the Tribunal 1181 (22%); TARGETED 黑暗符文唤雷者 melee 271 (5%)
   gap 14.8 yd at 1777 s -> 2.8 at death; closed by the victim +12.0 yd, by the tank +0.0 yd
```

