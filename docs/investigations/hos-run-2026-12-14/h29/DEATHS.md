# 死亡表：docs/investigations/hos-run-2026-12-14/h29

8 场，11 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h29/realm5 | 1907 s (31:47) | priest_disc:1142 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (21 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 9145 (48%); CAST 黑暗符文保卫者 Charge 4380 (23%); CAST 黑暗符文唤雷者 Lightning Bolt 4122 (21%); TARGETED 黑暗符文唤雷者 Lightning Bolt 1301 (7%); SPLASH 卡德拉克 Glare of the Tribunal 301 (2%); SPLASH 灼热凝视 Searing Gaze 0 (0%)<br>gap 23.7 yd at 1904 s -> 6.9 at death; closed by the victim +8.2 yd, by the tank +8.6 yd | replay/h29-realm5.html#t=1904 ([截图](replay/h29-realm5-1904.png)) | 新一波三只护卫同时落地，一只冲锋到牧师、两只贴身，2 s 内 17k→0（1905.2 冲锋 4.4k、1905.9 两下近战各 4.4–4.7k、1907.1 闪电箭 4.1k）；牧师 1903 躲灼热凝视后朝坦克移动 8 码，正好进入护卫落点；坦克 1905 在接别的怪 | 第 33 项单独撤回复测（h30＝h28 二进制）：机制上看不出与第 33 项相关（盗贼伤害全打在护卫上，楼梯唤雷者存活中位数 20 s 不变，牧师吃闪电箭总量 h26–h29 无差），按规则撤回一批确认 |
| 2 | h29/realm5 | 1930 s (32:10) | paladin_prot:1141 | gossip 1660 Brann: start the Tribunal of Ages (19 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 8031 (43%); CAST 黑暗符文唤雷者 Lightning Bolt 2671 (14%); SPLASH Dark Matter Target Dark Matter 2665 (14%); TARGETED 黑暗符文保卫者 melee 2283 (12%); TARGETED 铁魔像看守者 melee 1557 (8%); TARGETED 黑暗符文保卫者 Charge 904 (5%); SPLASH 卡德拉克 Glare of the Tribunal 768 (4%)<br>gap 0.0 yd at 1915 s -> 0.0 at death; closed by the victim -34.9 yd, by the tank -34.9 yd | replay/h29-realm5.html#t=1927 ([截图](replay/h29-realm5-1927.png)) | 团灭连锁：首死见第 1 行（牧师死后无治疗，余下成员在同一波里相继死亡） | 随第 1 行处理 |
| 3 | h29/realm5 | 1932 s (32:12) | rogue_assassination:1143 | gossip 1660 Brann: start the Tribunal of Ages (22 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 4638 (45%); DOT 黑暗符文唤雷者 Shadow Word: Pain 4086 (40%); SPLASH 卡德拉克 Glare of the Tribunal 1599 (15%)<br>gap 15.9 yd at 1929 s -> 6.0 at death; closed by the victim +9.7 yd, by the tank +0.2 yd | replay/h29-realm5.html#t=1929 ([截图](replay/h29-realm5-1929.png)) | 团灭连锁：首死见第 1 行（牧师死后无治疗，余下成员在同一波里相继死亡） | 随第 1 行处理 |
| 4 | h29/realm5 | 1936 s (32:16) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (21 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 14247 (52%); TARGETED 黑暗符文唤雷者 Lightning Bolt 7364 (27%); TARGETED 铁魔像看守者 melee 3216 (12%); TARGETED 铁魔像看守者 Ground Smash 2633 (10%)<br>gap 21.1 yd at 1931 s -> 21.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/h29-realm5.html#t=1933 ([截图](replay/h29-realm5-1933.png)) | 团灭连锁：首死见第 1 行（牧师死后无治疗，余下成员在同一波里相继死亡） | 随第 1 行处理 |
| 5 | h29/realm5 | 1938 s (32:18) | mage_fire:1144 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (21 yd) | damage in window: TARGETED 黑暗符文保卫者 Charge 7258 (53%); TARGETED 黑暗符文保卫者 melee 5259 (39%); SPLASH 卡德拉克 Glare of the Tribunal 1119 (8%)<br>gap 31.7 yd at 1924 s -> 28.9 at death; closed by the victim +0.0 yd, by the tank +2.8 yd | replay/h29-realm5.html#t=1935 ([截图](replay/h29-realm5-1935.png)) | 团灭连锁：首死见第 1 行（牧师死后无治疗，余下成员在同一波里相继死亡） | 随第 1 行处理 |
| 6 | h29/realm8 | 1775 s (29:35) | priest_disc:1142 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (22 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 12806 (59%); TARGETED 黑暗符文保卫者 melee 4587 (21%); TARGETED 黑暗符文保卫者 Charge 3820 (18%); SPLASH 卡德拉克 Glare of the Tribunal 569 (3%)<br>gap 25.6 yd at 1763 s -> 23.5 at death; closed by the victim -0.5 yd, by the tank +2.8 yd | replay/h29-realm8.html#t=1772 ([截图](replay/h29-realm8-1772.png)) | 楼梯上两只唤雷者连续三发闪电箭打牧师（各约 4k，3 s 读条，无人打断），牧师 1767–1773 原地不动；1774 护卫冲锋+近战补刀 | 同第 1 行，撤回第 33 项复测；候选：远程优先打断/击杀对治疗读条的唤雷者（法师法术反制每批仅 21 次） |
| 7 | h29/realm8 | 1779 s (29:39) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (24 yd) | damage in window: TARGETED 黑暗符文保卫者 Cleave 10567 (49%); SPLASH 黑暗符文保卫者 Cleave 4122 (19%); DOT 黑暗符文唤雷者 Shadow Word: Pain 2794 (13%); TARGETED 黑暗符文保卫者 melee 2572 (12%); SPLASH 卡德拉克 Glare of the Tribunal 1727 (8%)<br>gap 21.6 yd at 1764 s -> 5.8 at death; closed by the victim -7.3 yd, by the tank +22.8 yd | replay/h29-realm8.html#t=1776 ([截图](replay/h29-realm8-1776.png)) | 团灭连锁：首死见第 6 行（牧师死后无治疗，余下成员在同一波里相继死亡） | 随第 6 行处理 |
| 8 | h29/realm8 | 1780 s (29:40) | mage_fire:1144 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (20 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 8573 (45%); SPLASH 黑暗符文保卫者 Cleave 8089 (42%); SPLASH 灼热凝视 Searing Gaze 1997 (10%); SPLASH 卡德拉克 Glare of the Tribunal 598 (3%)<br>gap 27.3 yd at 1775 s -> 8.3 at death; closed by the victim -2.6 yd, by the tank +22.0 yd | replay/h29-realm8.html#t=1777 ([截图](replay/h29-realm8-1777.png)) | 团灭连锁：首死见第 6 行（牧师死后无治疗，余下成员在同一波里相继死亡） | 随第 6 行处理 |
| 9 | h29/realm8 | 1800 s (30:00) | paladin_prot:1141 | gossip 1660 Brann: start the Tribunal of Ages (21 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 28475 (88%); TARGETED 黑暗符文保卫者 Cleave 1175 (4%); TARGETED 黑暗符文保卫者 Charge 884 (3%); TARGETED 铁魔像看守者 Ground Smash 756 (2%); TARGETED 黑暗符文保卫者 melee 753 (2%); SPLASH 卡德拉克 Glare of the Tribunal 467 (1%)<br>gap 0.0 yd at 1785 s -> 0.0 at death; closed by the victim -42.7 yd, by the tank -42.7 yd | replay/h29-realm8.html#t=1797 ([截图](replay/h29-realm8-1797.png)) | 团灭连锁：首死见第 6 行（牧师死后无治疗，余下成员在同一波里相继死亡） | 随第 6 行处理 |
| 10 | h29/realm8 | 1803 s (30:03) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (24 yd) | damage in window: SPLASH 灼热凝视 Searing Gaze 6000 (41%); TARGETED 黑暗符文保卫者 Charge 3409 (23%); TARGETED 铁魔像看守者 Ground Smash 2667 (18%); SPLASH 卡德拉克 Glare of the Tribunal 2457 (17%)<br>gap 27.6 yd at 1792 s -> 17.7 at death; closed by the victim +9.0 yd, by the tank +0.8 yd | replay/h29-realm8.html#t=1800 ([截图](replay/h29-realm8-1800.png)) | 团灭连锁：首死见第 6 行（牧师死后无治疗，余下成员在同一波里相继死亡） | 随第 6 行处理 |
| 11 | h29/realm8 | 1804 s (30:04) | rogue_assassination:1143 | gossip 1660 Brann: start the Tribunal of Ages (29 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 14130 (67%); SPLASH 铁魔像看守者 Ground Smash 4224 (20%); SPLASH 卡德拉克 Glare of the Tribunal 2891 (14%)<br>gap 16.7 yd at 1790 s -> 9.9 at death; closed by the victim +5.7 yd, by the tank -8.2 yd | replay/h29-realm8.html#t=1801 ([截图](replay/h29-realm8-1801.png)) | 团灭连锁：首死见第 6 行（牧师死后无治疗，余下成员在同一波里相继死亡） | 随第 6 行处理 |

## 逐次倒推

### 1. h29/realm5 1907 s (31:47) priest_disc:1142

```
== priest_disc:1142 died at 1907.1 s; tank paladin_prot:1141; window 1892.1-1907.1 s
 1892 hp 17050/17050 gap  11.9
 1893 hp 17050/17050 gap  11.9 moved v 0.0 t 0.0 (gap -0.0)
 1894 hp 17050/17050 gap  14.4 moved v 0.0 t 2.6 (gap +2.5)
 1895 hp 17050/17050 gap  11.4 moved v 3.9 t 6.5 (gap -3.3) | near: 铁魔像看守者#354@8->shaman_elemental:1145 | tank did: reach melee
      1895.3 hit      0 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
 1896 hp 17050/17050 gap  13.5 moved v 7.6 t 2.4 (gap +0.9) | near: Dark Matter Target#358@6->0 | tank did: hand of reckoning
 1897 hp 17050/17050 gap  17.4 moved v 5.1 t 0.3 (gap +3.8) | near: Dark Matter#11@8->0, Dark Matter Target#358@9->0 | tank did: tank face
 1898 hp 17050/17050 gap  17.5 moved v 0.0 t 0.3 (gap +0.1) | near: Dark Matter#11@8->0
 1899 hp 17050/17050 gap  17.5 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@8->0
 1900 hp 17050/17050 gap  17.5 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@8->0
 1901 hp 15749/17050 gap  17.5 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@8->0
      1901.0 hit   1301 黑暗符文唤雷者#347 Lightning Bolt TARGETED
 1902 hp 16945/17050 gap  19.0 moved v 0.0 t 2.8 (gap +1.5) | near: Dark Matter#11@8->0 | tank did: reach melee
 1903 hp 16945/17050 gap  23.5 moved v 2.9 t 7.8 (gap +3.9) | near: 灼热凝视#364@3->0, Dark Matter#11@10->0
      1903.8 hit      0 灼热凝视#364 Searing Gaze SPLASH(on 0)
 1904 hp 16644/17050 gap  23.7 moved v 7.6 t 1.9 (gap -0.4)
      1904.1 hit      0 黑暗符文唤雷者#347 Lightning Bolt TARGETED
      1904.4 hit    301 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
 1905 hp 12264/17050 gap  15.8 moved v 3.8 t 4.3 (gap -7.8) | near: 黑暗符文保卫者#362@2->paladin_prot:1141, 灼热凝视#364@10->0 | tank did: judgement of wisdom
      1905.2 hit   4380 黑暗符文保卫者#362 Charge CAST(on him; meleeing paladin_prot:1141)
      1905.9 hit   4423 黑暗符文保卫者#363 melee TARGETED
      1905.9 hit   4722 黑暗符文保卫者#361 melee TARGETED
 1906 hp  3119/17050 gap   6.9 moved v 5.8 t 4.5 (gap -9.0) | near: 黑暗符文保卫者#362@4->paladin_prot:1141, 黑暗符文保卫者#361@6->paladin_prot:1141, 黑暗符文保卫者#363@6->paladin_prot:1141, 灼热凝视#364@10->0, Dark Matter#11@10->0
 1907 hp     0/13890 gap   6.9 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#362@4->paladin_prot:1141, 黑暗符文保卫者#361@6->paladin_prot:1141, 黑暗符文保卫者#363@6->paladin_prot:1141, 灼热凝视#364@10->0, Dark Matter#11@10->0
      1907.1 hit   4122 黑暗符文唤雷者#347 Lightning Bolt CAST(on him; meleeing paladin_prot:1141)
   damage in window: TARGETED 黑暗符文保卫者 melee 9145 (48%); CAST 黑暗符文保卫者 Charge 4380 (23%); CAST 黑暗符文唤雷者 Lightning Bolt 4122 (21%); TARGETED 黑暗符文唤雷者 Lightning Bolt 1301 (7%); SPLASH 卡德拉克 Glare of the Tribunal 301 (2%); SPLASH 灼热凝视 Searing Gaze 0 (0%)
   gap 23.7 yd at 1904 s -> 6.9 at death; closed by the victim +8.2 yd, by the tank +8.6 yd
```

### 2. h29/realm5 1930 s (32:10) paladin_prot:1141

```
== paladin_prot:1141 died at 1930.7 s; tank paladin_prot:1141; window 1915.7-1930.7 s
 1915 hp  8564/28894 gap   0.0 | near: 黑暗符文保卫者#362@2->paladin_prot:1141 | tank did: hammer of wrath
 1916 hp  8564/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#362@2->paladin_prot:1141
 1917 hp  6050/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: drop target
      1917.2 hit   2514 黑暗符文唤雷者#368 Lightning Bolt TARGETED
      1917.8 hit    408 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
 1918 hp  1563/28894 gap   0.0 moved v 2.2 t 2.2 (gap +4.5) | tank did: reach melee
      1918.1 hit   2671 黑暗符文唤雷者#347 Lightning Bolt CAST(on him; meleeing shaman_elemental:1145)
      1918.6 hit   1408 黑暗符文唤雷者#367 Lightning Bolt TARGETED
 1919 hp  1563/28894 gap   0.0 moved v 8.1 t 8.1 (gap +16.1) | near: 黑暗符文唤雷者#367@5->paladin_prot:1141
 1920 hp  1563/28894 gap   0.0 moved v 8.0 t 8.0 (gap +16.1) | near: 黑暗符文唤雷者#367@3->paladin_prot:1141, 黑暗符文唤雷者#346@5->shaman_elemental:1145 | tank did: consecration
      1920.9 hit    200 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
 1921 hp 10551/28894 gap   0.0 moved v 4.1 t 4.1 (gap +8.2) | near: 黑暗符文唤雷者#346@2->shaman_elemental:1145, 铁魔像看守者#369@3->mage_fire:1144, 黑暗符文唤雷者#367@7->paladin_prot:1141 | tank did: reach melee
      1921.3 hit      0 黑暗符文唤雷者#368 Lightning Bolt CAST(on him; meleeing mage_fire:1144)
 1922 hp 10551/28894 gap   0.0 moved v 0.5 t 0.5 (gap +0.9) | near: 铁魔像看守者#369@1->paladin_prot:1141, 黑暗符文唤雷者#346@2->shaman_elemental:1145, 黑暗符文唤雷者#368@6->paladin_prot:1141, 黑暗符文唤雷者#367@8->paladin_prot:1141
 1923 hp 10551/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#369@1->paladin_prot:1141, 黑暗符文唤雷者#346@2->shaman_elemental:1145, 黑暗符文唤雷者#368@3->paladin_prot:1141, 黑暗符文唤雷者#367@8->paladin_prot:1141, 黑暗符文保卫者#376@9->paladin_prot:1141
 1924 hp  9647/28894 gap   0.0 moved v 2.1 t 2.1 (gap +4.3) | near: 黑暗符文唤雷者#346@0->shaman_elemental:1145, 黑暗符文保卫者#376@1->paladin_prot:1141, 黑暗符文唤雷者#368@2->paladin_prot:1141, 铁魔像看守者#369@2->paladin_prot:1141, 黑暗符文唤雷者#367@8->paladin_prot:1141
      1924.0 hit    904 黑暗符文保卫者#376 Charge TARGETED
 1925 hp  7964/28894 gap   0.0 moved v 2.5 t 2.5 (gap +5.0) | near: 黑暗符文唤雷者#346@3->shaman_elemental:1145, 铁魔像看守者#369@3->paladin_prot:1141, 黑暗符文保卫者#376@3->paladin_prot:1141, 黑暗符文保卫者#377@5->paladin_prot:1141, 黑暗符文保卫者#378@5->paladin_prot:1141, 黑暗符文唤雷者#368@5->mage_fire:1144 | tank did: tribunal flee dark matter
      1925.4 hit    867 黑暗符文保卫者#378 melee TARGETED
      1925.4 hit    816 黑暗符文保卫者#377 melee TARGETED
      1925.9 hit    600 黑暗符文保卫者#376 melee TARGETED
 1926 hp  6687/28894 gap   0.0 moved v 6.2 t 6.2 (gap +12.3) | near: 铁魔像看守者#369@2->paladin_prot:1141, 黑暗符文保卫者#376@3->paladin_prot:1141, 黑暗符文唤雷者#368@3->paladin_prot:1141, 黑暗符文保卫者#377@5->mage_fire:1144, 黑暗符文保卫者#378@5->mage_fire:1144, 黑暗符文唤雷者#346@9->shaman_elemental:1145 | tank did: cancel divine sacrifice
      1926.3 hit    677 铁魔像看守者#369 melee TARGETED
 1927 hp  6687/28894 gap   0.0 moved v 0.4 t 0.4 (gap +0.8) | near: 铁魔像看守者#369@2->paladin_prot:1141, 黑暗符文保卫者#376@3->paladin_prot:1141, 黑暗符文唤雷者#368@4->paladin_prot:1141, 黑暗符文唤雷者#346@9->mage_fire:1144 | tank did: set facing
 1928 hp  5647/28894 gap   0.0 moved v 0.1 t 0.1 (gap +0.3) | near: 铁魔像看守者#369@2->paladin_prot:1141, 黑暗符文保卫者#376@3->paladin_prot:1141, 黑暗符文唤雷者#368@4->paladin_prot:1141, Dark Matter Target#373@6->0, 黑暗符文唤雷者#346@9->mage_fire:1144 | tank did: tank face
      1928.5 hit    160 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
      1928.7 hit    880 铁魔像看守者#369 melee TARGETED
 1929 hp  5647/28894 gap   0.0 moved v 0.2 t 0.2 (gap +0.4) | near: 铁魔像看守者#369@2->paladin_prot:1141, 黑暗符文保卫者#376@3->paladin_prot:1141, Dark Matter Target#373@3->0, 黑暗符文唤雷者#368@4->paladin_prot:1141, 黑暗符文唤雷者#346@9->paladin_prot:1141 | tank did: tribunal flee dark matter
      1929.8 hit   2665 Dark Matter Target#373 Dark Matter SPLASH(on 0)
 1930 hp     0/24524 gap   0.0 moved v 0.4 t 0.4 (gap +0.8) | near: 铁魔像看守者#369@2->shaman_elemental:1145, 黑暗符文保卫者#376@3->shaman_elemental:1145, Dark Matter Target#373@3->0, 黑暗符文唤雷者#368@4->shaman_elemental:1145, 黑暗符文保卫者#378@7->rogue_assassination:1143, 黑暗符文保卫者#377@7->shaman_elemental:1145
      1930.7 hit   4109 黑暗符文唤雷者#368 Lightning Bolt TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 8031 (43%); CAST 黑暗符文唤雷者 Lightning Bolt 2671 (14%); SPLASH Dark Matter Target Dark Matter 2665 (14%); TARGETED 黑暗符文保卫者 melee 2283 (12%); TARGETED 铁魔像看守者 melee 1557 (8%); TARGETED 黑暗符文保卫者 Charge 904 (5%); SPLASH 卡德拉克 Glare of the Tribunal 768 (4%)
   gap 0.0 yd at 1915 s -> 0.0 at death; closed by the victim -34.9 yd, by the tank -34.9 yd
```

### 3. h29/realm5 1932 s (32:12) rogue_assassination:1143

```
== rogue_assassination:1143 died at 1932.7 s; tank paladin_prot:1141; window 1917.7-1932.7 s
 1917 hp  7836/18524 gap   3.7 | tank did: drop target
 1918 hp  7836/18524 gap   7.9 moved v 7.5 t 2.2 (gap +5.3) | near: 黑暗符文唤雷者#367@5->paladin_prot:1141 | tank did: reach melee
 1919 hp  7836/18524 gap   6.1 moved v 6.0 t 8.1 (gap -1.0) | near: 黑暗符文唤雷者#367@2->paladin_prot:1141, 黑暗符文唤雷者#346@8->shaman_elemental:1145
 1920 hp  7836/18524 gap   3.7 moved v 1.9 t 8.0 (gap -4.7) | near: 黑暗符文唤雷者#367@1->paladin_prot:1141, 黑暗符文唤雷者#346@9->shaman_elemental:1145 | tank did: consecration
 1921 hp  7836/18524 gap   7.7 moved v 0.0 t 4.1 (gap +4.0) | near: 黑暗符文唤雷者#367@1->paladin_prot:1141, 铁魔像看守者#369@8->mage_fire:1144, 黑暗符文唤雷者#346@9->shaman_elemental:1145 | tank did: reach melee
 1922 hp  7270/18524 gap   8.1 moved v 0.0 t 0.5 (gap +0.4) | near: 黑暗符文唤雷者#367@1->paladin_prot:1141, 铁魔像看守者#369@8->paladin_prot:1141, 黑暗符文唤雷者#346@9->shaman_elemental:1145
      1922.5 hit    566 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
 1923 hp  7270/18524 gap   8.1 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#367@1->paladin_prot:1141, 铁魔像看守者#369@8->paladin_prot:1141, 黑暗符文唤雷者#346@9->shaman_elemental:1145
 1924 hp  7270/18524 gap   8.6 moved v 0.0 t 2.1 (gap +0.5) | near: 黑暗符文唤雷者#367@1->paladin_prot:1141, 铁魔像看守者#369@8->paladin_prot:1141, 黑暗符文唤雷者#346@9->shaman_elemental:1145, 黑暗符文保卫者#376@9->paladin_prot:1141, 黑暗符文唤雷者#368@10->paladin_prot:1141
 1925 hp  7270/18524 gap   7.0 moved v 0.0 t 2.5 (gap -1.6) | near: 黑暗符文唤雷者#368@5->mage_fire:1144, 铁魔像看守者#369@8->paladin_prot:1141, 黑暗符文保卫者#376@9->paladin_prot:1141, 黑暗符文唤雷者#346@9->shaman_elemental:1145 | tank did: tribunal flee dark matter
 1926 hp  7270/18524 gap  12.6 moved v 7.3 t 6.2 (gap +5.5) | near: 灼热凝视#370@7->0, 黑暗符文保卫者#378@8->mage_fire:1144 | tank did: cancel divine sacrifice
 1927 hp  7270/18524 gap  12.6 moved v 0.4 t 0.4 (gap -0.0) | near: 灼热凝视#370@8->0 | tank did: set facing
 1928 hp  6153/18524 gap  13.1 moved v 0.5 t 0.1 (gap +0.5) | near: 灼热凝视#370@7->0, 黑暗符文保卫者#378@8->paladin_prot:1141, 黑暗符文保卫者#377@9->paladin_prot:1141 | tank did: tank face
      1928.7 hit   1117 黑暗符文唤雷者#368 Shadow Word: Pain DOT
 1929 hp  6153/18524 gap  15.9 moved v 3.6 t 0.2 (gap +2.7) | near: 黑暗符文保卫者#377@3->paladin_prot:1141, 黑暗符文保卫者#378@3->paladin_prot:1141, 灼热凝视#370@5->0 | tank did: tribunal flee dark matter
      1929.7 hit    475 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
 1930 hp  4281/18524 gap  11.4 moved v 4.3 t 0.4 (gap -4.5) | near: 黑暗符文保卫者#377@5->shaman_elemental:1145, 黑暗符文保卫者#378@5->rogue_assassination:1143
      1930.7 hit   1397 黑暗符文唤雷者#368 Shadow Word: Pain DOT
 1931 hp  3723/18524 gap   5.0 moved v 6.7 t 0.0 (gap -6.4) | near: 黑暗符文保卫者#376@3->shaman_elemental:1145, 黑暗符文保卫者#378@3->rogue_assassination:1143, 铁魔像看守者#369@4->shaman_elemental:1145, 黑暗符文唤雷者#368@4->shaman_elemental:1145, Dark Matter Target#373@4->0, 黑暗符文保卫者#377@10->shaman_elemental:1145
      1931.4 hit    558 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
 1932 hp     0/16384 gap   6.0 moved v 4.6 t 0.0 (gap +1.0) | near: 黑暗符文唤雷者#368@2->shaman_elemental:1145, 黑暗符文保卫者#378@3->shaman_elemental:1145, 黑暗符文保卫者#376@7->shaman_elemental:1145
      1932.7 hit   1572 黑暗符文唤雷者#368 Shadow Word: Pain DOT
      1932.7 hit   4638 黑暗符文保卫者#378 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 melee 4638 (45%); DOT 黑暗符文唤雷者 Shadow Word: Pain 4086 (40%); SPLASH 卡德拉克 Glare of the Tribunal 1599 (15%)
   gap 15.9 yd at 1929 s -> 6.0 at death; closed by the victim +9.7 yd, by the tank +0.2 yd
```

### 4. h29/realm5 1936 s (32:16) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1936.2 s; tank paladin_prot:1141; window 1921.2-1936.2 s
 1921 hp  9941/17239 gap  17.6 | near: 灼热凝视#370@9->0 | tank did: reach melee
 1922 hp  5746/17239 gap  16.9 moved v 2.8 t 0.5 (gap -0.6)
      1922.6 hit   4195 黑暗符文唤雷者#346 Lightning Bolt TARGETED
 1923 hp  5746/17239 gap  16.0 moved v 4.2 t 0.0 (gap -0.8) | near: 灼热凝视#370@8->0
 1924 hp  6728/17239 gap  17.0 moved v 2.1 t 2.1 (gap +0.9) | near: 灼热凝视#370@10->0
 1925 hp  6728/17239 gap  16.0 moved v 2.1 t 2.5 (gap -1.2) | tank did: tribunal flee dark matter
 1926 hp  3559/17239 gap  16.2 moved v 3.9 t 6.2 (gap +1.4) | near: 灼热凝视#370@8->0 | tank did: cancel divine sacrifice
      1926.4 hit   3169 黑暗符文唤雷者#346 Lightning Bolt TARGETED
 1927 hp 17239/17239 gap  15.1 moved v 1.6 t 0.4 (gap -1.1) | near: 灼热凝视#370@9->0 | tank did: set facing
 1928 hp 17239/17239 gap  12.7 moved v 2.5 t 0.1 (gap -2.4) | near: 灼热凝视#370@10->0, 黑暗符文唤雷者#368@10->paladin_prot:1141 | tank did: tank face
 1929 hp 17239/17239 gap  13.7 moved v 5.3 t 0.2 (gap +0.9) | near: 黑暗符文保卫者#377@3->paladin_prot:1141, 黑暗符文保卫者#378@3->paladin_prot:1141, 灼热凝视#370@7->0 | tank did: tribunal flee dark matter
 1930 hp 17239/17239 gap  17.9 moved v 7.6 t 0.4 (gap +4.3)
 1931 hp 17239/17239 gap  21.1 moved v 6.2 t 0.0 (gap +3.2) | near: 黑暗符文保卫者#377@8->shaman_elemental:1145
 1932 hp 17239/17239 gap  21.1 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#377@5->shaman_elemental:1145, 铁魔像看守者#369@8->shaman_elemental:1145
 1933 hp 15588/17239 gap  21.1 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#369@3->shaman_elemental:1145, 黑暗符文保卫者#377@3->shaman_elemental:1145, 黑暗符文保卫者#376@8->shaman_elemental:1145
      1933.1 hit   2633 铁魔像看守者#369 Ground Smash TARGETED
 1934 hp  9524/17239 gap  21.1 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#369@3->shaman_elemental:1145, 黑暗符文保卫者#377@3->shaman_elemental:1145, 黑暗符文保卫者#376@3->shaman_elemental:1145, 黑暗符文保卫者#378@6->shaman_elemental:1145
      1934.2 hit   2908 黑暗符文保卫者#376 melee TARGETED
      1934.2 hit   3156 黑暗符文保卫者#377 melee TARGETED
      1934.8 hit   2695 黑暗符文保卫者#378 melee TARGETED
 1935 hp  3613/17239 gap  21.1 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#376@2->shaman_elemental:1145, 铁魔像看守者#369@3->shaman_elemental:1145, 黑暗符文保卫者#377@3->shaman_elemental:1145, 黑暗符文保卫者#378@3->shaman_elemental:1145
      1935.5 hit   3216 铁魔像看守者#369 melee TARGETED
 1936 hp     0/14149 gap  21.1 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#376@3->mage_fire:1144, 铁魔像看守者#369@3->mage_fire:1144, 黑暗符文保卫者#378@4->mage_fire:1144, 黑暗符文保卫者#377@5->mage_fire:1144
      1936.2 hit   2544 黑暗符文保卫者#376 melee TARGETED
      1936.2 hit   2944 黑暗符文保卫者#377 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 melee 14247 (52%); TARGETED 黑暗符文唤雷者 Lightning Bolt 7364 (27%); TARGETED 铁魔像看守者 melee 3216 (12%); TARGETED 铁魔像看守者 Ground Smash 2633 (10%)
   gap 21.1 yd at 1931 s -> 21.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 5. h29/realm5 1938 s (32:18) mage_fire:1144

```
== mage_fire:1144 died at 1938.2 s; tank paladin_prot:1141; window 1923.2-1938.2 s
 1923 hp 12136/16473 gap  30.3
 1924 hp 12136/16473 gap  31.7 moved v 0.0 t 2.1 (gap +1.4)
 1925 hp 11515/16473 gap  30.8 moved v 0.0 t 2.5 (gap -0.9) | tank did: tribunal flee dark matter
      1925.2 hit    621 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
 1926 hp 11017/16473 gap  28.7 moved v 0.0 t 6.2 (gap -2.2) | tank did: cancel divine sacrifice
      1926.7 hit    498 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
 1927 hp  3759/16473 gap  29.0 moved v 0.0 t 0.4 (gap +0.3) | near: 黑暗符文保卫者#377@2->paladin_prot:1141, 黑暗符文保卫者#378@2->paladin_prot:1141 | tank did: set facing
      1927.6 hit   3225 黑暗符文保卫者#378 Charge TARGETED
      1927.7 hit   4033 黑暗符文保卫者#377 Charge TARGETED
 1928 hp  3759/16473 gap  29.0 moved v 0.0 t 0.1 (gap +0.1) | near: 黑暗符文保卫者#377@9->paladin_prot:1141, 黑暗符文保卫者#378@9->paladin_prot:1141 | tank did: tank face
 1929 hp  3759/16473 gap  29.2 moved v 0.0 t 0.2 (gap +0.1) | tank did: tribunal flee dark matter
 1930 hp  3759/16473 gap  28.9 moved v 0.0 t 0.4 (gap -0.2)
 1931 hp  3759/16473 gap  28.9 moved v 0.0 t 0.0 (gap -0.0)
 1932 hp  3759/16473 gap  28.9 moved v 0.0 t 0.0 (gap -0.0)
 1933 hp  3759/16473 gap  28.9 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#379@0->0
 1934 hp  3759/16473 gap  28.9 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#379@0->0
 1935 hp  3759/16473 gap  28.9 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#379@0->0
 1936 hp  3759/16473 gap  28.9 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#379@0->0, 黑暗符文保卫者#377@9->mage_fire:1144
 1937 hp  3759/16473 gap  28.9 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#379@0->0, 黑暗符文保卫者#377@3->mage_fire:1144, 黑暗符文保卫者#378@4->mage_fire:1144, 铁魔像看守者#369@4->mage_fire:1144, 黑暗符文保卫者#376@5->mage_fire:1144
 1938 hp  3759/16473 gap  28.9 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#379@0->0, 黑暗符文保卫者#377@3->mage_fire:1144, 黑暗符文保卫者#378@4->mage_fire:1144, 铁魔像看守者#369@4->mage_fire:1144, 黑暗符文保卫者#376@5->mage_fire:1144
      1938.2 hit   5259 黑暗符文保卫者#376 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 Charge 7258 (53%); TARGETED 黑暗符文保卫者 melee 5259 (39%); SPLASH 卡德拉克 Glare of the Tribunal 1119 (8%)
   gap 31.7 yd at 1924 s -> 28.9 at death; closed by the victim +0.0 yd, by the tank +2.8 yd
```

### 6. h29/realm8 1775 s (29:35) priest_disc:1142

```
== priest_disc:1142 died at 1775.1 s; tank paladin_prot:1141; window 1760.1-1775.1 s
 1760 hp 14028/17050 gap  23.3 | near: Dark Matter#11@8->0, 灼热凝视#350@8->0
 1761 hp 14028/17050 gap  23.3 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@8->0, 灼热凝视#350@8->0, Dark Matter Target#353@9->0
 1762 hp 14028/17050 gap  24.9 moved v 0.0 t 1.7 (gap +1.6) | near: Dark Matter#11@8->0, 灼热凝视#350@8->0, Dark Matter Target#353@9->0 | tank did: tribunal return to hold
 1763 hp 15269/17050 gap  25.6 moved v 0.0 t 0.8 (gap +0.7) | near: Dark Matter#11@8->0, 灼热凝视#350@8->0, Dark Matter Target#353@9->0 | tank did: tank face
 1764 hp 15269/17050 gap  24.2 moved v 0.0 t 1.5 (gap -1.4) | near: Dark Matter#11@8->0, 灼热凝视#350@8->0, Dark Matter Target#353@9->0 | tank did: set facing
 1765 hp 17050/17050 gap  17.2 moved v 0.0 t 7.3 (gap -7.0) | near: Dark Matter#11@8->0, 灼热凝视#350@8->0, Dark Matter Target#353@9->0
      1765.2 hit      0 黑暗符文唤雷者#342 Lightning Bolt TARGETED
 1766 hp 17050/17050 gap  22.6 moved v 7.4 t 2.8 (gap +5.5) | near: 灼热凝视#350@7->0 | tank did: set facing
 1767 hp 17050/17050 gap  24.5 moved v 3.4 t 0.0 (gap +1.9) | near: 灼热凝视#350@8->0 | tank did: hammer of the righteous
      1767.1 hit      0 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1768 hp 17050/17050 gap  24.5 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#350@8->0
 1769 hp 17050/17050 gap  24.5 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#350@8->0
      1769.7 hit   4058 黑暗符文唤雷者#342 Lightning Bolt TARGETED
 1770 hp 14188/17050 gap  24.5 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#350@8->0
      1770.4 hit      0 黑暗符文唤雷者#341 Lightning Bolt TARGETED
 1771 hp 14188/17050 gap  24.5 moved v 0.0 t 0.0 (gap -0.0)
 1772 hp 14188/17050 gap  24.5 moved v 0.0 t 0.0 (gap -0.0)
      1772.9 hit   4051 黑暗符文唤雷者#342 Lightning Bolt TARGETED
 1773 hp  9568/17050 gap  24.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tribunal pickup protector
      1773.1 hit    569 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1774 hp  6989/17050 gap  24.8 moved v 0.8 t 6.5 (gap +0.3) | near: 黑暗符文保卫者#358@2->paladin_prot:1141 | tank did: righteous defense on party
      1774.5 hit   3820 黑暗符文保卫者#358 Charge TARGETED
 1775 hp     0/13890 gap  23.5 moved v 3.5 t 4.9 (gap -1.6) | near: 黑暗符文保卫者#358@3->paladin_prot:1141, 黑暗符文保卫者#356@8->paladin_prot:1141
      1775.0 hit   4697 黑暗符文唤雷者#341 Lightning Bolt TARGETED
      1775.1 hit   4587 黑暗符文保卫者#356 melee TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 12806 (59%); TARGETED 黑暗符文保卫者 melee 4587 (21%); TARGETED 黑暗符文保卫者 Charge 3820 (18%); SPLASH 卡德拉克 Glare of the Tribunal 569 (3%)
   gap 25.6 yd at 1763 s -> 23.5 at death; closed by the victim -0.5 yd, by the tank +2.8 yd
```

### 7. h29/realm8 1779 s (29:39) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1779.5 s; tank paladin_prot:1141; window 1764.5-1779.5 s
 1764 hp 16675/17239 gap  21.6 | tank did: set facing
 1765 hp 17239/17239 gap  17.3 moved v 0.0 t 7.3 (gap -4.3)
 1766 hp 17239/17239 gap  19.5 moved v 0.0 t 2.8 (gap +2.2) | tank did: set facing
 1767 hp 17239/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: hammer of the righteous
 1768 hp 16667/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0)
      1768.6 hit    572 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1769 hp 16667/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0)
 1770 hp 16667/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0)
 1771 hp 16111/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0)
      1771.6 hit    556 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
      1772.0 hit   1397 黑暗符文唤雷者#341 Shadow Word: Pain DOT
 1772 hp 14714/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0)
 1773 hp 14714/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tribunal pickup protector
      1774.0 hit   1397 黑暗符文唤雷者#341 Shadow Word: Pain DOT
 1774 hp 12718/17239 gap  19.5 moved v 0.0 t 6.5 (gap +0.0) | near: 黑暗符文保卫者#358@4->paladin_prot:1141, 黑暗符文保卫者#356@10->priest_disc:1142 | tank did: righteous defense on party
      1774.6 hit    599 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1775 hp 12718/17239 gap  20.8 moved v 0.0 t 4.9 (gap +1.3) | near: 黑暗符文保卫者#358@2->paladin_prot:1141, 黑暗符文保卫者#356@7->paladin_prot:1141 | tank did: tank assist
 1776 hp 12718/17239 gap  18.3 moved v 0.0 t 3.9 (gap -2.5) | near: 黑暗符文保卫者#358@4->paladin_prot:1141, 黑暗符文保卫者#356@9->shaman_elemental:1145
 1777 hp 12871/17239 gap  10.5 moved v 0.0 t 7.8 (gap -7.8) | near: 黑暗符文保卫者#356@3->shaman_elemental:1145, 黑暗符文保卫者#358@6->shaman_elemental:1145
      1777.2 hit   2572 黑暗符文保卫者#356 melee TARGETED
 1778 hp 12871/17239 gap   8.0 moved v 6.0 t 7.0 (gap -2.6) | near: 黑暗符文保卫者#356@2->shaman_elemental:1145, 黑暗符文保卫者#358@4->shaman_elemental:1145 | tank did: judgement of wisdom
 1779 hp     0/14149 gap   5.8 moved v 4.9 t 5.5 (gap -1.9) | near: 黑暗符文保卫者#356@4->paladin_prot:1141, 黑暗符文保卫者#358@4->paladin_prot:1141, 黑暗符文保卫者#357@9->paladin_prot:1141 | tank did: reach melee
      1779.3 hit   5432 黑暗符文保卫者#358 Cleave TARGETED
      1779.4 hit   4122 黑暗符文保卫者#357 Cleave SPLASH(on paladin_prot:1141)
      1779.5 hit   5135 黑暗符文保卫者#356 Cleave TARGETED
   damage in window: TARGETED 黑暗符文保卫者 Cleave 10567 (49%); SPLASH 黑暗符文保卫者 Cleave 4122 (19%); DOT 黑暗符文唤雷者 Shadow Word: Pain 2794 (13%); TARGETED 黑暗符文保卫者 melee 2572 (12%); SPLASH 卡德拉克 Glare of the Tribunal 1727 (8%)
   gap 21.6 yd at 1764 s -> 5.8 at death; closed by the victim -7.3 yd, by the tank +22.8 yd
```

### 8. h29/realm8 1780 s (29:40) mage_fire:1144

```
== mage_fire:1144 died at 1780.5 s; tank paladin_prot:1141; window 1765.5-1780.5 s
 1765 hp 10140/16473 gap  24.7 | near: Dark Matter Target#353@2->0, Dark Matter#11@4->0, 灼热凝视#350@8->0
 1766 hp 13103/16473 gap  25.3 moved v 4.9 t 2.8 (gap +0.5) | near: 灼热凝视#350@4->0, Dark Matter Target#353@5->0, Dark Matter#11@8->0 | tank did: set facing
      1766.6 hit    499 灼热凝视#350 Searing Gaze SPLASH(on 0)
 1767 hp 14166/16473 gap  24.3 moved v 7.6 t 0.0 (gap -1.0) | near: 灼热凝视#350@6->0 | tank did: hammer of the righteous
      1767.1 hit   1498 灼热凝视#350 Searing Gaze SPLASH(on 0)
 1768 hp 14166/16473 gap  24.5 moved v 2.5 t 0.0 (gap +0.2) | near: 灼热凝视#350@8->0
 1769 hp 15481/16473 gap  24.5 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#350@8->0
 1770 hp 15481/16473 gap  24.5 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#350@8->0
 1771 hp 15481/16473 gap  24.5 moved v 0.0 t 0.0 (gap -0.0)
 1772 hp 16473/16473 gap  24.5 moved v 0.0 t 0.0 (gap -0.0)
 1773 hp 16473/16473 gap  24.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tribunal pickup protector
 1774 hp 16473/16473 gap  25.6 moved v 0.0 t 6.5 (gap +1.1) | near: 黑暗符文保卫者#358@3->paladin_prot:1141 | tank did: righteous defense on party
 1775 hp 16473/16473 gap  27.3 moved v 0.0 t 4.9 (gap +1.7) | near: 黑暗符文保卫者#358@7->paladin_prot:1141 | tank did: tank assist
 1776 hp 16473/16473 gap  24.6 moved v 0.0 t 3.9 (gap -2.7) | near: 黑暗符文保卫者#358@10->paladin_prot:1141
 1777 hp 16473/16473 gap  19.7 moved v 7.2 t 7.8 (gap -5.3)
 1778 hp 16473/16473 gap  13.5 moved v 0.0 t 7.0 (gap -6.2) | near: 黑暗符文保卫者#356@8->shaman_elemental:1145, 黑暗符文保卫者#358@10->shaman_elemental:1145 | tank did: judgement of wisdom
 1779 hp  7786/16473 gap   9.0 moved v 0.0 t 5.5 (gap -4.6) | near: 黑暗符文保卫者#358@8->paladin_prot:1141, 黑暗符文保卫者#356@8->paladin_prot:1141 | tank did: reach melee
      1779.1 hit    598 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
      1779.3 hit   8089 黑暗符文保卫者#358 Cleave SPLASH(on shaman_elemental:1145)
 1780 hp     0/13453 gap   8.3 moved v 0.0 t 1.3 (gap -0.7) | near: 黑暗符文保卫者#358@6->paladin_prot:1141, 黑暗符文保卫者#356@8->paladin_prot:1141 | tank did: tank assist
      1780.5 hit   3853 黑暗符文唤雷者#341 Lightning Bolt TARGETED
      1780.5 hit   4720 黑暗符文唤雷者#342 Lightning Bolt TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 8573 (45%); SPLASH 黑暗符文保卫者 Cleave 8089 (42%); SPLASH 灼热凝视 Searing Gaze 1997 (10%); SPLASH 卡德拉克 Glare of the Tribunal 598 (3%)
   gap 27.3 yd at 1775 s -> 8.3 at death; closed by the victim -2.6 yd, by the tank +22.0 yd
```

### 9. h29/realm8 1800 s (30:00) paladin_prot:1141

```
== paladin_prot:1141 died at 1801.0 s; tank paladin_prot:1141; window 1786.0-1801.0 s
 1785 hp 23094/28894 gap   0.0 | near: 黑暗符文保卫者#356@1->paladin_prot:1141
 1786 hp 19434/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#356@2->paladin_prot:1141
      1786.0 hit   3660 黑暗符文唤雷者#342 Lightning Bolt TARGETED
 1787 hp 15584/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#356@3->paladin_prot:1141
      1787.6 hit   3850 黑暗符文唤雷者#362 Lightning Bolt TARGETED
 1788 hp 15117/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#369@4->0
      1788.1 hit    467 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1789 hp 15117/28894 gap   0.0 moved v 6.8 t 6.8 (gap +13.5)
      1789.8 hit   3253 黑暗符文唤雷者#342 Lightning Bolt TARGETED
 1790 hp  8903/28894 gap   0.0 moved v 5.6 t 5.6 (gap +11.3)
      1790.3 hit   2961 黑暗符文唤雷者#341 Lightning Bolt TARGETED
 1791 hp  6241/28894 gap   0.0 moved v 8.1 t 8.1 (gap +16.1) | tank did: hand of reckoning
      1791.4 hit   2662 黑暗符文唤雷者#362 Lightning Bolt TARGETED
      1791.9 hit    756 铁魔像看守者#368 Ground Smash TARGETED
 1792 hp  2258/28894 gap   0.0 moved v 2.1 t 2.1 (gap +4.3) | near: 铁魔像看守者#368@3->paladin_prot:1141
      1792.4 hit   3227 黑暗符文唤雷者#363 Lightning Bolt TARGETED
 1793 hp   681/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#368@3->paladin_prot:1141
      1793.1 hit   1577 黑暗符文唤雷者#341 Lightning Bolt TARGETED
 1794 hp  9869/28894 gap   0.0 moved v 3.2 t 3.2 (gap +6.5) | near: 铁魔像看守者#368@4->shaman_elemental:1145 | tank did: cleanse magic on party
      1794.4 hit      0 黑暗符文唤雷者#342 Lightning Bolt TARGETED
      1794.8 hit   1340 黑暗符文唤雷者#362 Lightning Bolt TARGETED
 1795 hp  8529/28894 gap   0.0 moved v 6.6 t 6.6 (gap +13.3) | near: 铁魔像看守者#368@4->shaman_elemental:1145, 黑暗符文保卫者#377@10->paladin_prot:1141 | tank did: reach melee
      1795.9 hit    884 黑暗符文保卫者#377 Charge TARGETED
 1796 hp  7645/28894 gap   0.0 moved v 3.8 t 3.8 (gap +7.5) | near: 铁魔像看守者#368@2->paladin_prot:1141, 黑暗符文保卫者#377@2->paladin_prot:1141
 1797 hp  6047/28894 gap   0.0 moved v 2.1 t 2.1 (gap +4.2) | near: 黑暗符文保卫者#377@1->paladin_prot:1141, 铁魔像看守者#368@1->paladin_prot:1141, 黑暗符文保卫者#375@3->paladin_prot:1141, 黑暗符文保卫者#376@3->paladin_prot:1141
      1797.3 hit   1598 黑暗符文唤雷者#341 Lightning Bolt TARGETED
      1797.8 hit    753 黑暗符文保卫者#377 melee TARGETED
 1798 hp  2503/28894 gap   0.0 moved v 3.0 t 3.0 (gap +5.9) | near: 黑暗符文保卫者#375@1->paladin_prot:1141, 黑暗符文保卫者#376@1->paladin_prot:1141, 黑暗符文保卫者#377@1->paladin_prot:1141, 铁魔像看守者#368@3->paladin_prot:1141
      1798.0 hit   1306 黑暗符文唤雷者#363 Lightning Bolt TARGETED
      1798.5 hit   1485 黑暗符文唤雷者#362 Lightning Bolt TARGETED
 1799 hp   947/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#375@1->paladin_prot:1141, 黑暗符文保卫者#377@1->paladin_prot:1141, 黑暗符文保卫者#376@2->paladin_prot:1141, 铁魔像看守者#368@3->paladin_prot:1141 | tank did: tank assist
      1799.5 hit   1556 黑暗符文唤雷者#342 Lightning Bolt TARGETED
 1800 hp   947/28894 gap   0.0 moved v 1.4 t 1.4 (gap +2.8) | near: 铁魔像看守者#368@2->paladin_prot:1141, 黑暗符文保卫者#376@2->paladin_prot:1141, 黑暗符文保卫者#375@2->paladin_prot:1141, 黑暗符文保卫者#377@3->paladin_prot:1141
      1801.0 hit   1175 黑暗符文保卫者#376 Cleave TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 28475 (88%); TARGETED 黑暗符文保卫者 Cleave 1175 (4%); TARGETED 黑暗符文保卫者 Charge 884 (3%); TARGETED 铁魔像看守者 Ground Smash 756 (2%); TARGETED 黑暗符文保卫者 melee 753 (2%); SPLASH 卡德拉克 Glare of the Tribunal 467 (1%)
   gap 0.0 yd at 1785 s -> 0.0 at death; closed by the victim -42.7 yd, by the tank -42.7 yd
```

### 10. h29/realm8 1803 s (30:03) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1803.4 s; tank paladin_prot:1141; window 1788.4-1803.4 s
 1788 hp 13578/14149 gap   8.3 | near: 灼热凝视#369@6->0
 1789 hp 13578/14149 gap  19.1 moved v 6.2 t 6.8 (gap +11.7)
 1790 hp 13578/14149 gap  18.2 moved v 6.3 t 5.6 (gap -0.4) | near: 灼热凝视#369@6->0
 1791 hp 11463/14149 gap  21.6 moved v 3.9 t 8.1 (gap +3.1) | near: 灼热凝视#369@5->0 | tank did: hand of reckoning
      1791.1 hit    615 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
      1791.1 hit   1500 灼热凝视#369 Searing Gaze SPLASH(on 0)
      1791.6 hit   1500 灼热凝视#369 Searing Gaze SPLASH(on 0)
 1792 hp  9963/14149 gap  27.6 moved v 7.2 t 2.1 (gap +5.9) | near: Dark Matter Target#372@8->0, Dark Matter#11@9->0
 1793 hp  9963/14149 gap  23.4 moved v 4.7 t 0.0 (gap -4.2) | near: 灼热凝视#369@8->0, Dark Matter Target#372@9->0
 1794 hp  9343/14149 gap  26.4 moved v 1.9 t 3.2 (gap +3.1) | near: Dark Matter Target#372@8->0, Dark Matter#11@8->0, 灼热凝视#369@10->0 | tank did: cleanse magic on party
      1794.1 hit    620 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1795 hp  9343/14149 gap  18.4 moved v 2.7 t 6.6 (gap -8.1) | near: Dark Matter Target#372@6->0, Dark Matter#11@7->0 | tank did: reach melee
      1795.7 hit    613 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1796 hp  8730/14149 gap  12.0 moved v 6.2 t 3.8 (gap -6.6) | near: 灼热凝视#369@6->0, Dark Matter Target#372@9->0
 1797 hp  6621/14149 gap  14.8 moved v 7.6 t 2.1 (gap +2.8) | near: 灼热凝视#369@5->0
      1797.1 hit    609 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
      1797.1 hit   1500 灼热凝视#369 Searing Gaze SPLASH(on 0)
      1797.7 hit   1500 灼热凝视#369 Searing Gaze SPLASH(on 0)
 1798 hp  5121/14149 gap  17.1 moved v 6.4 t 3.0 (gap +2.7)
 1799 hp  5121/14149 gap  16.0 moved v 3.9 t 0.0 (gap -1.2) | near: 灼热凝视#369@8->0 | tank did: tank assist
 1800 hp  5121/14149 gap  17.7 moved v 5.2 t 1.4 (gap +1.7)
 1801 hp  5121/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0)
 1802 hp  1712/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#376@2->rogue_assassination:1143, 黑暗符文保卫者#375@6->rogue_assassination:1143, 黑暗符文保卫者#377@7->rogue_assassination:1143, 铁魔像看守者#368@7->shaman_elemental:1145
      1802.4 hit   3409 黑暗符文保卫者#376 Charge TARGETED
 1803 hp     0/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#368@4->rogue_assassination:1143, 黑暗符文保卫者#376@5->rogue_assassination:1143, 黑暗符文保卫者#377@6->rogue_assassination:1143, 黑暗符文保卫者#375@8->rogue_assassination:1143, 灼热凝视#378@8->0
      1803.4 hit   2667 铁魔像看守者#368 Ground Smash TARGETED
   damage in window: SPLASH 灼热凝视 Searing Gaze 6000 (41%); TARGETED 黑暗符文保卫者 Charge 3409 (23%); TARGETED 铁魔像看守者 Ground Smash 2667 (18%); SPLASH 卡德拉克 Glare of the Tribunal 2457 (17%)
   gap 27.6 yd at 1792 s -> 17.7 at death; closed by the victim +9.0 yd, by the tank +0.8 yd
```

### 11. h29/realm8 1804 s (30:04) rogue_assassination:1143

```
== rogue_assassination:1143 died at 1804.3 s; tank paladin_prot:1141; window 1789.3-1804.3 s
 1789 hp 15865/18524 gap  14.2 | near: 灼热凝视#369@7->0
      1789.5 hit    607 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1790 hp 15865/18524 gap  16.7 moved v 4.7 t 5.6 (gap +3.9)
 1791 hp 15865/18524 gap  14.6 moved v 3.4 t 8.1 (gap -0.9) | tank did: hand of reckoning
 1792 hp 15296/18524 gap   6.1 moved v11.2 t 2.1 (gap -6.8) | near: 铁魔像看守者#368@6->paladin_prot:1141
      1792.6 hit    569 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1793 hp 15296/18524 gap   4.4 moved v 4.0 t 0.0 (gap -1.7) | near: 铁魔像看守者#368@2->paladin_prot:1141
 1794 hp 15296/18524 gap   3.5 moved v 0.0 t 3.2 (gap -1.0) | near: 铁魔像看守者#368@5->shaman_elemental:1145 | tank did: cleanse magic on party
 1795 hp 15296/18524 gap   1.0 moved v 8.2 t 6.6 (gap +8.2) | near: 铁魔像看守者#368@3->shaman_elemental:1145 | tank did: reach melee
 1796 hp 15296/18524 gap   9.1 moved v 6.3 t 3.8 (gap +6.6) | near: 黑暗符文保卫者#375@3->paladin_prot:1141, 黑暗符文保卫者#376@3->paladin_prot:1141, 黑暗符文保卫者#377@7->paladin_prot:1141
 1797 hp 15296/18524 gap   3.5 moved v 8.1 t 2.1 (gap -8.1) | near: 黑暗符文保卫者#377@2->paladin_prot:1141, 铁魔像看守者#368@3->paladin_prot:1141, 黑暗符文保卫者#375@5->paladin_prot:1141, 黑暗符文保卫者#376@5->paladin_prot:1141
 1798 hp 15296/18524 gap   5.1 moved v 0.9 t 3.0 (gap +1.7) | near: 铁魔像看守者#368@3->paladin_prot:1141, 黑暗符文保卫者#377@4->paladin_prot:1141, 黑暗符文保卫者#375@4->paladin_prot:1141, 黑暗符文保卫者#376@4->paladin_prot:1141
      1798.7 hit    550 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1799 hp 14746/18524 gap   3.7 moved v 1.9 t 0.0 (gap -1.5) | near: 黑暗符文保卫者#376@2->paladin_prot:1141, 黑暗符文保卫者#377@3->paladin_prot:1141, 铁魔像看守者#368@3->paladin_prot:1141, 黑暗符文保卫者#375@4->paladin_prot:1141 | tank did: tank assist
 1800 hp 14195/18524 gap   5.4 moved v 2.1 t 1.4 (gap +1.4) | near: 黑暗符文保卫者#377@2->paladin_prot:1141, 铁魔像看守者#368@4->paladin_prot:1141, 黑暗符文保卫者#376@4->paladin_prot:1141, 黑暗符文保卫者#375@5->paladin_prot:1141
      1800.2 hit    551 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1801 hp 14195/18524 gap   5.2 moved v 1.2 t 0.0 (gap -0.2) | near: 黑暗符文保卫者#375@1->shaman_elemental:1145, 黑暗符文保卫者#377@3->shaman_elemental:1145, 黑暗符文保卫者#376@5->shaman_elemental:1145, 铁魔像看守者#368@5->shaman_elemental:1145
      1801.7 hit    614 卡德拉克#288 Glare of the Tribunal SPLASH(on 0)
 1802 hp  4852/18524 gap   9.9 moved v 5.3 t 0.0 (gap +4.7) | near: 黑暗符文保卫者#377@1->rogue_assassination:1143, 黑暗符文保卫者#375@1->rogue_assassination:1143, 铁魔像看守者#368@3->shaman_elemental:1145, 黑暗符文保卫者#376@6->rogue_assassination:1143
      1802.2 hit   4013 黑暗符文保卫者#377 melee TARGETED
      1802.5 hit   4716 黑暗符文保卫者#375 melee TARGETED
 1803 hp   628/18524 gap   9.9 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#378@0->0, 黑暗符文保卫者#375@1->rogue_assassination:1143, 黑暗符文保卫者#377@2->rogue_assassination:1143, 黑暗符文保卫者#376@3->rogue_assassination:1143, 铁魔像看守者#368@4->rogue_assassination:1143
      1803.4 hit   4224 铁魔像看守者#368 Ground Smash SPLASH(on shaman_elemental:1145)
 1804 hp   628/18524 gap   9.9 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#378@0->0, 黑暗符文保卫者#375@1->rogue_assassination:1143, 黑暗符文保卫者#377@2->rogue_assassination:1143, 黑暗符文保卫者#376@3->rogue_assassination:1143, 铁魔像看守者#368@4->rogue_assassination:1143
      1804.3 hit   5401 黑暗符文保卫者#377 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 melee 14130 (67%); SPLASH 铁魔像看守者 Ground Smash 4224 (20%); SPLASH 卡德拉克 Glare of the Tribunal 2891 (14%)
   gap 16.7 yd at 1790 s -> 9.9 at death; closed by the victim +5.7 yd, by the tank -8.2 yd
```

