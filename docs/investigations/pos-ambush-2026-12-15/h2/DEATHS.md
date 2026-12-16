# 死亡表：docs/investigations/pos-ambush-2026-12-15/h2

8 场，5 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h2/realm6 | 2164 s (36:04) | priest_disc:1132 | summoned 1040 second ambush, upper (29 yd) | damage in window: CAST 怒骨冰骸 Frostbolt 19622 (100%)<br>gap 34.0 yd at 2149 s -> 3.6 at death; closed by the victim +33.9 yd, by the tank -3.6 yd | replay/h2-realm6.html#t=2161 (数据目录截图 `replay/h2-realm6-2161.png`) | 开拉后补暗抗，两只未建仇恨的冰骸同时转牧师，渐隐时已在读条 | I 延后与召唤冰骸交战期间的非战斗增益 |
| 2 | h2/realm6 | 2178 s (36:18) | paladin_prot:1131 | summoned 1040 second ambush, upper (8 yd) | damage in window: TARGETED 怒骨冰骸 Frostbolt 13131 (42%); TARGETED 阵亡的战士 melee 9131 (29%); TARGETED 阵亡的战士 Arcing Slice 6719 (21%); CAST 怒骨冰骸 Frostbolt 2511 (8%)<br>gap 0.0 yd at 2163 s -> 0.0 at death; closed by the victim -23.7 yd, by the tank -23.7 yd | replay/h2-realm6.html#t=2175 (数据目录截图 `replay/h2-realm6-2175.png`) | 牧师死后无治疗，坦克在战士包围中倒下 | I 延后与召唤冰骸交战期间的非战斗增益 |
| 3 | h2/realm6 | 2182 s (36:22) | shaman_elemental:1135 | summoned 1040 second ambush, upper (24 yd) | damage in window: TARGETED 阵亡的战士 melee 18619 (100%)<br>gap 19.5 yd at 2179 s -> 12.8 at death; closed by the victim +6.8 yd, by the tank +0.0 yd | replay/h2-realm6.html#t=2179 (数据目录截图 `replay/h2-realm6-2179.png`) | 前排倒下，萨满受战士攻击 | I 延后与召唤冰骸交战期间的非战斗增益 |
| 4 | h2/realm6 | 2188 s (36:28) | rogue_assassination:1133 | summoned 1040 second ambush, upper (8 yd) | damage in window: TARGETED 阵亡的战士 melee 8923 (45%); TARGETED 阵亡的战士 Arcing Slice 6381 (32%); TARGETED 怒骨冰骸 melee 4474 (23%)<br>gap 28.9 yd at 2173 s -> 13.2 at death; closed by the victim -1.1 yd, by the tank +16.2 yd | replay/h2-realm6.html#t=2185 (数据目录截图 `replay/h2-realm6-2185.png`) | 战士与冰骸追到盗贼 | I 延后与召唤冰骸交战期间的非战斗增益 |
| 5 | h2/realm6 | 2195 s (36:35) | mage_fire:1134 | summoned 1040 second ambush, upper (18 yd) | damage in window: TARGETED 阵亡的战士 melee 22963 (100%)<br>gap 19.6 yd at 2180 s -> 11.1 at death; closed by the victim +8.4 yd, by the tank +0.0 yd | replay/h2-realm6.html#t=2192 (数据目录截图 `replay/h2-realm6-2192.png`) | 法师最后被战士近战击杀 | I 延后与召唤冰骸交战期间的非战斗增益 |

## 逐次倒推

### 1. h2/realm6 2164 s (36:04) priest_disc:1132

