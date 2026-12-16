# 死亡表：docs/investigations/pos-ambush-2026-12-15/g1

8 场，6 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | g1/realm4 | 1889 s (31:29) | paladin_prot:1131 | summoned 1000 second ambush, lower (10 yd) | damage in window: TARGETED 阵亡的战士 melee 43569 (58%); TARGETED 怒骨冰骸 Frostbolt 16080 (21%); TARGETED 阵亡的战士 Arcing Slice 15698 (21%)<br>gap 0.0 yd at 1874 s -> 0.0 at death; closed by the victim -5.8 yd, by the tank -5.8 yd | replay/g1-realm4.html#t=1886 (数据目录截图 `replay/g1-realm4-1886.png`) | 正义防御已接回 #562，走到近战范围后重新转向它，背对四名战士 | H 修复首死前的近身选怪，保留接队友身上的怪 |
| 2 | g1/realm4 | 1895 s (31:35) | mage_fire:1134 | summoned 1000 second ambush, lower (25 yd) | damage in window: TARGETED 阵亡的战士 melee 24868 (100%)<br>gap 39.6 yd at 1880 s -> 34.3 at death; closed by the victim +0.0 yd, by the tank +5.3 yd | replay/g1-realm4.html#t=1892 (数据目录截图 `replay/g1-realm4-1892.png`) | 倒坦后战士转法师，吃普攻 24868 | H 修复首死前的近身选怪，保留接队友身上的怪 |
| 3 | g1/realm4 | 1902 s (31:42) | shaman_elemental:1135 | summoned 1000 second ambush, lower (25 yd) | damage in window: TARGETED 阵亡的战士 melee 24639 (76%); TARGETED 阵亡的战士 Arcing Slice 4464 (14%); CAST 阵亡的战士 Arcing Slice 3305 (10%)<br>gap 34.3 yd at 1887 s -> 34.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/g1-realm4.html#t=1899 (数据目录截图 `replay/g1-realm4-1899.png`) | 倒坦后失去保护，萨满被普攻和弧形斩击杀 | H 修复首死前的近身选怪，保留接队友身上的怪 |
| 4 | g1/realm4 | 1903 s (31:43) | priest_disc:1132 | summoned 1000 second ambush, lower (28 yd) | damage in window: TARGETED 阵亡的战士 Arcing Slice 14020 (56%); TARGETED 阵亡的战士 melee 10896 (44%)<br>gap 37.3 yd at 1896 s -> 37.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/g1-realm4.html#t=1900 (数据目录截图 `replay/g1-realm4-1900.png`) | 失去前排，牧师被弧形斩和普攻击杀 | H 修复首死前的近身选怪，保留接队友身上的怪 |
| 5 | g1/realm4 | 1909 s (31:49) | shaman_elemental:1135 | summoned 1000 second ambush, lower (25 yd) | damage in window: TARGETED 阵亡的战士 melee 34101 (81%); TARGETED 阵亡的战士 Arcing Slice 4464 (11%); CAST 阵亡的战士 Arcing Slice 3305 (8%)<br>gap 34.3 yd at 1894 s -> 34.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/g1-realm4.html#t=1906 (数据目录截图 `replay/g1-realm4-1906.png`) | 萨满复生时战士未清，再被普攻击杀 | H 修复首死前的近身选怪，保留接队友身上的怪 |
| 6 | g1/realm4 | 1910 s (31:50) | rogue_assassination:1133 | summoned 1000 second ambush, lower (21 yd) | damage in window: TARGETED 阵亡的战士 melee 14678 (48%); TARGETED 阵亡的战士 Arcing Slice 8174 (27%); CAST 阵亡的战士 Arcing Slice 7818 (25%)<br>gap 30.8 yd at 1903 s -> 30.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/g1-realm4.html#t=1907 (数据目录截图 `replay/g1-realm4-1907.png`) | 盗贼最后独扛战士死亡 | H 修复首死前的近身选怪，保留接队友身上的怪 |

## 逐次倒推

### 1. g1/realm4 1889 s (31:29) paladin_prot:1131

