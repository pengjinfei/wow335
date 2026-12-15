# 死亡表：docs/investigations/hos-run-2026-12-14/h32

8 场，5 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h32/realm8 | 1812 s (30:12) | mage_fire:1144 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (26 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 9408 (49%); SPLASH 灼热凝视 Searing Gaze 6314 (33%); DOT 黑暗符文唤雷者 Shadow Word: Pain 3596 (19%)<br>gap 25.1 yd at 1800 s -> 25.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/h32-realm8.html#t=1809 ([截图](replay/h32-realm8-1809.png)) | 楼梯上两只唤雷者连续闪电箭（3 s 读条、目标=当前 victim）+ 灼热凝视打法师；盗贼在楼梯脚待机不上楼（第 33 项：近战目标排除楼梯唤雷者），没人去清它们（回放 30:23：两只唤雷者在楼梯上读条打牧师，盗贼满血站在坦克旁） | 撤回第 33 项：带 33 的 24 场 3 次团灭（h29×2、h32×1，都是楼梯唤雷者闪电箭/冲锋先杀治疗），不带的 32 场 0 团灭、2 次盗贼死；盗贼上楼清唤雷者是唤雷者控制的主要来源 |
| 2 | h32/realm8 | 1826 s (30:26) | priest_disc:1142 | gossip 1660 Brann: start the Tribunal of Ages (29 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 24165 (86%); SPLASH 灼热凝视 Searing Gaze 2792 (10%); SPLASH 卡德拉克 Glare of the Tribunal 1094 (4%)<br>gap 23.7 yd at 1824 s -> 23.5 at death; closed by the victim +5.0 yd, by the tank -4.7 yd | replay/h32-realm8.html#t=1823 ([截图](replay/h32-realm8-1823.png)) | 团灭连锁：首死见第 1 行（法师死后楼梯唤雷者继续闪电箭打牧师 24k，治疗倒下后余员相继死亡） | 随第 1 行处理 |
| 3 | h32/realm8 | 1838 s (30:38) | shaman_elemental:1145 | gossip 1660 Brann: start the Tribunal of Ages (31 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 17256 (94%); SPLASH 卡德拉克 Glare of the Tribunal 1023 (6%)<br>gap 24.4 yd at 1827 s -> 19.8 at death; closed by the victim +0.0 yd, by the tank +4.6 yd | replay/h32-realm8.html#t=1835 ([截图](replay/h32-realm8-1835.png)) | 团灭连锁：首死见第 1 行（法师死后楼梯唤雷者继续闪电箭打牧师 24k，治疗倒下后余员相继死亡） | 随第 1 行处理 |
| 4 | h32/realm8 | 1841 s (30:41) | shaman_elemental:1145 | gossip 1660 Brann: start the Tribunal of Ages (31 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 17256 (77%); CAST 黑暗符文唤雷者 Lightning Bolt 4634 (21%); SPLASH 卡德拉克 Glare of the Tribunal 607 (3%)<br>gap 24.4 yd at 1827 s -> 19.8 at death; closed by the victim +0.0 yd, by the tank +4.6 yd | replay/h32-realm8.html#t=1838 ([截图](replay/h32-realm8-1838.png)) | 团灭连锁：首死见第 1 行（法师死后楼梯唤雷者继续闪电箭打牧师 24k，治疗倒下后余员相继死亡） | 随第 1 行处理 |
| 5 | h32/realm8 | 1848 s (30:48) | paladin_prot:1141 | gossip 1660 Brann: start the Tribunal of Ages (15 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 7467 (47%); TARGETED 黑暗符文保卫者 melee 2532 (16%); TARGETED 铁魔像看守者 Ground Smash 2325 (15%); TARGETED 黑暗符文保卫者 Cleave 1397 (9%); TARGETED 铁魔像看守者 melee 1132 (7%); DOT 黑暗符文唤雷者 Shadow Word: Pain 1021 (6%)<br>gap 0.0 yd at 1833 s -> 0.0 at death; closed by the victim -2.4 yd, by the tank -2.4 yd | replay/h32-realm8.html#t=1845 ([截图](replay/h32-realm8-1845.png)) | 团灭连锁：首死见第 1 行（法师死后楼梯唤雷者继续闪电箭打牧师 24k，治疗倒下后余员相继死亡） | 随第 1 行处理 |

## 逐次倒推

### 1. h32/realm8 1812 s (30:12) mage_fire:1144

```
== mage_fire:1144 died at 1812.0 s; tank paladin_prot:1141; window 1797.0-1812.0 s
 1797 hp 14715/16473 gap  23.8 | tank did: set facing
 1798 hp 14715/16473 gap  23.8 moved v 0.0 t 0.0 (gap -0.0)
 1799 hp 14715/16473 gap  23.8 moved v 0.0 t 0.0 (gap -0.0)
 1800 hp 14715/16473 gap  25.1 moved v 0.0 t 2.1 (gap +1.3)
 1801 hp 14715/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
 1802 hp 14715/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
 1803 hp 14715/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
 1804 hp 14715/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
 1805 hp 14715/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
 1806 hp 14715/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
 1807 hp 12917/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0)
      1807.6 hit   1798 黑暗符文唤雷者#333 Shadow Word: Pain DOT
      1808.0 hit   4511 黑暗符文唤雷者#353 Lightning Bolt TARGETED
 1808 hp 10200/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#365@1->0 | tank did: tank assist
      1808.6 hit      0 灼热凝视#365 Searing Gaze SPLASH(on 0)
 1809 hp 10200/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#365@1->0 | tank did: tank assist
      1809.1 hit      0 灼热凝视#365 Searing Gaze SPLASH(on 0)
      1809.6 hit      0 黑暗符文唤雷者#333 Shadow Word: Pain DOT
      1809.6 hit    322 灼热凝视#365 Searing Gaze SPLASH(on 0)
 1810 hp  8380/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#365@1->0
      1810.1 hit   1498 灼热凝视#365 Searing Gaze SPLASH(on 0)
      1810.6 hit   1498 灼热凝视#365 Searing Gaze SPLASH(on 0)
 1811 hp  3586/16473 gap  25.1 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#365@1->0 | tank did: holy shield
      1811.1 hit   1498 灼热凝视#365 Searing Gaze SPLASH(on 0)
      1811.6 hit   1798 黑暗符文唤雷者#333 Shadow Word: Pain DOT
      1811.6 hit   1498 灼热凝视#365 Searing Gaze SPLASH(on 0)
 1812 hp     0/13453 gap  25.1 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#365@1->0
      1812.0 hit   4897 黑暗符文唤雷者#353 Lightning Bolt TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 9408 (49%); SPLASH 灼热凝视 Searing Gaze 6314 (33%); DOT 黑暗符文唤雷者 Shadow Word: Pain 3596 (19%)
   gap 25.1 yd at 1800 s -> 25.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 2. h32/realm8 1826 s (30:26) priest_disc:1142

```
== priest_disc:1142 died at 1826.6 s; tank paladin_prot:1141; window 1811.6-1826.6 s
 1811 hp 17050/17050 gap  23.1 | near: Dark Matter#11@10->0 | tank did: holy shield
 1812 hp 17050/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 1813 hp 17050/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0 | tank did: drop target
 1814 hp 17050/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 1815 hp 17050/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
      1815.2 hit      0 卡德拉克#280 Glare of the Tribunal SPLASH(on 0)
 1816 hp 17050/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
      1816.7 hit      0 黑暗符文唤雷者#333 Lightning Bolt TARGETED
 1817 hp 17050/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 1818 hp 17050/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 1819 hp 13586/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
      1819.6 hit   3464 黑暗符文唤雷者#353 Lightning Bolt TARGETED
 1820 hp  9377/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
      1820.4 hit   4209 黑暗符文唤雷者#368 Lightning Bolt TARGETED
 1821 hp  8816/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
      1821.2 hit    561 卡德拉克#280 Glare of the Tribunal SPLASH(on 0)
 1822 hp 11818/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
      1822.6 hit    533 卡德拉克#280 Glare of the Tribunal SPLASH(on 0)
 1823 hp 14217/17050 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: 灼热凝视#374@0->0, Dark Matter#11@10->0 | tank did: tank assist
      1823.6 hit   1396 灼热凝视#374 Searing Gaze SPLASH(on 0)
 1824 hp  8509/17050 gap  23.7 moved v 4.5 t 5.0 (gap +0.6) | near: 灼热凝视#374@5->0
      1824.0 hit   4033 黑暗符文唤雷者#369 Lightning Bolt TARGETED
      1824.2 hit   4654 黑暗符文唤雷者#368 Lightning Bolt TARGETED
      1824.6 hit   1396 灼热凝视#374 Searing Gaze SPLASH(on 0)
      1824.8 hit   3725 黑暗符文唤雷者#353 Lightning Bolt TARGETED
 1825 hp  3388/17050 gap  16.6 moved v 7.5 t 0.0 (gap -7.1)
 1826 hp     0/13890 gap  23.5 moved v 2.2 t 6.2 (gap +6.8) | near: 灼热凝视#374@10->0
      1826.6 hit   4080 黑暗符文唤雷者#369 Lightning Bolt TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 24165 (86%); SPLASH 灼热凝视 Searing Gaze 2792 (10%); SPLASH 卡德拉克 Glare of the Tribunal 1094 (4%)
   gap 23.7 yd at 1824 s -> 23.5 at death; closed by the victim +5.0 yd, by the tank -4.7 yd
```

### 3. h32/realm8 1838 s (30:38) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1838.3 s; tank paladin_prot:1141; window 1823.3-1838.3 s
 1823 hp 17239/17239 gap  12.9 | tank did: tank assist
 1824 hp 17239/17239 gap  18.3 moved v 1.9 t 5.0 (gap +5.7)
      1824.2 hit    416 卡德拉克#280 Glare of the Tribunal SPLASH(on 0)
 1825 hp 17239/17239 gap  21.1 moved v 4.1 t 0.0 (gap +2.8)
 1826 hp 17239/17239 gap  23.9 moved v 0.0 t 6.2 (gap +2.8)
 1827 hp 17239/17239 gap  24.4 moved v 0.0 t 1.3 (gap +0.5) | tank did: tank assist
 1828 hp 17239/17239 gap  19.1 moved v 0.0 t 7.8 (gap -5.3)
 1829 hp 17239/17239 gap  18.2 moved v 0.0 t 1.6 (gap -0.9)
 1830 hp 17239/17239 gap  18.2 moved v 0.0 t 0.0 (gap -0.0)
 1831 hp 16632/17239 gap  19.5 moved v 0.0 t 2.0 (gap +1.3) | tank did: tribunal flee dark matter
      1831.5 hit    607 卡德拉克#280 Glare of the Tribunal SPLASH(on 0)
 1832 hp 16632/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank face
 1833 hp 12437/17239 gap  19.8 moved v 0.0 t 1.1 (gap +0.2) | tank did: tank face
      1833.2 hit   4195 黑暗符文唤雷者#353 Lightning Bolt TARGETED
      1833.7 hit   4044 黑暗符文唤雷者#368 Lightning Bolt TARGETED
 1834 hp  8393/17239 gap  19.5 moved v 0.0 t 1.1 (gap -0.2) | tank did: tribunal flee dark matter
      1834.9 hit   4900 黑暗符文唤雷者#369 Lightning Bolt TARGETED
 1835 hp  3493/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1836 hp  3493/17239 gap  19.8 moved v 0.0 t 1.3 (gap +0.3)
 1837 hp  3493/17239 gap  19.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1838 hp     0/14149 gap  19.8 moved v 0.0 t 0.0 (gap -0.0)
      1838.3 hit   4117 黑暗符文唤雷者#368 Lightning Bolt TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 17256 (94%); SPLASH 卡德拉克 Glare of the Tribunal 1023 (6%)
   gap 24.4 yd at 1827 s -> 19.8 at death; closed by the victim +0.0 yd, by the tank +4.6 yd
```

### 4. h32/realm8 1841 s (30:41) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1841.3 s; tank paladin_prot:1141; window 1826.3-1841.3 s
 1826 hp 17239/17239 gap  23.9
 1827 hp 17239/17239 gap  24.4 moved v 0.0 t 1.3 (gap +0.5) | tank did: tank assist
 1828 hp 17239/17239 gap  19.1 moved v 0.0 t 7.8 (gap -5.3)
 1829 hp 17239/17239 gap  18.2 moved v 0.0 t 1.6 (gap -0.9)
 1830 hp 17239/17239 gap  18.2 moved v 0.0 t 0.0 (gap -0.0)
 1831 hp 16632/17239 gap  19.5 moved v 0.0 t 2.0 (gap +1.3) | tank did: tribunal flee dark matter
      1831.5 hit    607 卡德拉克#280 Glare of the Tribunal SPLASH(on 0)
 1832 hp 16632/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank face
 1833 hp 12437/17239 gap  19.8 moved v 0.0 t 1.1 (gap +0.2) | tank did: tank face
      1833.2 hit   4195 黑暗符文唤雷者#353 Lightning Bolt TARGETED
      1833.7 hit   4044 黑暗符文唤雷者#368 Lightning Bolt TARGETED
 1834 hp  8393/17239 gap  19.5 moved v 0.0 t 1.1 (gap -0.2) | tank did: tribunal flee dark matter
      1834.9 hit   4900 黑暗符文唤雷者#369 Lightning Bolt TARGETED
 1835 hp  3493/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1836 hp  3493/17239 gap  19.8 moved v 0.0 t 1.3 (gap +0.3)
 1837 hp  3493/17239 gap  19.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1838 hp     0/14149 gap  19.8 moved v 0.0 t 0.0 (gap -0.0)
      1838.3 hit   4117 黑暗符文唤雷者#368 Lightning Bolt TARGETED
 1839 hp  2829/14149 gap  19.8 moved v 0.0 t 0.0 (gap -0.0)
 1840 hp  2829/14149 gap  19.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
 1841 hp     0/14149 gap  19.8 moved v 0.0 t 0.0 (gap -0.0)
      1841.3 hit   4634 黑暗符文唤雷者#368 Lightning Bolt CAST(on him; meleeing paladin_prot:1141)
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 17256 (77%); CAST 黑暗符文唤雷者 Lightning Bolt 4634 (21%); SPLASH 卡德拉克 Glare of the Tribunal 607 (3%)
   gap 24.4 yd at 1827 s -> 19.8 at death; closed by the victim +0.0 yd, by the tank +4.6 yd
```

### 5. h32/realm8 1848 s (30:48) paladin_prot:1141

```
== paladin_prot:1141 died at 1848.2 s; tank paladin_prot:1141; window 1833.2-1848.2 s
 1833 hp  5862/28894 gap   0.0 | near: 铁魔像看守者#373@1->paladin_prot:1141, 黑暗符文保卫者#370@1->paladin_prot:1141, 黑暗符文保卫者#372@2->paladin_prot:1141, 黑暗符文保卫者#371@2->paladin_prot:1141, Dark Matter Target#378@9->0 | tank did: tank face
      1833.8 hit    996 黑暗符文保卫者#371 melee TARGETED
      1833.9 hit   1132 铁魔像看守者#373 melee TARGETED
      1833.9 hit   1016 黑暗符文保卫者#372 melee TARGETED
 1834 hp  2718/28894 gap   0.0 moved v 1.1 t 1.1 (gap +2.1) | near: Dark Matter Target#378@1->0, 铁魔像看守者#373@2->paladin_prot:1141, 黑暗符文保卫者#370@2->paladin_prot:1141, 黑暗符文保卫者#372@3->paladin_prot:1141, 黑暗符文保卫者#371@3->paladin_prot:1141 | tank did: tribunal flee dark matter
 1835 hp  2718/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter Target#378@1->0, 铁魔像看守者#373@2->paladin_prot:1141, 黑暗符文保卫者#370@2->paladin_prot:1141, 黑暗符文保卫者#372@3->paladin_prot:1141, 黑暗符文保卫者#371@3->paladin_prot:1141 | tank did: tank assist
 1836 hp  2718/28894 gap   0.0 moved v 1.3 t 1.3 (gap +2.6) | near: 铁魔像看守者#373@1->paladin_prot:1141, 黑暗符文保卫者#370@1->paladin_prot:1141, Dark Matter Target#378@1->0, 黑暗符文保卫者#372@2->paladin_prot:1141, 黑暗符文保卫者#371@2->paladin_prot:1141
 1837 hp  2718/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@1->paladin_prot:1141, 黑暗符文保卫者#370@1->paladin_prot:1141, 黑暗符文保卫者#372@2->paladin_prot:1141 | tank did: tank assist
 1838 hp  2718/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#370@1->paladin_prot:1141, 黑暗符文保卫者#372@2->paladin_prot:1141, 铁魔像看守者#373@2->paladin_prot:1141
 1839 hp  2718/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#370@1->paladin_prot:1141, 黑暗符文保卫者#372@2->paladin_prot:1141, 铁魔像看守者#373@2->paladin_prot:1141
 1840 hp  2718/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#372@2->paladin_prot:1141, 黑暗符文保卫者#370@2->paladin_prot:1141, 铁魔像看守者#373@2->paladin_prot:1141 | tank did: holy shield
 1841 hp  1824/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@2->paladin_prot:1141, 黑暗符文保卫者#370@2->paladin_prot:1141
      1841.1 hit    894 铁魔像看守者#373 Ground Smash TARGETED
 1842 hp  1824/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@2->paladin_prot:1141, 黑暗符文保卫者#370@2->paladin_prot:1141
      1842.8 hit   1397 黑暗符文保卫者#370 Cleave TARGETED
 1843 hp  9615/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@2->paladin_prot:1141, 黑暗符文保卫者#370@2->paladin_prot:1141 | tank did: tank assist
      1843.3 hit      0 黑暗符文唤雷者#353 Lightning Bolt TARGETED
      1843.7 hit   1554 黑暗符文唤雷者#369 Lightning Bolt TARGETED
 1844 hp  4917/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@2->paladin_prot:1141, 黑暗符文保卫者#370@2->paladin_prot:1141
      1844.4 hit   3144 黑暗符文唤雷者#368 Lightning Bolt TARGETED
      1844.8 hit    520 黑暗符文保卫者#370 melee TARGETED
 1845 hp  4397/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@2->paladin_prot:1141 | tank did: drop target
 1846 hp  3376/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@2->paladin_prot:1141
      1846.6 hit   1021 黑暗符文唤雷者#368 Shadow Word: Pain DOT
 1847 hp  3376/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@2->paladin_prot:1141
 1848 hp     0/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#373@2->rogue_assassination:1143
      1848.2 hit   2769 黑暗符文唤雷者#353 Lightning Bolt TARGETED
      1848.2 hit   1431 铁魔像看守者#373 Ground Smash TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 7467 (47%); TARGETED 黑暗符文保卫者 melee 2532 (16%); TARGETED 铁魔像看守者 Ground Smash 2325 (15%); TARGETED 黑暗符文保卫者 Cleave 1397 (9%); TARGETED 铁魔像看守者 melee 1132 (7%); DOT 黑暗符文唤雷者 Shadow Word: Pain 1021 (6%)
   gap 0.0 yd at 1833 s -> 0.0 at death; closed by the victim -2.4 yd, by the tank -2.4 yd
```