```
== priest_disc:1132 died at 2164.8 s; tank paladin_prot:1131; window 2149.8-2164.8 s
 2149 hp 17050/17050 gap  34.0 | tank did: dungeon run advance
 2150 hp 17050/17050 gap  26.9 moved v 7.5 t 0.0 (gap -7.1)
 2151 hp 17050/17050 gap  20.3 moved v 7.1 t 0.0 (gap -6.5)
 2152 hp 17050/17050 gap  19.0 moved v 1.6 t 0.0 (gap -1.4)
 2153 hp 17050/17050 gap  12.7 moved v 6.2 t 0.0 (gap -6.2)
 2154 hp 17050/17050 gap   5.4 moved v 7.4 t 0.0 (gap -7.4)
 2155 hp 17050/17050 gap   0.0 moved v 5.4 t 0.0 (gap -5.3) | tank did: drop target
 2156 hp 17050/17050 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: pull start
 2157 hp 17050/17050 gap   1.0 moved v 0.0 t 1.0 (gap +0.9)
 2158 hp 17050/17050 gap   1.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: reach pull
 2159 hp 17050/17050 gap   1.0 moved v 0.0 t 0.0 (gap -0.0)
 2160 hp 17050/17050 gap   1.0 moved v 0.0 t 0.0 (gap -0.0)
 2161 hp 17050/17050 gap   1.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@6->priest_disc:1132
 2162 hp 17050/17050 gap   1.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@4->paladin_prot:1131
 2163 hp 17050/17050 gap   1.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@4->paladin_prot:1131, 阵亡的战士#502@6->paladin_prot:1131, 阵亡的战士#504@6->paladin_prot:1131, 阵亡的战士#505@7->paladin_prot:1131 | tank did: consecration
 2164 hp     0/13890 gap   3.6 moved v 0.0 t 2.8 (gap +2.7) | near: 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#504@4->paladin_prot:1131, 阵亡的战士#502@4->paladin_prot:1131, 阵亡的战士#503@4->paladin_prot:1131 | tank did: tank face
      2164.1 hit   9929 怒骨冰骸#507 Frostbolt CAST(on him; meleeing shaman_elemental:1135)
      2164.8 hit   9693 怒骨冰骸#506 Frostbolt CAST(on him; meleeing paladin_prot:1131)
   damage in window: CAST 怒骨冰骸 Frostbolt 19622 (100%)
   gap 34.0 yd at 2149 s -> 3.6 at death; closed by the victim +33.9 yd, by the tank -3.6 yd
```

### 2. h2/realm6 2178 s (36:18) paladin_prot:1131