```
== paladin_prot:1131 died at 1889.1 s; tank paladin_prot:1131; window 1874.1-1889.1 s
 1874 hp  9595/28894 gap   0.0 | near: 阵亡的战士#559@1->paladin_prot:1131, 阵亡的战士#560@2->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#558@2->paladin_prot:1131
      1874.9 hit      0 阵亡的战士#560 melee TARGETED
 1875 hp 11136/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->paladin_prot:1131, 阵亡的战士#560@2->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#558@2->paladin_prot:1131 | tank did: righteous defense
      1875.3 hit      0 阵亡的战士#557 melee TARGETED
      1875.8 hit   2700 怒骨冰骸#562 Frostbolt TARGETED
 1876 hp  8436/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->paladin_prot:1131, 阵亡的战士#560@2->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#558@2->paladin_prot:1131
      1876.9 hit   3085 阵亡的战士#560 melee TARGETED
 1877 hp  5151/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->paladin_prot:1131, 阵亡的战士#560@2->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#558@2->paladin_prot:1131
      1877.0 hit   2375 阵亡的战士#559 melee TARGETED
      1877.0 hit   2302 阵亡的战士#558 melee TARGETED
 1878 hp 11116/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->paladin_prot:1131, 阵亡的战士#560@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#558@2->paladin_prot:1131, 怒骨冰骸#562@9->mage_fire:1134
      1878.9 hit   1399 阵亡的战士#560 melee TARGETED
 1879 hp 14276/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->paladin_prot:1131, 阵亡的战士#560@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#558@2->paladin_prot:1131, 怒骨冰骸#562@10->paladin_prot:1131 | tank did: tank assist
 1880 hp 14902/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->paladin_prot:1131, 阵亡的战士#560@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#558@2->paladin_prot:1131, 怒骨冰骸#562@10->paladin_prot:1131
      1880.2 hit   2983 阵亡的战士#557 melee TARGETED
      1880.9 hit   3097 阵亡的战士#560 melee TARGETED
      1881.0 hit   3919 阵亡的战士#557 Arcing Slice TARGETED
 1881 hp 12595/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#560@2->paladin_prot:1131, 阵亡的战士#558@2->paladin_prot:1131, 怒骨冰骸#562@10->paladin_prot:1131 | tank did: judgement of wisdom
      1881.0 hit    479 阵亡的战士#559 melee TARGETED
      1881.3 hit   1759 阵亡的战士#559 Arcing Slice TARGETED
 1882 hp  9120/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#560@2->paladin_prot:1131, 阵亡的战士#558@2->paladin_prot:1131, 怒骨冰骸#562@10->paladin_prot:1131 | tank did: tank assist
      1882.6 hit    749 阵亡的战士#557 melee TARGETED
      1882.8 hit   6378 怒骨冰骸#562 Frostbolt TARGETED
      1882.9 hit      0 阵亡的战士#560 melee TARGETED
 1883 hp 16027/28894 gap   0.0 moved v 1.4 t 1.4 (gap +2.7) | near: 阵亡的战士#559@0->paladin_prot:1131, 阵亡的战士#558@0->paladin_prot:1131, 阵亡的战士#557@1->paladin_prot:1131, 阵亡的战士#560@2->paladin_prot:1131, 怒骨冰骸#562@9->mage_fire:1134
      1883.0 hit      0 阵亡的战士#559 melee TARGETED
 1884 hp 20803/28894 gap   0.0 moved v 3.9 t 3.9 (gap +7.9) | near: 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#559@3->paladin_prot:1131, 阵亡的战士#560@3->paladin_prot:1131, 阵亡的战士#558@3->paladin_prot:1131, 怒骨冰骸#562@5->paladin_prot:1131 | tank did: tank assist
      1885.0 hit   2294 阵亡的战士#560 melee TARGETED
      1885.0 hit   3142 阵亡的战士#557 melee TARGETED
 1885 hp 13566/28894 gap   0.0 moved v 0.5 t 0.5 (gap +0.9) | near: 阵亡的战士#558@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#559@3->paladin_prot:1131, 阵亡的战士#560@3->paladin_prot:1131, 怒骨冰骸#562@4->paladin_prot:1131
      1885.0 hit   2385 阵亡的战士#559 melee TARGETED
      1885.0 hit   3116 阵亡的战士#558 melee TARGETED
 1886 hp  6564/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#559@3->paladin_prot:1131, 阵亡的战士#560@3->paladin_prot:1131, 怒骨冰骸#562@4->paladin_prot:1131
      1886.1 hit   7002 怒骨冰骸#562 Frostbolt TARGETED
      1887.0 hit   2085 阵亡的战士#560 melee TARGETED
 1887 hp  1959/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#559@3->paladin_prot:1131, 阵亡的战士#560@3->paladin_prot:1131, 怒骨冰骸#562@4->paladin_prot:1131 | tank did: hand of reckoning
      1887.0 hit   2054 阵亡的战士#559 melee TARGETED
      1887.0 hit   2515 阵亡的战士#558 melee TARGETED
      1887.4 hit   2527 阵亡的战士#557 melee TARGETED
 1888 hp  9220/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#559@3->paladin_prot:1131, 阵亡的战士#560@3->paladin_prot:1131, 怒骨冰骸#562@4->paladin_prot:1131
      1888.5 hit   3192 阵亡的战士#558 Arcing Slice TARGETED
      1888.6 hit      0 阵亡的战士#559 Arcing Slice TARGETED
      1888.6 hit   3312 阵亡的战士#557 Arcing Slice TARGETED
      1889.0 hit   2086 阵亡的战士#560 melee TARGETED
 1889 hp     0/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@1->priest_disc:1132, 阵亡的战士#560@2->priest_disc:1132, 阵亡的战士#559@2->priest_disc:1132, 阵亡的战士#557@3->priest_disc:1132, 怒骨冰骸#562@4->mage_fire:1134
      1889.0 hit   2425 阵亡的战士#559 melee TARGETED
      1889.0 hit   2471 阵亡的战士#558 melee TARGETED
      1889.1 hit   3516 阵亡的战士#560 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 melee 43569 (58%); TARGETED 怒骨冰骸 Frostbolt 16080 (21%); TARGETED 阵亡的战士 Arcing Slice 15698 (21%)
   gap 0.0 yd at 1874 s -> 0.0 at death; closed by the victim -5.8 yd, by the tank -5.8 yd
```

