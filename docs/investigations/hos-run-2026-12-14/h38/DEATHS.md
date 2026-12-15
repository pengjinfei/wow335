# 死亡表：docs/investigations/hos-run-2026-12-14/h38

8 场，5 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h38/realm6 | 1890 s (31:30) | paladin_prot:1141 | gossip 1660 Brann: start the Tribunal of Ages (14 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 22702 (50%); TARGETED 黑暗符文唤雷者 Lightning Bolt 8170 (18%); CAST 黑暗符文唤雷者 Lightning Bolt 5439 (12%); TARGETED 铁魔像看守者 melee 3766 (8%); TARGETED 黑暗符文保卫者 Cleave 2792 (6%); TARGETED 铁魔像看守者 Ground Smash 1738 (4%); SPLASH 卡德拉克 Glare of the Tribunal 373 (1%); TARGETED 黑暗符文唤雷者 melee 112 (0%)<br>gap 0.0 yd at 1875 s -> 0.0 at death; closed by the victim -58.9 yd, by the tank -58.9 yd | replay/h38-realm6.html#t=1887 ([截图](replay/h38-realm6-1887.png)) | 坦克 1854–1872 s 从 28k 掉到 7.8k，牧师站在 6–14 码内，读条治疗（强效/治疗/次级）全部 IMPOSSIBLE，GCD 花在给 DPS 上盾（1869–1871 三个盾）；随后第 37 项让 27% 血的坦克去楼梯脚打唤雷者（离牧师 33 码），护卫跟上，1891 坦克死 | 第 37 项加血量门：坦克 >50% 血才去楼梯脚唤雷者（h39）；牧师读条治疗 IMPOSSIBLE 原因跑批期间查 |
| 2 | h38/realm6 | 1894 s (31:34) | mage_fire:1144 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (18 yd) | damage in window: TARGETED 黑暗符文保卫者 Charge 9592 (45%); TARGETED 黑暗符文保卫者 Cleave 8504 (40%); TARGETED 黑暗符文保卫者 melee 2840 (13%); SPLASH 卡德拉克 Glare of the Tribunal 572 (3%)<br>gap 44.5 yd at 1880 s -> 26.7 at death; closed by the victim +8.4 yd, by the tank +9.5 yd | replay/h38-realm6.html#t=1891 ([截图](replay/h38-realm6-1891.png)) | 坦克死后（1891）新一波护卫与魔像无人接，依次打死法师、萨满、牧师、盗贼 | 连带死亡：根因同第 1 行 |
| 3 | h38/realm6 | 1897 s (31:37) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (24 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 9407 (40%); TARGETED 铁魔像看守者 melee 7202 (31%); SPLASH 黑暗符文保卫者 Cleave 5157 (22%); SPLASH 卡德拉克 Glare of the Tribunal 1729 (7%)<br>gap 34.8 yd at 1885 s -> 23.2 at death; closed by the victim +0.0 yd, by the tank +11.6 yd | replay/h38-realm6.html#t=1894 ([截图](replay/h38-realm6-1894.png)) | 坦克死后（1891）新一波护卫与魔像无人接，依次打死法师、萨满、牧师、盗贼 | 连带死亡：根因同第 1 行 |
| 4 | h38/realm6 | 1900 s (31:40) | priest_disc:1142 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (19 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 16528 (80%); TARGETED 铁魔像看守者 melee 4165 (20%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%)<br>gap 35.2 yd at 1897 s -> 35.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/h38-realm6.html#t=1897 ([截图](replay/h38-realm6-1897.png)) | 坦克死后（1891）新一波护卫与魔像无人接，依次打死法师、萨满、牧师、盗贼 | 连带死亡：根因同第 1 行 |
| 5 | h38/realm6 | 1902 s (31:42) | rogue_assassination:1143 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (25 yd) | damage in window: TARGETED 铁魔像看守者 melee 9108 (36%); TARGETED 黑暗符文保卫者 melee 8747 (35%); TARGETED 黑暗符文保卫者 Cleave 3060 (12%); DOT 黑暗符文唤雷者 Shadow Word: Pain 2969 (12%); SPLASH 灼热凝视 Searing Gaze 1455 (6%)<br>gap 23.3 yd at 1901 s -> 23.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/h38-realm6.html#t=1899 ([截图](replay/h38-realm6-1899.png)) | 坦克死后（1891）新一波护卫与魔像无人接，依次打死法师、萨满、牧师、盗贼 | 连带死亡：根因同第 1 行 |

## 逐次倒推

### 1. h38/realm6 1890 s (31:30) paladin_prot:1141

```
== paladin_prot:1141 died at 1891.0 s; tank paladin_prot:1141; window 1876.0-1891.0 s
 1875 hp  9638/28894 gap   0.0 | near: 黑暗符文保卫者#363@2->paladin_prot:1141, 黑暗符文保卫者#362@3->paladin_prot:1141, 灼热凝视#364@7->0
 1876 hp 10916/28894 gap   0.0 moved v 5.1 t 5.1 (gap +10.1) | near: 黑暗符文保卫者#362@2->paladin_prot:1141, 黑暗符文保卫者#363@3->paladin_prot:1141 | tank did: hand of reckoning
      1876.9 hit   1753 黑暗符文保卫者#363 melee TARGETED
 1877 hp  9988/28894 gap   0.0 moved v 7.7 t 7.7 (gap +15.4) | near: 黑暗符文保卫者#362@4->paladin_prot:1141, 黑暗符文保卫者#363@4->paladin_prot:1141, 铁魔像看守者#354@8->paladin_prot:1141
      1877.2 hit   2149 黑暗符文保卫者#362 melee TARGETED
      1877.8 hit   1894 铁魔像看守者#354 melee TARGETED
      1877.8 hit   1830 黑暗符文唤雷者#332 Lightning Bolt TARGETED
 1878 hp  7779/28894 gap   0.0 moved v 7.7 t 7.7 (gap +15.4) | near: 黑暗符文保卫者#362@5->paladin_prot:1141, 黑暗符文保卫者#363@5->paladin_prot:1141, 铁魔像看守者#354@7->paladin_prot:1141, 黑暗符文唤雷者#332@9->paladin_prot:1141
      1878.2 hit   2946 黑暗符文唤雷者#352 Lightning Bolt CAST(on him; meleeing priest_disc:1142)
      1878.9 hit   1771 黑暗符文保卫者#363 melee TARGETED
 1879 hp  4494/28894 gap   0.0 moved v 7.2 t 7.2 (gap +14.4) | near: 黑暗符文唤雷者#332@2->paladin_prot:1141, 黑暗符文唤雷者#367@2->mage_fire:1144, 黑暗符文唤雷者#368@2->mage_fire:1144, 黑暗符文唤雷者#352@4->priest_disc:1142, 黑暗符文保卫者#362@5->paladin_prot:1141, 黑暗符文保卫者#363@5->paladin_prot:1141 ... | tank did: reach melee
      1879.6 hit   2792 黑暗符文保卫者#362 Cleave TARGETED
 1880 hp  2249/28894 gap   0.0 moved v 0.1 t 0.1 (gap +0.3) | near: 黑暗符文保卫者#362@2->paladin_prot:1141, 黑暗符文唤雷者#332@2->paladin_prot:1141, 铁魔像看守者#354@3->paladin_prot:1141, 黑暗符文保卫者#363@3->paladin_prot:1141, 黑暗符文唤雷者#352@4->priest_disc:1142, 黑暗符文唤雷者#367@7->mage_fire:1144 ...
      1880.2 hit    373 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
      1880.2 hit   1872 铁魔像看守者#354 melee TARGETED
      1880.9 hit   1591 黑暗符文保卫者#363 melee TARGETED
 1881 hp   658/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#362@2->paladin_prot:1141, 黑暗符文唤雷者#332@2->paladin_prot:1141, 铁魔像看守者#354@3->paladin_prot:1141, 黑暗符文保卫者#363@3->paladin_prot:1141, 黑暗符文唤雷者#352@4->priest_disc:1142, 黑暗符文唤雷者#367@7->paladin_prot:1141
 1882 hp 11610/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#332@2->paladin_prot:1141, 黑暗符文保卫者#362@3->paladin_prot:1141, 铁魔像看守者#354@3->paladin_prot:1141, 黑暗符文保卫者#363@3->paladin_prot:1141, 黑暗符文唤雷者#352@4->paladin_prot:1141, 黑暗符文唤雷者#367@7->paladin_prot:1141 | tank did: tank assist
      1882.0 hit      0 黑暗符文保卫者#362 melee TARGETED
      1882.2 hit   1738 铁魔像看守者#354 Ground Smash TARGETED
      1882.9 hit   1804 黑暗符文保卫者#363 melee TARGETED
 1883 hp  9694/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#332@2->paladin_prot:1141, 黑暗符文保卫者#362@3->paladin_prot:1141, 铁魔像看守者#354@3->paladin_prot:1141, 黑暗符文保卫者#363@3->paladin_prot:1141, 黑暗符文唤雷者#352@4->paladin_prot:1141, 黑暗符文唤雷者#367@7->paladin_prot:1141
      1883.3 hit    112 黑暗符文唤雷者#332 melee TARGETED
 1884 hp 10890/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#354@3->paladin_prot:1141, 黑暗符文保卫者#363@3->paladin_prot:1141, 黑暗符文唤雷者#352@4->paladin_prot:1141, 黑暗符文唤雷者#367@7->paladin_prot:1141 | tank did: hand of reckoning
      1884.2 hit      0 铁魔像看守者#354 melee TARGETED
      1885.0 hit      0 黑暗符文保卫者#363 Cleave TARGETED
 1885 hp  6281/28894 gap   0.0 moved v 5.8 t 5.8 (gap +11.7) | near: 黑暗符文保卫者#363@4->paladin_prot:1141, 黑暗符文保卫者#370@6->paladin_prot:1141, 黑暗符文唤雷者#352@6->paladin_prot:1141, 黑暗符文保卫者#371@8->369, 黑暗符文保卫者#372@8->369
      1885.6 hit   1334 黑暗符文保卫者#370 melee TARGETED
      1885.7 hit   3275 黑暗符文唤雷者#352 Lightning Bolt TARGETED
      1885.8 hit   3065 黑暗符文唤雷者#368 Lightning Bolt TARGETED
 1886 hp  3216/28894 gap   0.0 moved v 3.7 t 3.7 (gap +7.4) | near: 黑暗符文保卫者#371@1->369, 黑暗符文保卫者#372@3->paladin_prot:1141, 黑暗符文保卫者#370@3->paladin_prot:1141, 黑暗符文保卫者#363@3->paladin_prot:1141, 灼热凝视#374@6->0, 黑暗符文唤雷者#352@9->paladin_prot:1141
      1887.0 hit   1545 黑暗符文保卫者#363 melee TARGETED
 1887 hp  6175/28894 gap   0.0 moved v 5.9 t 5.9 (gap +11.8) | near: 黑暗符文保卫者#372@2->paladin_prot:1141, 黑暗符文保卫者#370@2->paladin_prot:1141, 黑暗符文保卫者#363@3->paladin_prot:1141, 黑暗符文保卫者#371@9->369
      1887.9 hit   1691 黑暗符文保卫者#372 melee TARGETED
 1888 hp 10559/28894 gap   0.0 moved v 7.7 t 7.7 (gap +15.4) | near: 黑暗符文保卫者#363@3->paladin_prot:1141, 黑暗符文保卫者#370@3->paladin_prot:1141, 黑暗符文保卫者#372@3->paladin_prot:1141, 黑暗符文保卫者#371@7->rogue_assassination:1143 | tank did: reach melee
      1889.0 hit   1687 黑暗符文保卫者#363 melee TARGETED
 1889 hp  4491/28894 gap   0.0 moved v 5.0 t 5.0 (gap +10.0) | near: 黑暗符文保卫者#371@1->paladin_prot:1141, 黑暗符文保卫者#363@3->paladin_prot:1141, 黑暗符文保卫者#370@3->paladin_prot:1141, 黑暗符文保卫者#372@3->paladin_prot:1141, 黑暗符文唤雷者#368@7->mage_fire:1144, 黑暗符文唤雷者#367@8->paladin_prot:1141 ... | tank did: reach melee
      1889.6 hit   2493 黑暗符文唤雷者#368 Lightning Bolt CAST(on him; meleeing mage_fire:1144)
      1889.7 hit   1888 黑暗符文保卫者#370 melee TARGETED
      1889.9 hit   1846 黑暗符文保卫者#372 melee TARGETED
 1890 hp   830/28894 gap   0.0 moved v 3.1 t 3.1 (gap +6.1) | near: 黑暗符文保卫者#371@2->paladin_prot:1141, 黑暗符文保卫者#363@2->paladin_prot:1141, 黑暗符文保卫者#370@2->paladin_prot:1141, 黑暗符文保卫者#372@2->paladin_prot:1141, 黑暗符文唤雷者#368@4->mage_fire:1144, 铁魔像看守者#373@8->priest_disc:1142 ... | tank did: hammer of wrath
      1890.3 hit   1815 黑暗符文保卫者#371 melee TARGETED
      1891.0 hit   1828 黑暗符文保卫者#363 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 melee 22702 (50%); TARGETED 黑暗符文唤雷者 Lightning Bolt 8170 (18%); CAST 黑暗符文唤雷者 Lightning Bolt 5439 (12%); TARGETED 铁魔像看守者 melee 3766 (8%); TARGETED 黑暗符文保卫者 Cleave 2792 (6%); TARGETED 铁魔像看守者 Ground Smash 1738 (4%); SPLASH 卡德拉克 Glare of the Tribunal 373 (1%); TARGETED 黑暗符文唤雷者 melee 112 (0%)
   gap 0.0 yd at 1875 s -> 0.0 at death; closed by the victim -58.9 yd, by the tank -58.9 yd
```

### 2. h38/realm6 1894 s (31:34) mage_fire:1144

```
== mage_fire:1144 died at 1894.5 s; tank paladin_prot:1141; window 1879.5-1894.5 s
 1879 hp  9669/16473 gap  44.4 | tank did: reach melee
 1880 hp  9669/16473 gap  44.5 moved v 0.0 t 0.1 (gap +0.1)
 1881 hp 12393/16473 gap  41.8 moved v 2.8 t 0.0 (gap -2.8) | near: 灼热凝视#364@9->0
      1881.4 hit      0 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1882 hp 12393/16473 gap  41.8 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#364@9->0 | tank did: tank assist
      1882.9 hit      0 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1883 hp 12393/16473 gap  41.8 moved v 0.0 t 0.0 (gap -0.0)
 1884 hp 12393/16473 gap  41.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: hand of reckoning
 1885 hp 12393/16473 gap  44.5 moved v 0.0 t 5.8 (gap +2.7)
 1886 hp 12393/16473 gap  42.1 moved v 0.0 t 3.7 (gap -2.4)
 1887 hp 12393/16473 gap  44.5 moved v 0.0 t 5.9 (gap +2.4)
 1888 hp 12393/16473 gap  36.8 moved v 0.0 t 7.7 (gap -7.7) | tank did: reach melee
 1889 hp 13589/16473 gap  33.2 moved v 0.0 t 5.0 (gap -3.6) | tank did: reach melee
 1890 hp 16473/16473 gap  32.3 moved v 0.0 t 3.1 (gap -0.9) | tank did: hammer of wrath
      1890.4 hit      0 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1891 hp 16473/16473 gap  32.3 moved v 0.0 t 0.0 (gap -0.0)
 1892 hp 11458/16473 gap  32.3 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#370@2->mage_fire:1144, 黑暗符文保卫者#372@2->mage_fire:1144
      1892.7 hit    368 黑暗符文保卫者#370 Charge TARGETED
      1892.7 hit   4647 黑暗符文保卫者#372 Charge TARGETED
 1893 hp  6309/16473 gap  31.2 moved v 1.2 t 0.0 (gap -1.0) | near: 黑暗符文保卫者#370@1->mage_fire:1144, 黑暗符文保卫者#372@1->mage_fire:1144, 黑暗符文保卫者#363@1->mage_fire:1144
      1893.1 hit   4577 黑暗符文保卫者#363 Charge TARGETED
      1893.4 hit    572 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1894 hp     0/13453 gap  26.7 moved v 5.7 t 0.0 (gap -4.6) | near: 黑暗符文保卫者#372@2->shaman_elemental:1145, 黑暗符文保卫者#370@2->shaman_elemental:1145, 黑暗符文保卫者#371@3->shaman_elemental:1145, 黑暗符文保卫者#363@3->shaman_elemental:1145, 铁魔像看守者#373@10->shaman_elemental:1145
      1894.1 hit   2840 黑暗符文保卫者#371 melee TARGETED
      1894.5 hit   8504 黑暗符文保卫者#370 Cleave TARGETED
   damage in window: TARGETED 黑暗符文保卫者 Charge 9592 (45%); TARGETED 黑暗符文保卫者 Cleave 8504 (40%); TARGETED 黑暗符文保卫者 melee 2840 (13%); SPLASH 卡德拉克 Glare of the Tribunal 572 (3%)
   gap 44.5 yd at 1880 s -> 26.7 at death; closed by the victim +8.4 yd, by the tank +9.5 yd
```

### 3. h38/realm6 1897 s (31:37) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1897.3 s; tank paladin_prot:1141; window 1882.3-1897.3 s
 1882 hp 11529/17239 gap  33.7 | tank did: tank assist
 1883 hp 11529/17239 gap  33.7 moved v 0.0 t 0.0 (gap -0.0)
 1884 hp 10938/17239 gap  33.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: hand of reckoning
      1884.6 hit    591 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1885 hp 11920/17239 gap  34.8 moved v 0.0 t 5.8 (gap +1.1)
 1886 hp 11920/17239 gap  31.8 moved v 0.0 t 3.7 (gap -3.0)
 1887 hp 11359/17239 gap  32.8 moved v 0.0 t 5.9 (gap +1.0)
      1887.6 hit    561 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1888 hp 12341/17239 gap  25.3 moved v 0.0 t 7.7 (gap -7.5) | tank did: reach melee
 1889 hp 14651/17239 gap  23.0 moved v 0.0 t 5.0 (gap -2.4) | tank did: reach melee
      1889.0 hit    577 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1890 hp 14651/17239 gap  23.2 moved v 0.0 t 3.1 (gap +0.2) | tank did: hammer of wrath
 1891 hp 15633/17239 gap  23.2 moved v 0.0 t 0.0 (gap -0.0)
 1892 hp 15633/17239 gap  23.2 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#363@9->mage_fire:1144
 1893 hp 15633/17239 gap  23.2 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#371@9->mage_fire:1144
 1894 hp 10655/17239 gap  23.2 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@5->shaman_elemental:1145, 黑暗符文保卫者#371@6->shaman_elemental:1145, 黑暗符文保卫者#372@9->shaman_elemental:1145, 黑暗符文保卫者#370@9->shaman_elemental:1145
      1894.5 hit   5157 黑暗符文保卫者#370 Cleave SPLASH(on mage_fire:1144)
      1894.7 hit   3690 铁魔像看守者#373 melee TARGETED
 1895 hp 12449/17239 gap  23.2 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@3->shaman_elemental:1145, 黑暗符文保卫者#370@3->priest_disc:1142, 黑暗符文保卫者#371@3->shaman_elemental:1145, 黑暗符文保卫者#372@3->shaman_elemental:1145, 黑暗符文保卫者#363@6->shaman_elemental:1145, Dark Matter Target#377@7->0
      1895.3 hit      0 黑暗符文保卫者#372 melee TARGETED
 1896 hp  5928/17239 gap  23.2 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@3->shaman_elemental:1145, 黑暗符文保卫者#371@3->shaman_elemental:1145, 黑暗符文保卫者#363@3->shaman_elemental:1145, 黑暗符文保卫者#370@3->shaman_elemental:1145, 黑暗符文保卫者#372@5->priest_disc:1142
      1896.1 hit    282 黑暗符文保卫者#363 melee TARGETED
      1896.5 hit   3181 黑暗符文保卫者#371 melee TARGETED
      1896.5 hit   3058 黑暗符文保卫者#370 melee TARGETED
      1896.9 hit   3512 铁魔像看守者#373 melee TARGETED
 1897 hp     0/14149 gap  23.2 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@1->priest_disc:1142, 黑暗符文保卫者#371@2->priest_disc:1142, 黑暗符文保卫者#363@3->priest_disc:1142, 黑暗符文保卫者#370@6->priest_disc:1142, 黑暗符文保卫者#372@6->priest_disc:1142
      1897.3 hit   2886 黑暗符文保卫者#372 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 melee 9407 (40%); TARGETED 铁魔像看守者 melee 7202 (31%); SPLASH 黑暗符文保卫者 Cleave 5157 (22%); SPLASH 卡德拉克 Glare of the Tribunal 1729 (7%)
   gap 34.8 yd at 1885 s -> 23.2 at death; closed by the victim +0.0 yd, by the tank +11.6 yd
```

### 4. h38/realm6 1900 s (31:40) priest_disc:1142

```
== priest_disc:1142 died at 1900.5 s; tank paladin_prot:1141; window 1885.5-1900.5 s
 1885 hp 17050/17050 gap  33.0
 1886 hp 17050/17050 gap  29.7 moved v 0.0 t 3.7 (gap -3.3)
      1886.1 hit      0 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1887 hp 17050/17050 gap  29.9 moved v 0.0 t 5.9 (gap +0.2)
 1888 hp 17050/17050 gap  24.9 moved v 5.0 t 7.7 (gap -4.7) | tank did: reach melee
 1889 hp 17050/17050 gap  22.5 moved v 0.0 t 5.0 (gap -2.4) | tank did: reach melee
 1890 hp 17050/17050 gap  22.7 moved v 0.0 t 3.1 (gap +0.2) | tank did: hammer of wrath
 1891 hp 17050/17050 gap  22.7 moved v 0.0 t 0.0 (gap -0.0)
 1892 hp 17050/17050 gap  22.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#363@9->mage_fire:1144
 1893 hp 17050/17050 gap  22.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#371@9->mage_fire:1144
 1894 hp 17050/17050 gap  22.7 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@4->shaman_elemental:1145, 黑暗符文保卫者#371@6->shaman_elemental:1145, 黑暗符文保卫者#372@9->shaman_elemental:1145, 黑暗符文保卫者#370@9->shaman_elemental:1145
 1895 hp 17050/17050 gap  28.1 moved v 6.2 t 0.0 (gap +5.4) | near: Dark Matter Target#377@4->0, 黑暗符文保卫者#370@6->priest_disc:1142, 黑暗符文保卫者#372@7->shaman_elemental:1145, 黑暗符文保卫者#371@8->shaman_elemental:1145, Dark Matter#11@8->0, 铁魔像看守者#373@8->shaman_elemental:1145 ...
 1896 hp 17050/17050 gap  35.0 moved v 7.6 t 0.0 (gap +6.9) | near: Dark Matter#11@6->0, 黑暗符文保卫者#372@9->priest_disc:1142
 1897 hp 17050/17050 gap  35.2 moved v 0.2 t 0.0 (gap +0.2) | near: Dark Matter#11@6->0, 黑暗符文保卫者#372@8->priest_disc:1142, 黑暗符文保卫者#370@8->priest_disc:1142
 1898 hp 17050/17050 gap  35.2 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#372@3->priest_disc:1142, 黑暗符文保卫者#370@3->priest_disc:1142, Dark Matter#11@6->0, 黑暗符文保卫者#371@6->priest_disc:1142, 铁魔像看守者#373@6->priest_disc:1142, 黑暗符文保卫者#363@9->priest_disc:1142
      1898.9 hit   3957 黑暗符文保卫者#371 melee TARGETED
 1899 hp  5229/17050 gap  35.2 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@3->priest_disc:1142, 黑暗符文保卫者#370@3->priest_disc:1142, 黑暗符文保卫者#372@3->priest_disc:1142, 黑暗符文保卫者#371@3->priest_disc:1142, 黑暗符文保卫者#363@6->priest_disc:1142, Dark Matter#11@6->0
      1899.1 hit   4165 铁魔像看守者#373 melee TARGETED
      1899.3 hit   3699 黑暗符文保卫者#372 melee TARGETED
      1899.9 hit   3695 黑暗符文保卫者#363 melee TARGETED
 1900 hp     0/13890 gap  35.2 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#363@4->rogue_assassination:1143, 黑暗符文保卫者#370@4->rogue_assassination:1143, 铁魔像看守者#373@4->rogue_assassination:1143, 黑暗符文保卫者#371@4->rogue_assassination:1143, 黑暗符文保卫者#372@4->rogue_assassination:1143, Dark Matter#11@6->0
      1900.5 hit   5177 黑暗符文保卫者#370 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 melee 16528 (80%); TARGETED 铁魔像看守者 melee 4165 (20%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%)
   gap 35.2 yd at 1897 s -> 35.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 5. h38/realm6 1902 s (31:42) rogue_assassination:1143

```
== rogue_assassination:1143 died at 1902.5 s; tank paladin_prot:1141; window 1887.5-1902.5 s
 1887 hp 17069/18524 gap  17.3 | near: 黑暗符文唤雷者#352@4->paladin_prot:1141, 灼热凝视#374@9->0
 1888 hp 15672/18524 gap  19.3 moved v 0.7 t 7.7 (gap +2.3) | near: 黑暗符文唤雷者#352@3->paladin_prot:1141, 铁魔像看守者#373@5->priest_disc:1142, 灼热凝视#374@9->0 | tank did: reach melee
      1888.3 hit   1397 黑暗符文唤雷者#352 Shadow Word: Pain DOT
 1889 hp 15672/18524 gap  20.3 moved v 3.2 t 5.0 (gap +0.3) | near: 铁魔像看守者#373@5->priest_disc:1142, 黑暗符文唤雷者#352@5->paladin_prot:1141 | tank did: reach melee
 1890 hp 14100/18524 gap  15.6 moved v 4.0 t 3.1 (gap -4.6) | near: 黑暗符文唤雷者#352@2->paladin_prot:1141, 灼热凝视#374@7->0, 铁魔像看守者#373@7->priest_disc:1142 | tank did: hammer of wrath
      1890.3 hit   1572 黑暗符文唤雷者#352 Shadow Word: Pain DOT
 1891 hp 14100/18524 gap  20.7 moved v 5.0 t 0.0 (gap +5.0) | near: 黑暗符文唤雷者#352@9->mage_fire:1144
 1892 hp 14100/18524 gap  17.0 moved v 3.7 t 0.0 (gap -3.7) | near: 灼热凝视#374@8->0
 1893 hp 14100/18524 gap  20.1 moved v 3.1 t 0.0 (gap +3.1)
 1894 hp 14100/18524 gap  18.5 moved v 1.7 t 0.0 (gap -1.6) | near: 灼热凝视#374@10->0
 1895 hp 15341/18524 gap  17.1 moved v 1.4 t 0.0 (gap -1.3) | near: 灼热凝视#374@8->0
 1896 hp 13886/18524 gap  10.5 moved v 6.7 t 0.0 (gap -6.6) | near: 灼热凝视#374@2->0
      1896.6 hit   1455 灼热凝视#374 Searing Gaze SPLASH(on 0)
 1897 hp 13886/18524 gap   3.3 moved v 7.8 t 0.0 (gap -7.2) | near: 灼热凝视#374@6->0
 1898 hp 15127/18524 gap   5.8 moved v 7.7 t 0.0 (gap +2.4)
 1899 hp 15127/18524 gap   8.9 moved v 3.7 t 0.0 (gap +3.1)
 1900 hp 15127/18524 gap  17.8 moved v 9.5 t 0.0 (gap +8.9)
 1901 hp  5974/18524 gap  23.3 moved v 5.7 t 0.0 (gap +5.5) | near: 黑暗符文保卫者#372@2->rogue_assassination:1143, 铁魔像看守者#373@2->rogue_assassination:1143, 黑暗符文保卫者#371@3->rogue_assassination:1143, 黑暗符文保卫者#370@3->rogue_assassination:1143, 黑暗符文保卫者#363@5->rogue_assassination:1143
      1901.3 hit   9108 铁魔像看守者#373 melee TARGETED
      1901.3 hit   4011 黑暗符文保卫者#372 melee TARGETED
      1901.9 hit   4736 黑暗符文保卫者#363 melee TARGETED
 1902 hp  5974/18524 gap  23.3 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#372@2->rogue_assassination:1143, 铁魔像看守者#373@2->rogue_assassination:1143, 黑暗符文保卫者#371@3->rogue_assassination:1143, 黑暗符文保卫者#370@3->rogue_assassination:1143, 黑暗符文保卫者#363@5->rogue_assassination:1143
      1902.5 hit   3060 黑暗符文保卫者#370 Cleave TARGETED
   damage in window: TARGETED 铁魔像看守者 melee 9108 (36%); TARGETED 黑暗符文保卫者 melee 8747 (35%); TARGETED 黑暗符文保卫者 Cleave 3060 (12%); DOT 黑暗符文唤雷者 Shadow Word: Pain 2969 (12%); SPLASH 灼热凝视 Searing Gaze 1455 (6%)
   gap 23.3 yd at 1901 s -> 23.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