```
== paladin_prot:1131 died at 2178.8 s; tank paladin_prot:1131; window 2163.8-2178.8 s
 2163 hp 19031/26874 gap   0.0 | near: 阵亡的战士#503@3->paladin_prot:1131, 阵亡的战士#502@5->paladin_prot:1131, 阵亡的战士#504@5->paladin_prot:1131, 阵亡的战士#505@6->paladin_prot:1131 | tank did: consecration
      2163.8 hit      0 阵亡的战士#503 melee TARGETED
      2163.9 hit      0 阵亡的战士#502 melee TARGETED
 2164 hp 19031/26874 gap   0.0 moved v 2.8 t 2.8 (gap +5.6) | near: 阵亡的战士#503@1->paladin_prot:1131, 阵亡的战士#505@2->paladin_prot:1131, 阵亡的战士#502@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131 | tank did: tank face
      2164.1 hit      0 阵亡的战士#505 melee TARGETED
 2165 hp 19031/26874 gap   0.0 moved v 0.8 t 0.8 (gap +1.7) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@2->paladin_prot:1131, 阵亡的战士#502@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131
      2165.8 hit     14 阵亡的战士#503 melee TARGETED
      2165.9 hit    737 阵亡的战士#502 melee TARGETED
      2165.9 hit    519 阵亡的战士#504 melee TARGETED
 2166 hp 17761/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@2->paladin_prot:1131, 阵亡的战士#502@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131 | tank did: holy shield
 2167 hp 17761/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@2->paladin_prot:1131, 阵亡的战士#502@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131
      2167.8 hit    728 阵亡的战士#503 melee TARGETED
      2167.9 hit    875 阵亡的战士#504 melee TARGETED
 2168 hp  8431/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@2->paladin_prot:1131, 阵亡的战士#502@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131 | tank did: tank assist
      2168.1 hit    477 阵亡的战士#505 melee TARGETED
      2168.1 hit   7250 怒骨冰骸#506 Frostbolt TARGETED
 2169 hp  8431/26874 gap   0.0 moved v 1.4 t 1.4 (gap +2.7) | near: 阵亡的战士#505@1->paladin_prot:1131, 阵亡的战士#502@1->paladin_prot:1131, 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131
      2170.0 hit    979 阵亡的战士#504 melee TARGETED
 2170 hp 10215/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@1->paladin_prot:1131, 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@2->paladin_prot:1131 | tank did: hand of freedom on party
      2170.0 hit   1003 阵亡的战士#503 melee TARGETED
 2171 hp  5549/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@1->paladin_prot:1131, 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131 | tank did: tank assist
      2171.1 hit   1758 阵亡的战士#504 Arcing Slice TARGETED
      2171.6 hit   2908 怒骨冰骸#506 Frostbolt TARGETED
 2172 hp  5549/26874 gap   0.0 moved v 1.7 t 1.7 (gap +3.3) | near: 阵亡的战士#502@1->paladin_prot:1131, 阵亡的战士#505@1->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131 | tank did: tank face
 2173 hp  5549/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@1->paladin_prot:1131, 阵亡的战士#505@2->paladin_prot:1131, 阵亡的战士#504@3->paladin_prot:1131, 阵亡的战士#503@3->paladin_prot:1131 | tank did: shield of righteousness
 2174 hp  5549/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131, 阵亡的战士#504@3->paladin_prot:1131 | tank did: tank assist
      2174.8 hit    887 阵亡的战士#503 melee TARGETED
 2175 hp  1689/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131, 阵亡的战士#504@3->paladin_prot:1131
      2175.1 hit   2973 怒骨冰骸#506 Frostbolt TARGETED
 2176 hp   718/26874 gap   0.0 moved v 3.7 t 3.7 (gap +7.3) | near: 阵亡的战士#502@3->paladin_prot:1131, 阵亡的战士#503@3->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#504@3->paladin_prot:1131
      2176.1 hit    971 阵亡的战士#505 melee TARGETED
 2177 hp  9263/26874 gap   0.0 moved v 7.8 t 7.8 (gap +15.6) | near: 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#503@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131, 阵亡的战士#504@3->paladin_prot:1131
      2177.2 hit      0 阵亡的战士#503 melee TARGETED
      2178.0 hit    983 阵亡的战士#502 melee TARGETED
      2178.0 hit    958 阵亡的战士#504 melee TARGETED
 2178 hp  1351/26874 gap   0.0 moved v 5.6 t 5.6 (gap +11.3) | near: 阵亡的战士#505@2->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131, 阵亡的战士#502@2->paladin_prot:1131 | tank did: judgement of wisdom
      2178.2 hit   2511 怒骨冰骸#506 Frostbolt CAST(on him; meleeing mage_fire:1134)
      2178.3 hit   1767 阵亡的战士#504 Arcing Slice TARGETED
      2178.7 hit   1693 阵亡的战士#505 Arcing Slice TARGETED
      2178.8 hit   1501 阵亡的战士#502 Arcing Slice TARGETED
   damage in window: TARGETED 怒骨冰骸 Frostbolt 13131 (42%); TARGETED 阵亡的战士 melee 9131 (29%); TARGETED 阵亡的战士 Arcing Slice 6719 (21%); CAST 怒骨冰骸 Frostbolt 2511 (8%)
   gap 0.0 yd at 2163 s -> 0.0 at death; closed by the victim -23.7 yd, by the tank -23.7 yd
```

### 3. h2/realm6 2182 s (36:22) shaman_elemental:1135