### 2. g1/realm4 1895 s (31:35) mage_fire:1134

```
== mage_fire:1134 died at 1895.9 s; tank paladin_prot:1131; window 1880.9-1895.9 s
 1880 hp 16473/16473 gap  39.6
 1881 hp 16473/16473 gap  39.6 moved v 0.0 t 0.0 (gap -0.0) | tank did: judgement of wisdom
 1882 hp 16473/16473 gap  39.6 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1883 hp 16473/16473 gap  38.4 moved v 0.0 t 1.4 (gap -1.3)
 1884 hp 16473/16473 gap  34.7 moved v 0.0 t 3.9 (gap -3.6) | tank did: tank assist
 1885 hp 16473/16473 gap  34.3 moved v 0.0 t 0.5 (gap -0.4)
 1886 hp 16473/16473 gap  34.3 moved v 0.0 t 0.0 (gap -0.0)
 1887 hp 16473/16473 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | tank did: hand of reckoning
 1888 hp 16473/16473 gap  34.3 moved v 0.0 t 0.0 (gap -0.0)
 1889 hp 16473/16473 gap  34.3 moved v 0.0 t 0.0 (gap -0.0)
 1890 hp 16473/16473 gap  34.3 moved v 0.0 t 0.0 (gap -0.0)
 1891 hp 16473/16473 gap  34.3 moved v 0.0 t 0.0 (gap -0.0)
 1892 hp 16473/16473 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@8->mage_fire:1134
 1893 hp 11540/16473 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@3->mage_fire:1134
      1893.2 hit   4933 阵亡的战士#557 melee TARGETED
 1894 hp 11540/16473 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@3->mage_fire:1134
 1895 hp   145/16473 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@3->mage_fire:1134, 阵亡的战士#558@5->mage_fire:1134, 阵亡的战士#559@5->mage_fire:1134, 阵亡的战士#560@6->mage_fire:1134
      1895.6 hit   4566 阵亡的战士#557 melee TARGETED
      1895.8 hit   5031 阵亡的战士#558 melee TARGETED
      1895.8 hit   4946 阵亡的战士#559 melee TARGETED
      1895.9 hit   5392 阵亡的战士#560 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 24868 (100%)
   gap 39.6 yd at 1880 s -> 34.3 at death; closed by the victim +0.0 yd, by the tank +5.3 yd
```

