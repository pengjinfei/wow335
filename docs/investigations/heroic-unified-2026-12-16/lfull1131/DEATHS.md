# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/lfull1131

8 场，6 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | lfull1131/realm3 | 1979 s (32:59) | priest_disc:1142 | gossip 1660 Brann: start the Tribunal of Ages (12 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 15051 (69%); TARGETED 黑暗符文保卫者 Cleave 6880 (31%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%)<br>gap 38.2 yd at 1965 s -> 8.5 at death; closed by the victim +14.4 yd, by the tank +23.4 yd | replay/lfull1131-realm3.html#t=1976 ([截图](replay/lfull1131-realm3-1976.png)) | 两波之间没有攻击者，牧师切到非战斗行为，跟着台阶上的坦克走了上去；坦克往回走时他还在上面，躲暗物质又选到更高处 (933,374)，正撞上下一波两只保卫者 | 第 114 轮：法庭战中远程不跟随坦克（HoSMultipliers.cpp），审查中 |
| 2 | lfull1131/realm3 | 2049 s (34:09) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (24 yd) | damage in window: CAST 黑暗符文唤雷者 Lightning Bolt 8819 (45%); TARGETED 黑暗符文保卫者 Charge 6143 (31%); CAST 黑暗符文保卫者 Charge 3046 (15%); SPLASH 卡德拉克 Glare of the Tribunal 1791 (9%)<br>gap 19.9 yd at 2046 s -> 9.2 at death; closed by the victim +0.0 yd, by the tank +10.7 yd | replay/lfull1131-realm3.html#t=2046 ([截图](replay/lfull1131-realm3-2046.png)) | 没有治疗：同一波三次冲锋 9189 加两发闪电箭 8819，10 秒只回了 2240 | 牧师死后约 70 秒没有治疗，随首死处理 |
| 3 | lfull1131/realm3 | 2071 s (34:31) | paladin_prot:1141 | gossip 1660 Brann: start the Tribunal of Ages (22 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 20224 (49%); TARGETED 黑暗符文保卫者 melee 16296 (39%); TARGETED 铁魔像看守者 Ground Smash 3126 (8%); TARGETED 铁魔像看守者 melee 1584 (4%); SPLASH 卡德拉克 Glare of the Tribunal 408 (1%); TARGETED 黑暗符文保卫者 Cleave 0 (0%)<br>gap 0.0 yd at 2056 s -> 0.0 at death; closed by the victim -9.5 yd, by the tank -9.5 yd | replay/lfull1131-realm3.html#t=2068 ([截图](replay/lfull1131-realm3-2068.png)) | 没有治疗：坦克被大地冲撞昏迷，两发闪电箭加两只保卫者 | 牧师死后约 70 秒没有治疗，随首死处理 |
| 4 | lfull1131/realm3 | 2072 s (34:32) | mage_fire:1144 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (25 yd) | damage in window: TARGETED 铁魔像看守者 melee 6151 (34%); TARGETED 黑暗符文保卫者 melee 5838 (32%); TARGETED 黑暗符文保卫者 Charge 4847 (27%); SPLASH 卡德拉克 Glare of the Tribunal 1202 (7%)<br>gap 28.7 yd at 2057 s -> 10.3 at death; closed by the victim +12.1 yd, by the tank +6.3 yd | replay/lfull1131-realm3.html#t=2069 ([截图](replay/lfull1131-realm3-2069.png)) | 坦克已死，怪转向法师 | 牧师死后约 70 秒没有治疗，随首死处理 |
| 5 | lfull1131/realm3 | 2073 s (34:33) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (26 yd) | damage in window: TARGETED 黑暗符文保卫者 Charge 6854 (46%); TARGETED 黑暗符文保卫者 Cleave 4413 (30%); SPLASH 卡德拉克 Glare of the Tribunal 3613 (24%)<br>gap 23.4 yd at 2058 s -> 9.4 at death; closed by the victim +7.7 yd, by the tank +6.3 yd | replay/lfull1131-realm3.html#t=2070 ([截图](replay/lfull1131-realm3-2070.png)) | 坦克已死，怪转向刚复生的萨满 | 牧师死后约 70 秒没有治疗，随首死处理 |
| 6 | lfull1131/realm3 | 2075 s (34:35) | rogue_assassination:1143 | gossip 1660 Brann: start the Tribunal of Ages (29 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 9956 (60%); SPLASH 铁魔像看守者 Ground Smash 3420 (21%); SPLASH 卡德拉克 Glare of the Tribunal 1764 (11%); DOT 黑暗符文唤雷者 Shadow Word: Pain 1440 (9%)<br>gap 8249.2 yd at 2074 s -> 8249.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/lfull1131-realm3.html#t=2072 ([截图](replay/lfull1131-realm3-2072.png)) | 全队只剩盗贼 | 牧师死后约 70 秒没有治疗，随首死处理 |

## 逐次倒推

### 1. lfull1131/realm3 1979 s (32:59) priest_disc:1142

```
== priest_disc:1142 died at 1979.2 s; tank paladin_prot:1141; window 1964.2-1979.2 s
 1964 hp 17050/17050 gap  32.4 | near: Dark Matter#11@10->0 | tank did: consecration
      1964.2 hit      0 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1965 hp 17050/17050 gap  38.2 moved v 0.0 t 5.8 (gap +5.8) | near: Dark Matter#11@10->0
 1966 hp 17050/17050 gap  38.2 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 1967 hp 17050/17050 gap  38.2 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0 | tank did: holy shield
 1968 hp 17050/17050 gap  33.8 moved v 0.0 t 4.7 (gap -4.4) | near: Dark Matter Target#308@9->0, Dark Matter#11@10->0
 1969 hp 17050/17050 gap  20.5 moved v 6.1 t 7.8 (gap -13.3)
 1970 hp 17050/17050 gap   8.3 moved v 7.6 t 6.3 (gap -12.8)
      1970.2 hit      0 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1971 hp 17050/17050 gap   9.7 moved v 7.6 t 7.9 (gap -7.3)
      1971.7 hit      0 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 1972 hp 17050/17050 gap  17.0 moved v 7.3 t 3.3 (gap +6.9) | tank did: tribunal return to hold
 1973 hp 17050/17050 gap  15.3 moved v 4.5 t 8.0 (gap -1.4) | tank did: tribunal flee dark matter
 1974 hp 17050/17050 gap  13.2 moved v 5.0 t 3.6 (gap -1.1) | near: 黑暗符文保卫者#311@5->shaman_elemental:1145, 黑暗符文保卫者#312@6->paladin_prot:1141, 黑暗符文保卫者#313@6->paladin_prot:1141
 1975 hp 13599/17050 gap  12.4 moved v 4.0 t 0.3 (gap -0.8) | near: 黑暗符文保卫者#312@4->priest_disc:1142, 黑暗符文保卫者#313@4->priest_disc:1142, 黑暗符文保卫者#311@4->shaman_elemental:1145 | tank did: tribunal flee dark matter
      1975.2 hit    714 黑暗符文保卫者#313 melee TARGETED
      1975.2 hit   4027 黑暗符文保卫者#312 melee TARGETED
 1976 hp 13599/17050 gap  12.8 moved v 3.2 t 1.3 (gap +0.1) | near: 黑暗符文保卫者#312@1->priest_disc:1142, 黑暗符文保卫者#313@2->priest_disc:1142 | tank did: cast blessing
 1977 hp  9909/17050 gap  13.1 moved v 1.1 t 1.3 (gap +0.3) | near: 黑暗符文保卫者#312@2->priest_disc:1142, 黑暗符文保卫者#313@3->priest_disc:1142
      1977.2 hit   2661 黑暗符文保卫者#312 melee TARGETED
      1977.2 hit   4177 黑暗符文保卫者#313 melee TARGETED
 1978 hp  9909/17050 gap   8.5 moved v 6.1 t 2.5 (gap -4.1) | near: 黑暗符文保卫者#312@3->priest_disc:1142, 黑暗符文保卫者#313@3->priest_disc:1142 | tank did: reach melee
 1979 hp     0/13890 gap   8.5 moved v 4.0 t 5.7 (gap +0.3) | near: 黑暗符文保卫者#313@1->paladin_prot:1141, 黑暗符文保卫者#312@6->paladin_prot:1141
      1979.2 hit   6880 黑暗符文保卫者#313 Cleave TARGETED
      1979.2 hit   3472 黑暗符文保卫者#312 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 melee 15051 (69%); TARGETED 黑暗符文保卫者 Cleave 6880 (31%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%)
   gap 38.2 yd at 1965 s -> 8.5 at death; closed by the victim +14.4 yd, by the tank +23.4 yd
```

### 2. lfull1131/realm3 2049 s (34:09) shaman_elemental:1145

```
== shaman_elemental:1145 died at 2049.0 s; tank paladin_prot:1141; window 2034.0-2049.0 s
 2034 hp 13112/17239 gap  17.0
 2035 hp 13112/17239 gap  13.2 moved v 3.8 t 0.0 (gap -3.8)
 2036 hp 13112/17239 gap  13.2 moved v 0.0 t 0.0 (gap -0.0)
 2037 hp 13112/17239 gap  13.2 moved v 0.0 t 0.0 (gap -0.0)
 2038 hp 13112/17239 gap  16.5 moved v 0.0 t 6.6 (gap +3.3)
 2039 hp 12504/17239 gap  11.2 moved v 0.0 t 6.4 (gap -5.2)
      2039.3 hit    608 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2040 hp 12504/17239 gap   8.7 moved v 0.0 t 4.2 (gap -2.5)
 2041 hp 13836/17239 gap   9.4 moved v 0.7 t 0.0 (gap +0.7) | tank did: flash of light on party
 2042 hp 14169/17239 gap  16.0 moved v 7.6 t 1.1 (gap +6.6)
      2042.3 hit    575 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2043 hp 13561/17239 gap  11.9 moved v 2.4 t 7.6 (gap -3.8)
      2043.6 hit    608 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2044 hp 13561/17239 gap   6.0 moved v 0.0 t 6.1 (gap -5.9) | tank did: tank assist
 2045 hp 13561/17239 gap  12.1 moved v 0.0 t 6.1 (gap +6.1) | tank did: tank assist
 2046 hp 13561/17239 gap  19.9 moved v 0.0 t 8.1 (gap +7.8)
 2047 hp  7418/17239 gap  17.5 moved v 0.0 t 2.5 (gap -2.4) | near: 黑暗符文保卫者#337@1->shaman_elemental:1145, 黑暗符文保卫者#335@2->paladin_prot:1141, 黑暗符文保卫者#336@4->paladin_prot:1141 | tank did: righteous defense on party
      2047.3 hit   3029 黑暗符文保卫者#336 Charge TARGETED
      2047.4 hit   3114 黑暗符文保卫者#337 Charge TARGETED
      2047.7 hit   3046 黑暗符文保卫者#335 Charge CAST(on him; meleeing paladin_prot:1141)
 2048 hp  4372/17239 gap  10.7 moved v 0.0 t 6.8 (gap -6.8) | near: 黑暗符文保卫者#337@2->paladin_prot:1141, 黑暗符文保卫者#335@8->paladin_prot:1141, 黑暗符文保卫者#336@9->paladin_prot:1141
      2048.8 hit   4004 黑暗符文唤雷者#330 Lightning Bolt CAST(on him; meleeing paladin_prot:1141)
 2049 hp     0/14149 gap   9.2 moved v 0.0 t 1.8 (gap -1.5) | near: 黑暗符文保卫者#337@7->paladin_prot:1141, 黑暗符文保卫者#335@9->paladin_prot:1141, 黑暗符文保卫者#336@9->paladin_prot:1141
      2049.0 hit   4815 黑暗符文唤雷者#331 Lightning Bolt CAST(on him; meleeing paladin_prot:1141)
   damage in window: CAST 黑暗符文唤雷者 Lightning Bolt 8819 (45%); TARGETED 黑暗符文保卫者 Charge 6143 (31%); CAST 黑暗符文保卫者 Charge 3046 (15%); SPLASH 卡德拉克 Glare of the Tribunal 1791 (9%)
   gap 19.9 yd at 2046 s -> 9.2 at death; closed by the victim +0.0 yd, by the tank +10.7 yd
```

### 3. lfull1131/realm3 2071 s (34:31) paladin_prot:1141

```
== paladin_prot:1141 died at 2071.6 s; tank paladin_prot:1141; window 2056.6-2071.6 s
 2056 hp  3750/28894 gap   0.0 | near: 黑暗符文保卫者#336@3->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 灼热凝视#344@9->0
 2057 hp  8704/28894 gap   0.0 moved v 3.2 t 3.2 (gap +6.3) | near: 黑暗符文保卫者#337@2->paladin_prot:1141, 黑暗符文保卫者#335@2->paladin_prot:1141, 铁魔像看守者#339@7->paladin_prot:1141 | tank did: tank assist
      2057.2 hit   1157 黑暗符文保卫者#336 melee TARGETED
      2057.3 hit   2034 黑暗符文保卫者#337 melee TARGETED
      2057.6 hit   1530 铁魔像看守者#339 Ground Smash TARGETED
 2058 hp  4142/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@1->shaman_elemental:1145, 黑暗符文保卫者#337@2->paladin_prot:1141, 黑暗符文保卫者#335@2->paladin_prot:1141
      2058.4 hit   1722 黑暗符文保卫者#335 melee TARGETED
      2058.6 hit   2840 黑暗符文唤雷者#331 Lightning Bolt TARGETED
 2059 hp  2299/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#337@2->paladin_prot:1141, 黑暗符文保卫者#335@2->paladin_prot:1141, 铁魔像看守者#339@7->shaman_elemental:1145
      2059.3 hit   1843 黑暗符文保卫者#337 melee TARGETED
 2060 hp  1551/28894 gap   0.0 moved v 0.1 t 0.1 (gap +0.2) | near: 黑暗符文保卫者#337@2->paladin_prot:1141, 黑暗符文保卫者#335@2->paladin_prot:1141, 铁魔像看守者#339@4->paladin_prot:1141 | tank did: tank assist
      2060.4 hit    748 黑暗符文保卫者#335 melee TARGETED
 2061 hp   958/28894 gap   0.0 moved v 0.5 t 0.5 (gap +1.0) | near: 黑暗符文保卫者#335@1->paladin_prot:1141, 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#337@2->paladin_prot:1141 | tank did: judgement of wisdom
      2061.3 hit    593 黑暗符文保卫者#337 melee TARGETED
 2062 hp 10146/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#335@2->paladin_prot:1141, 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#337@2->paladin_prot:1141
      2062.4 hit      0 黑暗符文保卫者#335 Cleave TARGETED
 2063 hp  3532/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#337@2->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141
      2063.1 hit   3263 黑暗符文唤雷者#331 Lightning Bolt TARGETED
      2063.1 hit   2631 黑暗符文唤雷者#330 Lightning Bolt TARGETED
      2063.3 hit    720 黑暗符文保卫者#337 melee TARGETED
 2064 hp  3532/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#335@2->paladin_prot:1141, 黑暗符文保卫者#337@2->paladin_prot:1141
 2065 hp 10100/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141
 2066 hp  9082/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141 | tank did: cleanse magic on party
      2066.3 hit    408 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
      2066.4 hit    610 黑暗符文保卫者#335 melee TARGETED
      2066.9 hit   2488 黑暗符文唤雷者#330 Lightning Bolt TARGETED
      2067.0 hit   3110 黑暗符文唤雷者#331 Lightning Bolt TARGETED
 2067 hp  1888/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141
      2067.4 hit   1596 铁魔像看守者#339 Ground Smash TARGETED
 2068 hp   171/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141 | tank did: tank assist
      2068.4 hit   1717 黑暗符文保卫者#335 melee TARGETED
 2069 hp  9762/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141
      2069.9 hit   1584 铁魔像看守者#339 melee TARGETED
 2070 hp  3606/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141, 黑暗符文保卫者#351@3->shaman_elemental:1145, 黑暗符文保卫者#350@8->paladin_prot:1141, 黑暗符文保卫者#352@8->shaman_elemental:1145
      2070.1 hit   2980 黑暗符文唤雷者#331 Lightning Bolt TARGETED
      2070.4 hit   1592 黑暗符文保卫者#335 melee TARGETED
 2071 hp     0/24524 gap   0.0 moved v 5.7 t 5.7 (gap +11.4) | near: 铁魔像看守者#339@2->mage_fire:1144, 灼热凝视#353@3->0, 黑暗符文保卫者#335@3->mage_fire:1144, 黑暗符文保卫者#351@5->shaman_elemental:1145, 黑暗符文保卫者#350@7->shaman_elemental:1145, 黑暗符文保卫者#352@7->shaman_elemental:1145 | tank did: tank assist
      2071.5 hit   2004 黑暗符文保卫者#352 melee TARGETED
      2071.5 hit   1556 黑暗符文保卫者#350 melee TARGETED
      2071.6 hit   2912 黑暗符文唤雷者#330 Lightning Bolt TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 20224 (49%); TARGETED 黑暗符文保卫者 melee 16296 (39%); TARGETED 铁魔像看守者 Ground Smash 3126 (8%); TARGETED 铁魔像看守者 melee 1584 (4%); SPLASH 卡德拉克 Glare of the Tribunal 408 (1%); TARGETED 黑暗符文保卫者 Cleave 0 (0%)
   gap 0.0 yd at 2056 s -> 0.0 at death; closed by the victim -9.5 yd, by the tank -9.5 yd
```

### 4. lfull1131/realm3 2072 s (34:32) mage_fire:1144

```
== mage_fire:1144 died at 2072.4 s; tank paladin_prot:1141; window 2057.4-2072.4 s
 2057 hp 13495/16473 gap  28.7 | tank did: tank assist
 2058 hp 13495/16473 gap  26.4 moved v 2.3 t 0.0 (gap -2.3)
      2058.7 hit    615 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2059 hp 12880/16473 gap  26.4 moved v 0.0 t 0.0 (gap -0.0)
 2060 hp 12880/16473 gap  26.3 moved v 0.0 t 0.1 (gap -0.1) | tank did: tank assist
 2061 hp 12880/16473 gap  25.8 moved v 0.0 t 0.5 (gap -0.5) | tank did: judgement of wisdom
      2061.7 hit    587 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2062 hp 12293/16473 gap  25.8 moved v 0.0 t 0.0 (gap -0.0)
 2063 hp 12293/16473 gap  23.0 moved v 3.5 t 0.0 (gap -2.8)
 2064 hp 12293/16473 gap  17.6 moved v 7.6 t 0.0 (gap -5.4) | near: 灼热凝视#344@9->0
 2065 hp 12293/16473 gap  15.5 moved v 4.0 t 0.0 (gap -2.1)
 2066 hp 12293/16473 gap  15.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: cleanse magic on party
 2067 hp 12293/16473 gap  15.5 moved v 0.0 t 0.0 (gap -0.0)
 2068 hp 12293/16473 gap  15.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 2069 hp 12293/16473 gap  15.5 moved v 0.0 t 0.0 (gap -0.0)
 2070 hp 12293/16473 gap  15.5 moved v 0.0 t 0.0 (gap -0.0)
 2071 hp 12293/16473 gap   9.8 moved v 0.0 t 5.7 (gap -5.7) | near: 黑暗符文保卫者#351@5->shaman_elemental:1145 | tank did: tank assist
 2072 hp     0/13453 gap  10.3 moved v 4.2 t 0.0 (gap +0.5) | near: 黑暗符文保卫者#352@3->shaman_elemental:1145, 黑暗符文保卫者#335@3->shaman_elemental:1145, 黑暗符文保卫者#351@4->shaman_elemental:1145, 铁魔像看守者#339@5->shaman_elemental:1145
      2072.1 hit   4847 黑暗符文保卫者#335 Charge TARGETED
      2072.3 hit   6151 铁魔像看守者#339 melee TARGETED
      2072.4 hit   5838 黑暗符文保卫者#335 melee TARGETED
   damage in window: TARGETED 铁魔像看守者 melee 6151 (34%); TARGETED 黑暗符文保卫者 melee 5838 (32%); TARGETED 黑暗符文保卫者 Charge 4847 (27%); SPLASH 卡德拉克 Glare of the Tribunal 1202 (7%)
   gap 28.7 yd at 2057 s -> 10.3 at death; closed by the victim +12.1 yd, by the tank +6.3 yd
```

### 5. lfull1131/realm3 2073 s (34:33) shaman_elemental:1145

```
== shaman_elemental:1145 died at 2073.4 s; tank paladin_prot:1141; window 2058.4-2073.4 s
 2058 hp  6224/14149 gap  23.4 | near: Dark Matter Target#347@5->0, Dark Matter#11@6->0
 2059 hp  6224/14149 gap  23.0 moved v 3.1 t 0.0 (gap -0.4) | near: Dark Matter Target#347@8->0, Dark Matter#11@9->0
 2060 hp  5611/14149 gap  20.6 moved v 3.2 t 0.1 (gap -2.5) | near: 灼热凝视#344@8->0 | tank did: tank assist
      2060.2 hit    613 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2061 hp  5611/14149 gap  22.3 moved v 4.0 t 0.5 (gap +1.7) | tank did: judgement of wisdom
 2062 hp  6705/14149 gap  23.1 moved v 0.8 t 0.0 (gap +0.8)
 2063 hp  6105/14149 gap  23.1 moved v 0.0 t 0.0 (gap -0.0)
      2063.1 hit    600 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2064 hp  6105/14149 gap  23.1 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter Target#347@9->0
 2065 hp  7199/14149 gap  18.0 moved v 6.9 t 0.0 (gap -5.1) | near: 灼热凝视#344@9->0
 2066 hp  7199/14149 gap  15.5 moved v 4.4 t 0.0 (gap -2.5) | tank did: cleanse magic on party
 2067 hp  6584/14149 gap  15.5 moved v 0.0 t 0.0 (gap -0.0)
      2067.5 hit    615 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2068 hp  7678/14149 gap  15.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 2069 hp  7086/14149 gap  15.5 moved v 0.0 t 0.0 (gap -0.0)
      2069.1 hit    592 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2070 hp  6486/14149 gap  15.5 moved v 0.0 t 0.0 (gap -0.0)
      2070.5 hit    600 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2071 hp  4066/14149 gap   9.8 moved v 0.0 t 5.7 (gap -5.7) | near: 黑暗符文保卫者#351@5->shaman_elemental:1145 | tank did: tank assist
      2071.1 hit   3514 黑暗符文保卫者#351 Charge TARGETED
 2072 hp   133/14149 gap   8.0 moved v 5.3 t 0.0 (gap -1.8) | near: 黑暗符文保卫者#351@3->shaman_elemental:1145, 铁魔像看守者#339@3->shaman_elemental:1145, 黑暗符文保卫者#352@3->shaman_elemental:1145, 黑暗符文保卫者#335@3->shaman_elemental:1145, 黑暗符文保卫者#350@8->shaman_elemental:1145
      2072.1 hit    593 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
      2072.4 hit   3340 黑暗符文保卫者#352 Charge TARGETED
 2073 hp     0/14149 gap   9.4 moved v 5.2 t 0.0 (gap +1.3) | near: 铁魔像看守者#339@1->rogue_assassination:1143, 黑暗符文保卫者#351@1->rogue_assassination:1143, 黑暗符文保卫者#352@1->rogue_assassination:1143, 黑暗符文保卫者#350@3->rogue_assassination:1143, 黑暗符文保卫者#335@5->rogue_assassination:1143
      2073.4 hit   4413 黑暗符文保卫者#351 Cleave TARGETED
   damage in window: TARGETED 黑暗符文保卫者 Charge 6854 (46%); TARGETED 黑暗符文保卫者 Cleave 4413 (30%); SPLASH 卡德拉克 Glare of the Tribunal 3613 (24%)
   gap 23.4 yd at 2058 s -> 9.4 at death; closed by the victim +7.7 yd, by the tank +6.3 yd
```

### 6. lfull1131/realm3 2075 s (34:35) rogue_assassination:1143

```
== rogue_assassination:1143 died at 2075.8 s; tank paladin_prot:1141; window 2060.8-2075.8 s
 2060 hp 13152/18524 gap   4.3 | near: 铁魔像看守者#339@1->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 灼热凝视#344@8->0 | tank did: tank assist
 2061 hp 13152/18524 gap   3.8 moved v 0.0 t 0.5 (gap -0.5) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 灼热凝视#344@8->0 | tank did: judgement of wisdom
 2062 hp 13152/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#335@2->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 灼热凝视#344@8->0
 2063 hp 13152/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#335@2->paladin_prot:1141, 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 灼热凝视#344@8->0
 2064 hp 11712/18524 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#339@2->paladin_prot:1141, 黑暗符文保卫者#335@2->paladin_prot:1141, 黑暗符文保卫者#337@3->paladin_prot:1141, 灼热凝视#344@8->0
      2064.4 hit   1440 黑暗符文唤雷者#331 Shadow Word: Pain DOT
      2064.7 hit    589 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2065 hp 11123/18524 gap   6.5 moved v 2.7 t 0.0 (gap +2.7) | near: 铁魔像看守者#339@5->paladin_prot:1141, 黑暗符文保卫者#335@5->paladin_prot:1141, 灼热凝视#344@6->0
 2066 hp 11123/18524 gap   5.2 moved v 2.3 t 0.0 (gap -1.4) | near: 铁魔像看守者#339@3->paladin_prot:1141, 黑暗符文保卫者#335@3->paladin_prot:1141, 灼热凝视#344@7->0 | tank did: cleanse magic on party
 2067 hp  7703/18524 gap   5.1 moved v 0.8 t 0.0 (gap -0.1) | near: 黑暗符文保卫者#335@3->paladin_prot:1141, 铁魔像看守者#339@3->paladin_prot:1141, 灼热凝视#344@7->0
      2067.4 hit   3420 铁魔像看守者#339 Ground Smash SPLASH(on paladin_prot:1141)
 2068 hp  7703/18524 gap   5.1 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#335@3->paladin_prot:1141, 铁魔像看守者#339@3->paladin_prot:1141 | tank did: tank assist
 2069 hp  7703/18524 gap   5.1 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#335@3->paladin_prot:1141, 铁魔像看守者#339@3->paladin_prot:1141
 2070 hp  7703/18524 gap  12.7 moved v 8.0 t 0.0 (gap +7.6) | near: 黑暗符文保卫者#351@10->shaman_elemental:1145
 2071 hp  7703/18524 gap  13.1 moved v 7.1 t 5.7 (gap -0.7) | tank did: tank assist
 2072 hp  7703/18524 gap  17.0 moved v 8.7 t 0.0 (gap +4.0) | near: Dark Matter#11@7->0
 2073 hp  7703/18524 gap  15.8 moved v 9.0 t 0.0 (gap -1.2)
      2073.8 hit    600 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
 2074 hp  7103/18524 gap 8249.2 moved v 5.2 t8239.7 (gap +8231.4) | near: 黑暗符文保卫者#350@1->rogue_assassination:1143, 铁魔像看守者#339@1->rogue_assassination:1143, 黑暗符文保卫者#351@2->rogue_assassination:1143, 黑暗符文保卫者#352@2->rogue_assassination:1143
 2075 hp  6528/18524 gap 8249.2 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#350@1->rogue_assassination:1143, 铁魔像看守者#339@1->rogue_assassination:1143, 黑暗符文保卫者#351@2->rogue_assassination:1143, 黑暗符文保卫者#352@2->rogue_assassination:1143
      2075.3 hit    575 卡德拉克#279 Glare of the Tribunal SPLASH(on 0)
      2075.8 hit   9956 黑暗符文保卫者#351 melee TARGETED
   damage in window: TARGETED 黑暗符文保卫者 melee 9956 (60%); SPLASH 铁魔像看守者 Ground Smash 3420 (21%); SPLASH 卡德拉克 Glare of the Tribunal 1764 (11%); DOT 黑暗符文唤雷者 Shadow Word: Pain 1440 (9%)
   gap 8249.2 yd at 2074 s -> 8249.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