```
== shaman_elemental:1135 died at 2182.4 s; tank paladin_prot:1131; window 2167.4-2182.4 s
 2167 hp 17239/17239 gap   2.9 | near: 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131
 2168 hp 17239/17239 gap   2.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131 | tank did: tank assist
 2169 hp 17239/17239 gap   3.8 moved v 0.0 t 1.4 (gap +0.8) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131
 2170 hp 17239/17239 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131 | tank did: hand of freedom on party
 2171 hp 17239/17239 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#504@2->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131 | tank did: tank assist
 2172 hp 17239/17239 gap   3.6 moved v 0.0 t 1.7 (gap -0.1) | near: 阵亡的战士#504@2->paladin_prot:1131, 阵亡的战士#503@2->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131 | tank did: tank face
 2173 hp 17239/17239 gap   3.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#503@3->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131 | tank did: shield of righteousness
 2174 hp 17239/17239 gap   3.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#503@3->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131 | tank did: tank assist
 2175 hp 17239/17239 gap   3.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#504@1->paladin_prot:1131, 阵亡的战士#503@3->paladin_prot:1131, 阵亡的战士#505@3->paladin_prot:1131, 阵亡的战士#502@3->paladin_prot:1131
 2176 hp 17239/17239 gap   7.3 moved v 0.0 t 3.7 (gap +3.6) | near: 阵亡的战士#504@4->paladin_prot:1131, 阵亡的战士#505@4->paladin_prot:1131, 阵亡的战士#503@5->paladin_prot:1131, 阵亡的战士#502@5->paladin_prot:1131
 2177 hp 17239/17239 gap  13.9 moved v 1.1 t 7.8 (gap +6.6)
 2178 hp 17239/17239 gap  19.5 moved v 0.0 t 5.6 (gap +5.6) | tank did: judgement of wisdom
 2179 hp 17239/17239 gap  19.5 moved v 0.0 t 0.0 (gap +0.0) | near: 阵亡的战士#505@10->shaman_elemental:1135, 阵亡的战士#502@10->shaman_elemental:1135, 阵亡的战士#503@10->shaman_elemental:1135, 阵亡的战士#504@10->shaman_elemental:1135
 2180 hp  1286/17239 gap  19.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#502@3->shaman_elemental:1135, 阵亡的战士#503@3->shaman_elemental:1135, 阵亡的战士#504@3->shaman_elemental:1135, 阵亡的战士#505@3->shaman_elemental:1135, Frostbite Invisible Stalker#529@6->0
      2180.4 hit   2982 阵亡的战士#505 melee TARGETED
      2180.4 hit   6382 阵亡的战士#502 melee TARGETED
      2180.4 hit   3415 阵亡的战士#503 melee TARGETED
      2180.4 hit   3174 阵亡的战士#504 melee TARGETED
 2181 hp  1286/17239 gap  17.4 moved v 2.2 t 0.0 (gap -2.2) | near: 阵亡的战士#504@1->shaman_elemental:1135, 阵亡的战士#505@1->shaman_elemental:1135, 阵亡的战士#502@1->shaman_elemental:1135, 阵亡的战士#503@1->shaman_elemental:1135, Frostbite Invisible Stalker#529@8->0
 2182 hp     0/14149 gap  12.8 moved v 4.6 t 0.0 (gap -4.6) | near: 阵亡的战士#504@1->mage_fire:1134, 阵亡的战士#503@1->mage_fire:1134, 阵亡的战士#502@1->mage_fire:1134, 阵亡的战士#505@2->mage_fire:1134
      2182.4 hit   2666 阵亡的战士#505 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 18619 (100%)
   gap 19.5 yd at 2179 s -> 12.8 at death; closed by the victim +6.8 yd, by the tank +0.0 yd
```

### 4. h2/realm6 2188 s (36:28) rogue_assassination:1133

```
== rogue_assassination:1133 died at 2189.0 s; tank paladin_prot:1131; window 2174.0-2189.0 s
 2173 hp 18524/18524 gap  28.9 | near: 怒骨冰骸#507@3->paladin_prot:1131 | tank did: shield of righteousness
 2174 hp 18524/18524 gap  28.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#507@3->paladin_prot:1131 | tank did: tank assist
 2175 hp 18524/18524 gap  28.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#507@3->paladin_prot:1131
 2176 hp 18524/18524 gap  25.2 moved v 1.6 t 3.7 (gap -3.6) | near: 怒骨冰骸#506@8->mage_fire:1134
 2177 hp 18524/18524 gap  18.7 moved v 5.9 t 7.8 (gap -5.9) | near: 怒骨冰骸#506@3->mage_fire:1134
 2178 hp 18524/18524 gap  13.2 moved v 0.0 t 5.6 (gap -5.5) | near: 怒骨冰骸#506@3->mage_fire:1134 | tank did: judgement of wisdom
 2179 hp 18524/18524 gap  13.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#506@3->mage_fire:1134
 2180 hp 18524/18524 gap  13.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#506@3->rogue_assassination:1133
 2181 hp 18524/18524 gap  13.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#506@3->rogue_assassination:1133
 2182 hp 18524/18524 gap  13.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#506@3->rogue_assassination:1133
 2183 hp 18524/18524 gap  13.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#506@3->rogue_assassination:1133
 2184 hp 18524/18524 gap  13.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#506@3->rogue_assassination:1133
      2184.8 hit   4474 怒骨冰骸#506 melee TARGETED
 2185 hp 14050/18524 gap  13.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#506@3->rogue_assassination:1133
 2186 hp  9834/18524 gap  13.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#506@3->rogue_assassination:1133, 阵亡的战士#503@4->rogue_assassination:1133, 阵亡的战士#504@4->rogue_assassination:1133, 阵亡的战士#502@4->rogue_assassination:1133
      2186.7 hit   4216 阵亡的战士#502 melee TARGETED
      2186.8 hit   6381 阵亡的战士#503 Arcing Slice TARGETED
 2187 hp  3453/18524 gap  13.2 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@3->rogue_assassination:1133, 阵亡的战士#504@3->rogue_assassination:1133, 阵亡的战士#502@3->rogue_assassination:1133, 怒骨冰骸#506@3->rogue_assassination:1133
 2188 hp  3453/18524 gap  13.2 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#504@3->rogue_assassination:1133, 阵亡的战士#503@3->rogue_assassination:1133, 阵亡的战士#502@3->rogue_assassination:1133, 怒骨冰骸#506@3->rogue_assassination:1133
      2189.0 hit   4707 阵亡的战士#503 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 8923 (45%); TARGETED 阵亡的战士 Arcing Slice 6381 (32%); TARGETED 怒骨冰骸 melee 4474 (23%)
   gap 28.9 yd at 2173 s -> 13.2 at death; closed by the victim -1.1 yd, by the tank +16.2 yd
```