### 3. g1/realm4 1902 s (31:42) shaman_elemental:1135

```
== shaman_elemental:1135 died at 1902.7 s; tank paladin_prot:1131; window 1887.7-1902.7 s
 1887 hp 17239/17239 gap  34.3 | tank did: hand of reckoning
 1888 hp 17239/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0)
 1889 hp 17239/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0)
 1890 hp 17239/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0)
 1891 hp 17239/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0)
 1892 hp 17239/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@8->mage_fire:1134
 1893 hp 17239/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@3->mage_fire:1134
 1894 hp 17239/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@3->mage_fire:1134
 1895 hp 17239/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@3->mage_fire:1134, 阵亡的战士#558@5->mage_fire:1134, 阵亡的战士#559@5->mage_fire:1134, 阵亡的战士#560@6->mage_fire:1134
 1896 hp 13934/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@3->shaman_elemental:1135, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135, 阵亡的战士#557@5->rogue_assassination:1133
      1896.1 hit      0 阵亡的战士#558 Arcing Slice CAST(on him; meleeing mage_fire:1134)
      1896.3 hit   3305 阵亡的战士#560 Arcing Slice CAST(on him; meleeing mage_fire:1134)
 1897 hp  6989/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@3->shaman_elemental:1135, 阵亡的战士#557@3->shaman_elemental:1135, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135
      1897.8 hit   3244 阵亡的战士#558 melee TARGETED
      1897.8 hit   3701 阵亡的战士#559 melee TARGETED
      1897.9 hit   3164 阵亡的战士#560 melee TARGETED
      1898.0 hit      0 阵亡的战士#557 melee TARGETED
 1898 hp  5760/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@3->shaman_elemental:1135, 阵亡的战士#557@3->shaman_elemental:1135, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135
 1899 hp  2634/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@3->shaman_elemental:1135, 阵亡的战士#557@3->shaman_elemental:1135, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135
      1899.8 hit   4284 阵亡的战士#558 melee TARGETED
      1899.8 hit   3413 阵亡的战士#559 melee TARGETED
 1900 hp  9056/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@0->priest_disc:1132, 阵亡的战士#557@1->priest_disc:1132, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135
 1901 hp  9056/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@0->priest_disc:1132, 阵亡的战士#557@1->priest_disc:1132, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135
      1901.8 hit   3822 阵亡的战士#559 melee TARGETED
      1901.9 hit   3011 阵亡的战士#560 melee TARGETED
 1902 hp     0/14149 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@0->priest_disc:1132, 阵亡的战士#557@2->priest_disc:1132, 阵亡的战士#560@2->priest_disc:1132, 阵亡的战士#559@2->priest_disc:1132
      1902.7 hit   4464 阵亡的战士#559 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 melee 24639 (76%); TARGETED 阵亡的战士 Arcing Slice 4464 (14%); CAST 阵亡的战士 Arcing Slice 3305 (10%)
   gap 34.3 yd at 1887 s -> 34.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 4. g1/realm4 1903 s (31:43) priest_disc:1132

```
== priest_disc:1132 died at 1903.8 s; tank paladin_prot:1131; window 1888.8-1903.8 s
 1888 hp 15415/17050 gap  35.1
 1889 hp 15415/17050 gap  35.1 moved v 0.0 t 0.0 (gap -0.0)
 1890 hp 15415/17050 gap  32.4 moved v 2.7 t 0.0 (gap -2.7)
 1891 hp 15415/17050 gap  32.4 moved v 0.0 t 0.0 (gap -0.0)
 1892 hp 15415/17050 gap  32.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@6->mage_fire:1134
 1893 hp 15415/17050 gap  32.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@1->mage_fire:1134
 1894 hp 15415/17050 gap  32.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@1->mage_fire:1134
 1895 hp 15415/17050 gap  33.0 moved v 0.6 t 0.0 (gap +0.6) | near: 阵亡的战士#557@2->mage_fire:1134, 阵亡的战士#558@3->mage_fire:1134, 阵亡的战士#559@4->mage_fire:1134, 阵亡的战士#560@4->mage_fire:1134
 1896 hp 15415/17050 gap  37.3 moved v 4.4 t 0.0 (gap +4.3) | near: 阵亡的战士#558@6->shaman_elemental:1135, 阵亡的战士#560@6->shaman_elemental:1135, 阵亡的战士#559@6->shaman_elemental:1135, 阵亡的战士#557@8->rogue_assassination:1133
 1897 hp 15415/17050 gap  37.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@6->shaman_elemental:1135, 阵亡的战士#557@6->shaman_elemental:1135, 阵亡的战士#560@6->shaman_elemental:1135, 阵亡的战士#559@6->shaman_elemental:1135
 1898 hp 15415/17050 gap  37.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@6->shaman_elemental:1135, 阵亡的战士#559@6->shaman_elemental:1135, 阵亡的战士#557@6->shaman_elemental:1135, 阵亡的战士#558@6->shaman_elemental:1135
 1899 hp 15415/17050 gap  37.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@6->shaman_elemental:1135, 阵亡的战士#559@6->shaman_elemental:1135, 阵亡的战士#557@6->shaman_elemental:1135, 阵亡的战士#558@6->shaman_elemental:1135
 1900 hp 17050/17050 gap  37.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@3->priest_disc:1132, 阵亡的战士#558@3->priest_disc:1132, 阵亡的战士#560@6->shaman_elemental:1135, 阵亡的战士#559@6->shaman_elemental:1135
 1901 hp 17050/17050 gap  37.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@3->priest_disc:1132, 阵亡的战士#558@3->priest_disc:1132, 阵亡的战士#560@6->shaman_elemental:1135, 阵亡的战士#559@6->shaman_elemental:1135
      1901.8 hit      0 阵亡的战士#558 melee TARGETED
 1902 hp 17050/17050 gap  37.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@3->priest_disc:1132, 阵亡的战士#558@3->priest_disc:1132, 阵亡的战士#559@5->priest_disc:1132, 阵亡的战士#560@5->priest_disc:1132
      1902.7 hit   1540 阵亡的战士#557 melee TARGETED
 1903 hp   999/17050 gap  37.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@3->priest_disc:1132, 阵亡的战士#558@3->priest_disc:1132, 阵亡的战士#560@3->priest_disc:1132, 阵亡的战士#557@3->priest_disc:1132
      1903.1 hit   7239 阵亡的战士#557 Arcing Slice TARGETED
      1903.2 hit   6781 阵亡的战士#558 Arcing Slice TARGETED
      1903.8 hit   5066 阵亡的战士#558 melee TARGETED
      1903.8 hit   4290 阵亡的战士#559 melee TARGETED
   damage in window: TARGETED 阵亡的战士 Arcing Slice 14020 (56%); TARGETED 阵亡的战士 melee 10896 (44%)
   gap 37.3 yd at 1896 s -> 37.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 5. g1/realm4 1909 s (31:49) shaman_elemental:1135

```
== shaman_elemental:1135 died at 1909.9 s; tank paladin_prot:1131; window 1894.9-1909.9 s
 1894 hp 17239/17239 gap  34.3 | near: 阵亡的战士#557@3->mage_fire:1134
 1895 hp 17239/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@3->mage_fire:1134, 阵亡的战士#558@5->mage_fire:1134, 阵亡的战士#559@5->mage_fire:1134, 阵亡的战士#560@6->mage_fire:1134
 1896 hp 13934/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@3->shaman_elemental:1135, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135, 阵亡的战士#557@5->rogue_assassination:1133
      1896.1 hit      0 阵亡的战士#558 Arcing Slice CAST(on him; meleeing mage_fire:1134)
      1896.3 hit   3305 阵亡的战士#560 Arcing Slice CAST(on him; meleeing mage_fire:1134)
 1897 hp  6989/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@3->shaman_elemental:1135, 阵亡的战士#557@3->shaman_elemental:1135, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135
      1897.8 hit   3244 阵亡的战士#558 melee TARGETED
      1897.8 hit   3701 阵亡的战士#559 melee TARGETED
      1897.9 hit   3164 阵亡的战士#560 melee TARGETED
      1898.0 hit      0 阵亡的战士#557 melee TARGETED
 1898 hp  5760/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@3->shaman_elemental:1135, 阵亡的战士#557@3->shaman_elemental:1135, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135
 1899 hp  2634/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@3->shaman_elemental:1135, 阵亡的战士#557@3->shaman_elemental:1135, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135
      1899.8 hit   4284 阵亡的战士#558 melee TARGETED
      1899.8 hit   3413 阵亡的战士#559 melee TARGETED
 1900 hp  9056/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@0->priest_disc:1132, 阵亡的战士#557@1->priest_disc:1132, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135
 1901 hp  9056/17239 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@0->priest_disc:1132, 阵亡的战士#557@1->priest_disc:1132, 阵亡的战士#559@3->shaman_elemental:1135, 阵亡的战士#560@3->shaman_elemental:1135
      1901.8 hit   3822 阵亡的战士#559 melee TARGETED
      1901.9 hit   3011 阵亡的战士#560 melee TARGETED
 1902 hp     0/14149 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@0->priest_disc:1132, 阵亡的战士#557@2->priest_disc:1132, 阵亡的战士#560@2->priest_disc:1132, 阵亡的战士#559@2->priest_disc:1132
      1902.7 hit   4464 阵亡的战士#559 Arcing Slice TARGETED
 1903 hp     0/14149 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@0->priest_disc:1132, 阵亡的战士#560@0->priest_disc:1132, 阵亡的战士#559@1->priest_disc:1132, 阵亡的战士#557@2->priest_disc:1132
 1904 hp  2870/14149 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@1->rogue_assassination:1133, 阵亡的战士#560@1->rogue_assassination:1133, 阵亡的战士#559@1->rogue_assassination:1133, 阵亡的战士#557@1->rogue_assassination:1133
 1905 hp  2870/14149 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@1->rogue_assassination:1133, 阵亡的战士#560@1->rogue_assassination:1133, 阵亡的战士#559@1->rogue_assassination:1133, 阵亡的战士#557@1->rogue_assassination:1133
 1906 hp  2870/14149 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->rogue_assassination:1133, 阵亡的战士#557@1->rogue_assassination:1133, 阵亡的战士#560@1->shaman_elemental:1135, 阵亡的战士#558@2->rogue_assassination:1133
 1907 hp  2870/14149 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->rogue_assassination:1133, 阵亡的战士#557@1->rogue_assassination:1133, 阵亡的战士#558@2->rogue_assassination:1133, 阵亡的战士#560@2->shaman_elemental:1135
      1907.9 hit   2732 阵亡的战士#560 melee TARGETED
 1908 hp  4225/14149 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->rogue_assassination:1133, 阵亡的战士#557@1->rogue_assassination:1133, 阵亡的战士#558@2->rogue_assassination:1133, 阵亡的战士#560@2->shaman_elemental:1135
 1909 hp  4225/14149 gap  34.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@1->rogue_assassination:1133, 阵亡的战士#557@1->rogue_assassination:1133, 阵亡的战士#558@2->rogue_assassination:1133, 阵亡的战士#560@2->shaman_elemental:1135
      1909.9 hit   6730 阵亡的战士#560 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 34101 (81%); TARGETED 阵亡的战士 Arcing Slice 4464 (11%); CAST 阵亡的战士 Arcing Slice 3305 (8%)
   gap 34.3 yd at 1894 s -> 34.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 6. g1/realm4 1910 s (31:50) rogue_assassination:1133

```
== rogue_assassination:1133 died at 1910.4 s; tank paladin_prot:1131; window 1895.4-1910.4 s
 1895 hp 18524/18524 gap  24.5 | near: 阵亡的战士#560@4->mage_fire:1134, 阵亡的战士#559@5->mage_fire:1134, 阵亡的战士#558@5->mage_fire:1134, 阵亡的战士#557@7->mage_fire:1134
 1896 hp 18524/18524 gap  29.1 moved v 4.6 t 0.0 (gap +4.6) | near: 阵亡的战士#557@0->rogue_assassination:1133, 阵亡的战士#560@2->shaman_elemental:1135, 阵亡的战士#559@2->shaman_elemental:1135, 阵亡的战士#558@2->shaman_elemental:1135
 1897 hp 18524/18524 gap  29.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@2->shaman_elemental:1135, 阵亡的战士#559@2->shaman_elemental:1135, 阵亡的战士#557@2->shaman_elemental:1135, 阵亡的战士#558@3->shaman_elemental:1135
 1898 hp 18524/18524 gap  29.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@2->shaman_elemental:1135, 阵亡的战士#559@2->shaman_elemental:1135, 阵亡的战士#558@3->shaman_elemental:1135, 阵亡的战士#557@3->shaman_elemental:1135
 1899 hp 18524/18524 gap  29.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@2->shaman_elemental:1135, 阵亡的战士#559@2->shaman_elemental:1135, 阵亡的战士#558@3->shaman_elemental:1135, 阵亡的战士#557@3->shaman_elemental:1135
 1900 hp 18524/18524 gap  29.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@2->shaman_elemental:1135, 阵亡的战士#559@2->shaman_elemental:1135, 阵亡的战士#558@6->priest_disc:1132, 阵亡的战士#557@6->priest_disc:1132
 1901 hp 18524/18524 gap  29.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@2->shaman_elemental:1135, 阵亡的战士#559@2->shaman_elemental:1135, 阵亡的战士#558@6->priest_disc:1132, 阵亡的战士#557@6->priest_disc:1132
 1902 hp 18524/18524 gap  29.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#559@3->priest_disc:1132, 阵亡的战士#560@4->priest_disc:1132, 阵亡的战士#558@6->priest_disc:1132, 阵亡的战士#557@7->priest_disc:1132
 1903 hp 18524/18524 gap  30.8 moved v 1.7 t 0.0 (gap +1.7) | near: 阵亡的战士#559@4->priest_disc:1132, 阵亡的战士#558@4->priest_disc:1132, 阵亡的战士#560@4->priest_disc:1132, 阵亡的战士#557@6->priest_disc:1132
      1903.9 hit   4697 阵亡的战士#560 melee TARGETED
 1904 hp  5161/18524 gap  30.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@3->rogue_assassination:1133, 阵亡的战士#560@3->rogue_assassination:1133, 阵亡的战士#557@3->rogue_assassination:1133, 阵亡的战士#559@3->rogue_assassination:1133
      1904.1 hit   7818 阵亡的战士#560 Arcing Slice CAST(on him; meleeing priest_disc:1132)
      1904.7 hit   4935 阵亡的战士#557 melee TARGETED
 1905 hp  5161/18524 gap  30.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#558@3->rogue_assassination:1133, 阵亡的战士#560@3->rogue_assassination:1133, 阵亡的战士#557@3->rogue_assassination:1133, 阵亡的战士#559@3->rogue_assassination:1133
 1906 hp  5161/18524 gap  30.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@2->shaman_elemental:1135, 阵亡的战士#557@3->rogue_assassination:1133, 阵亡的战士#559@3->rogue_assassination:1133, 阵亡的战士#558@3->rogue_assassination:1133
 1907 hp   115/18524 gap  30.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@1->shaman_elemental:1135, 阵亡的战士#557@3->rogue_assassination:1133, 阵亡的战士#559@3->rogue_assassination:1133, 阵亡的战士#558@3->rogue_assassination:1133
      1907.8 hit   5046 阵亡的战士#558 melee TARGETED
 1908 hp   115/18524 gap  30.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@1->shaman_elemental:1135, 阵亡的战士#557@3->rogue_assassination:1133, 阵亡的战士#559@3->rogue_assassination:1133, 阵亡的战士#558@3->rogue_assassination:1133
 1909 hp   115/18524 gap  30.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@1->shaman_elemental:1135, 阵亡的战士#557@3->rogue_assassination:1133, 阵亡的战士#559@3->rogue_assassination:1133, 阵亡的战士#558@3->rogue_assassination:1133
 1910 hp   115/18524 gap  30.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#560@1->shaman_elemental:1135, 阵亡的战士#557@3->rogue_assassination:1133, 阵亡的战士#559@3->rogue_assassination:1133, 阵亡的战士#558@3->rogue_assassination:1133
      1910.4 hit   8174 阵亡的战士#557 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 melee 14678 (48%); TARGETED 阵亡的战士 Arcing Slice 8174 (27%); CAST 阵亡的战士 Arcing Slice 7818 (25%)
   gap 30.8 yd at 1903 s -> 30.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```