### 5. h2/realm6 2195 s (36:35) mage_fire:1134

```
== mage_fire:1134 died at 2195.1 s; tank paladin_prot:1131; window 2180.1-2195.1 s
 2180 hp 16473/16473 gap  19.6 | near: 阵亡的战士#502@3->shaman_elemental:1135, 阵亡的战士#503@3->shaman_elemental:1135, 阵亡的战士#504@3->shaman_elemental:1135, 阵亡的战士#505@3->shaman_elemental:1135, Frostbite Invisible Stalker#529@6->0
 2181 hp 16473/16473 gap  12.4 moved v 7.2 t 0.0 (gap -7.2) | near: 阵亡的战士#505@4->shaman_elemental:1135, 阵亡的战士#504@4->shaman_elemental:1135, 阵亡的战士#502@5->shaman_elemental:1135, 阵亡的战士#503@5->shaman_elemental:1135
 2182 hp  6544/16473 gap  11.1 moved v 1.3 t 0.0 (gap -1.3) | near: 阵亡的战士#503@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#502@3->mage_fire:1134, 阵亡的战士#505@3->mage_fire:1134
      2182.4 hit   5604 阵亡的战士#502 melee TARGETED
      2182.4 hit   4325 阵亡的战士#504 melee TARGETED
      2182.8 hit   5851 阵亡的战士#503 melee TARGETED
 2183 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@3->mage_fire:1134, 阵亡的战士#505@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#502@3->mage_fire:1134
 2184 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@3->527, 阵亡的战士#502@4->rogue_assassination:1133, 阵亡的战士#504@4->rogue_assassination:1133, 阵亡的战士#503@4->rogue_assassination:1133
 2185 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@3->527
 2186 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@2->528
 2187 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@2->528
 2188 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@3->526
 2189 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@5->526
 2190 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@4->mage_fire:1134, 阵亡的战士#502@7->mage_fire:1134, 阵亡的战士#504@7->mage_fire:1134, 阵亡的战士#503@8->mage_fire:1134
 2191 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#502@3->mage_fire:1134, 阵亡的战士#503@3->mage_fire:1134
 2192 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#502@3->mage_fire:1134, 阵亡的战士#503@3->mage_fire:1134
 2193 hp   693/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#503@3->mage_fire:1134, 阵亡的战士#505@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#502@3->mage_fire:1134
 2194 hp  1577/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#502@3->mage_fire:1134, 阵亡的战士#503@3->mage_fire:1134
      2194.5 hit   2797 阵亡的战士#505 melee TARGETED
 2195 hp  1577/16473 gap  11.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#505@3->mage_fire:1134, 阵亡的战士#504@3->mage_fire:1134, 阵亡的战士#502@3->mage_fire:1134, 阵亡的战士#503@3->mage_fire:1134
      2195.1 hit   4386 阵亡的战士#502 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 22963 (100%)
   gap 19.6 yd at 2180 s -> 11.1 at death; closed by the victim +8.4 yd, by the tank +0.0 yd
```
