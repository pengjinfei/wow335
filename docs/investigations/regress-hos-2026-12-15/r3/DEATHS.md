# 死亡表：docs/investigations/regress-hos-2026-12-15/r3

8 场，5 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r3/realm5 | 2289 s (38:09) | paladin_prot:1131 | summoned 1040 second ambush, upper (13 yd) | damage in window: TARGETED 阵亡的战士 melee 54036 (66%); TARGETED 阵亡的战士 Arcing Slice 26048 (32%); CAST 怒骨冰骸 Frostbolt 2235 (3%)<br>gap 0.0 yd at 2274 s -> 0.0 at death; closed by the victim -11.7 yd, by the tank -11.7 yd | - | 第二次伏击上层（item 42，along 1040）：4 只阵亡的战士全压坦克，近战+弧形斩，坦克 15 s 内被打死后全队依次倒下；牧师此段对坦克施法 43–53 次（以往 6 场 57–81）。无迷惑/可打断昏迷光环（Spell.dbc 核对），人人为己门不触发；HoS 策略未加载（日志 0 次 wotlk-hos） | 不修（本次 HoS 提交）：与 HoS 改动无关。待查：以往 5 次回归 PoS 第二次伏击 0 死、本次 2/2 崩；候选=牧师治疗变少、魔枢合并 e9344565 的拉怪点等待规则（未在 PoS 回归过） |
| 2 | r3/realm5 | 2297 s (38:17) | priest_disc:1132 | summoned 1040 second ambush, upper (34 yd) | damage in window: TARGETED 阵亡的战士 Arcing Slice 13602 (54%); TARGETED 阵亡的战士 melee 11777 (46%)<br>gap 21.5 yd at 2282 s -> 21.5 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | - | 第二次伏击上层（item 42，along 1040）：4 只阵亡的战士全压坦克，近战+弧形斩，坦克 15 s 内被打死后全队依次倒下；牧师此段对坦克施法 43–53 次（以往 6 场 57–81）。无迷惑/可打断昏迷光环（Spell.dbc 核对），人人为己门不触发；HoS 策略未加载（日志 0 次 wotlk-hos） | 不修（本次 HoS 提交）：与 HoS 改动无关。待查：以往 5 次回归 PoS 第二次伏击 0 死、本次 2/2 崩；候选=牧师治疗变少、魔枢合并 e9344565 的拉怪点等待规则（未在 PoS 回归过） |
| 3 | r3/realm5 | 2299 s (38:19) | shaman_elemental:1135 | summoned 1040 second ambush, upper (26 yd) | damage in window: TARGETED 阵亡的战士 melee 13261 (72%); TARGETED 阵亡的战士 Arcing Slice 5280 (28%)<br>gap 13.1 yd at 2284 s -> 13.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | - | 第二次伏击上层（item 42，along 1040）：4 只阵亡的战士全压坦克，近战+弧形斩，坦克 15 s 内被打死后全队依次倒下；牧师此段对坦克施法 43–53 次（以往 6 场 57–81）。无迷惑/可打断昏迷光环（Spell.dbc 核对），人人为己门不触发；HoS 策略未加载（日志 0 次 wotlk-hos） | 不修（本次 HoS 提交）：与 HoS 改动无关。待查：以往 5 次回归 PoS 第二次伏击 0 死、本次 2/2 崩；候选=牧师治疗变少、魔枢合并 e9344565 的拉怪点等待规则（未在 PoS 回归过） |
| 4 | r3/realm5 | 2303 s (38:23) | rogue_assassination:1133 | summoned 1040 second ambush, upper (25 yd) | damage in window: TARGETED 阵亡的战士 melee 13589 (69%); TARGETED 阵亡的战士 Arcing Slice 6104 (31%)<br>gap 20.0 yd at 2288 s -> 12.4 at death; closed by the victim +7.6 yd, by the tank +0.0 yd | - | 第二次伏击上层（item 42，along 1040）：4 只阵亡的战士全压坦克，近战+弧形斩，坦克 15 s 内被打死后全队依次倒下；牧师此段对坦克施法 43–53 次（以往 6 场 57–81）。无迷惑/可打断昏迷光环（Spell.dbc 核对），人人为己门不触发；HoS 策略未加载（日志 0 次 wotlk-hos） | 不修（本次 HoS 提交）：与 HoS 改动无关。待查：以往 5 次回归 PoS 第二次伏击 0 死、本次 2/2 崩；候选=牧师治疗变少、魔枢合并 e9344565 的拉怪点等待规则（未在 PoS 回归过） |
| 5 | r3/realm5 | 2305 s (38:25) | mage_fire:1134 | summoned 1040 second ambush, upper (26 yd) | damage in window: TARGETED 阵亡的战士 melee 24654 (57%); TARGETED 阵亡的战士 Arcing Slice 18758 (43%)<br>gap 13.4 yd at 2290 s -> 13.4 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | - | 第二次伏击上层（item 42，along 1040）：4 只阵亡的战士全压坦克，近战+弧形斩，坦克 15 s 内被打死后全队依次倒下；牧师此段对坦克施法 43–53 次（以往 6 场 57–81）。无迷惑/可打断昏迷光环（Spell.dbc 核对），人人为己门不触发；HoS 策略未加载（日志 0 次 wotlk-hos） | 不修（本次 HoS 提交）：与 HoS 改动无关。待查：以往 5 次回归 PoS 第二次伏击 0 死、本次 2/2 崩；候选=牧师治疗变少、魔枢合并 e9344565 的拉怪点等待规则（未在 PoS 回归过） |

## 逐次倒推

### 1. r3/realm5 2289 s (38:09) paladin_prot:1131

```
== paladin_prot:1131 died at 2289.5 s; tank paladin_prot:1131; window 2274.5-2289.5 s
 2274 hp 25113/28894 gap   0.0 | near: 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@3->paladin_prot:1131, 阵亡的战士#550@3->paladin_prot:1131, 阵亡的战士#549@3->paladin_prot:1131
      2274.6 hit   1360 阵亡的战士#549 Arcing Slice TARGETED
      2274.7 hit   1576 阵亡的战士#547 Arcing Slice TARGETED
 2275 hp 16214/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@3->paladin_prot:1131, 阵亡的战士#550@3->paladin_prot:1131, 阵亡的战士#549@3->paladin_prot:1131
      2275.1 hit    979 阵亡的战士#548 melee TARGETED
      2275.1 hit   2235 怒骨冰骸#551 Frostbolt CAST(on him; meleeing priest_disc:1132)
      2275.2 hit    812 阵亡的战士#547 melee TARGETED
      2275.2 hit   1001 阵亡的战士#549 melee TARGETED
      2275.4 hit    936 阵亡的战士#550 melee TARGETED
 2276 hp 21015/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@3->paladin_prot:1131, 阵亡的战士#550@3->paladin_prot:1131, 阵亡的战士#549@3->paladin_prot:1131
 2277 hp 20161/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@3->paladin_prot:1131, 阵亡的战士#550@3->paladin_prot:1131, 阵亡的战士#549@3->paladin_prot:1131 | tank did: righteous defense
      2277.1 hit   1465 阵亡的战士#548 melee TARGETED
      2277.2 hit   1770 阵亡的战士#547 melee TARGETED
      2277.2 hit   1474 阵亡的战士#549 melee TARGETED
      2277.4 hit   1476 阵亡的战士#550 melee TARGETED
 2278 hp 20161/28894 gap   0.0 moved v 5.7 t 5.7 (gap +11.4) | near: 阵亡的战士#548@3->paladin_prot:1131, 阵亡的战士#549@3->paladin_prot:1131, 阵亡的战士#547@3->paladin_prot:1131, 阵亡的战士#550@3->paladin_prot:1131 | tank did: hammer of wrath
 2279 hp 17242/28894 gap   0.0 moved v 6.0 t 6.0 (gap +12.1) | near: 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#550@1->paladin_prot:1131, 阵亡的战士#548@1->paladin_prot:1131, 阵亡的战士#547@2->paladin_prot:1131 | tank did: drop target
      2279.1 hit   1308 阵亡的战士#548 melee TARGETED
      2279.2 hit   1611 阵亡的战士#549 melee TARGETED
 2280 hp 22515/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#547@1->paladin_prot:1131, 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#550@1->paladin_prot:1131, 阵亡的战士#548@1->paladin_prot:1131 | tank did: tank assist
 2281 hp 12610/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@1->paladin_prot:1131, 阵亡的战士#550@1->paladin_prot:1131, 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#547@2->paladin_prot:1131
      2281.1 hit   3399 阵亡的战士#548 melee TARGETED
      2281.3 hit   2507 阵亡的战士#547 melee TARGETED
      2281.3 hit   3108 阵亡的战士#549 melee TARGETED
      2281.3 hit   4521 阵亡的战士#548 Arcing Slice TARGETED
      2281.4 hit   2409 阵亡的战士#550 melee TARGETED
      2281.9 hit   1863 阵亡的战士#549 Arcing Slice TARGETED
 2282 hp  7124/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@2->paladin_prot:1131, 阵亡的战士#550@2->paladin_prot:1131
      2282.2 hit   3513 阵亡的战士#550 Arcing Slice TARGETED
      2282.2 hit   2924 阵亡的战士#547 Arcing Slice TARGETED
 2283 hp  2554/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@2->paladin_prot:1131, 阵亡的战士#550@2->paladin_prot:1131
      2283.1 hit   1946 阵亡的战士#548 melee TARGETED
      2283.3 hit   1936 阵亡的战士#547 melee TARGETED
      2283.3 hit   2319 阵亡的战士#549 melee TARGETED
      2283.4 hit      0 阵亡的战士#550 melee TARGETED
 2284 hp 16398/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@2->paladin_prot:1131, 阵亡的战士#550@2->paladin_prot:1131
 2285 hp 14514/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@2->paladin_prot:1131, 阵亡的战士#550@2->paladin_prot:1131
      2285.1 hit   2485 阵亡的战士#548 melee TARGETED
      2285.3 hit   2466 阵亡的战士#547 melee TARGETED
      2285.3 hit   2978 阵亡的战士#549 melee TARGETED
      2285.4 hit      0 阵亡的战士#550 melee TARGETED
 2286 hp 14514/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@2->paladin_prot:1131, 阵亡的战士#550@2->paladin_prot:1131
 2287 hp 14266/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@2->paladin_prot:1131, 阵亡的战士#550@2->paladin_prot:1131
      2287.1 hit      0 阵亡的战士#548 melee TARGETED
      2287.3 hit   1795 阵亡的战士#547 melee TARGETED
      2287.3 hit   2153 阵亡的战士#549 melee TARGETED
      2287.4 hit   2707 阵亡的战士#550 melee TARGETED
 2288 hp 15032/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@2->paladin_prot:1131, 阵亡的战士#550@2->paladin_prot:1131
      2288.8 hit   4249 阵亡的战士#548 Arcing Slice TARGETED
 2289 hp  1096/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->paladin_prot:1131, 阵亡的战士#547@2->paladin_prot:1131, 阵亡的战士#548@2->paladin_prot:1131, 阵亡的战士#550@2->paladin_prot:1131
      2289.1 hit   2678 阵亡的战士#548 melee TARGETED
      2289.2 hit   3433 阵亡的战士#549 Arcing Slice TARGETED
      2289.3 hit   2271 阵亡的战士#547 melee TARGETED
      2289.3 hit   2255 阵亡的战士#549 melee TARGETED
      2289.3 hit   2609 阵亡的战士#550 Arcing Slice TARGETED
      2289.5 hit   1792 阵亡的战士#550 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 54036 (66%); TARGETED 阵亡的战士 Arcing Slice 26048 (32%); CAST 怒骨冰骸 Frostbolt 2235 (3%)
   gap 0.0 yd at 2274 s -> 0.0 at death; closed by the victim -11.7 yd, by the tank -11.7 yd
```

### 2. r3/realm5 2297 s (38:17) priest_disc:1132

```
== priest_disc:1132 died at 2297.3 s; tank paladin_prot:1131; window 2282.3-2297.3 s
 2282 hp 13718/17050 gap  21.5
 2283 hp 13718/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0)
 2284 hp 15099/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0)
 2285 hp 15099/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0)
 2286 hp 15099/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0)
 2287 hp 16480/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0)
 2288 hp 16480/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0)
 2289 hp 16480/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0)
 2290 hp 17050/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0)
 2291 hp 17050/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0)
 2292 hp 17050/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@10->mage_fire:1134
 2293 hp 17050/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@10->mage_fire:1134
 2294 hp 17050/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@10->mage_fire:1134
 2295 hp 17050/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@8->priest_disc:1132, 阵亡的战士#550@10->priest_disc:1132, 阵亡的战士#549@10->priest_disc:1132, 阵亡的战士#547@10->priest_disc:1132
      2295.9 hit   5960 阵亡的战士#548 Arcing Slice TARGETED
 2296 hp  7543/17050 gap  21.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@3->priest_disc:1132, 阵亡的战士#550@3->priest_disc:1132, 阵亡的战士#548@3->priest_disc:1132, 阵亡的战士#547@6->priest_disc:1132
      2296.1 hit   4037 阵亡的战士#550 melee TARGETED
      2296.1 hit   4039 阵亡的战士#549 melee TARGETED
      2296.8 hit      0 阵亡的战士#549 Arcing Slice TARGETED
 2297 hp     0/13890 gap  21.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#547@3->shaman_elemental:1135, 阵亡的战士#549@4->shaman_elemental:1135, 阵亡的战士#548@4->shaman_elemental:1135, 阵亡的战士#550@4->shaman_elemental:1135
      2297.2 hit   3701 阵亡的战士#548 melee TARGETED
      2297.3 hit   7642 阵亡的战士#550 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 Arcing Slice 13602 (54%); TARGETED 阵亡的战士 melee 11777 (46%)
   gap 21.5 yd at 2282 s -> 21.5 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 3. r3/realm5 2299 s (38:19) shaman_elemental:1135

```
== shaman_elemental:1135 died at 2299.2 s; tank paladin_prot:1131; window 2284.2-2299.2 s
 2284 hp 17239/17239 gap  13.1
 2285 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0)
 2286 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0)
 2287 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0)
 2288 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0)
 2289 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0)
 2290 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@4->mage_fire:1134, 阵亡的战士#550@5->mage_fire:1134, 阵亡的战士#548@6->mage_fire:1134, 阵亡的战士#547@8->mage_fire:1134
 2291 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@2->mage_fire:1134, 阵亡的战士#550@3->mage_fire:1134, 阵亡的战士#549@3->mage_fire:1134, 阵亡的战士#547@5->mage_fire:1134
 2292 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@2->mage_fire:1134, 阵亡的战士#550@3->mage_fire:1134, 阵亡的战士#549@3->mage_fire:1134, 阵亡的战士#547@3->mage_fire:1134
 2293 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@2->mage_fire:1134, 阵亡的战士#550@3->mage_fire:1134, 阵亡的战士#547@3->mage_fire:1134, 阵亡的战士#549@3->mage_fire:1134
 2294 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@2->mage_fire:1134, 阵亡的战士#550@3->mage_fire:1134, 阵亡的战士#547@3->mage_fire:1134, 阵亡的战士#549@3->mage_fire:1134
 2295 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#550@1->priest_disc:1132, 阵亡的战士#547@1->priest_disc:1132, 阵亡的战士#548@1->priest_disc:1132, 阵亡的战士#549@2->priest_disc:1132
 2296 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#547@3->priest_disc:1132, 阵亡的战士#550@6->priest_disc:1132, 阵亡的战士#548@6->priest_disc:1132, 阵亡的战士#549@6->priest_disc:1132
 2297 hp 17239/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#550@4->shaman_elemental:1135, 阵亡的战士#548@4->shaman_elemental:1135, 阵亡的战士#549@5->shaman_elemental:1135, 阵亡的战士#547@5->shaman_elemental:1135
      2297.9 hit   5280 阵亡的战士#547 Arcing Slice TARGETED
 2298 hp  5041/17239 gap  13.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@3->shaman_elemental:1135, 阵亡的战士#547@3->shaman_elemental:1135, 阵亡的战士#550@3->shaman_elemental:1135, 阵亡的战士#549@3->shaman_elemental:1135
      2298.1 hit   3400 阵亡的战士#550 melee TARGETED
      2298.1 hit   3518 阵亡的战士#549 melee TARGETED
      2298.8 hit   2785 阵亡的战士#547 melee TARGETED
 2299 hp     0/14149 gap  13.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->rogue_assassination:1133, 阵亡的战士#547@1->rogue_assassination:1133, 阵亡的战士#548@1->rogue_assassination:1133, 阵亡的战士#550@1->rogue_assassination:1133
      2299.2 hit   3558 阵亡的战士#548 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 13261 (72%); TARGETED 阵亡的战士 Arcing Slice 5280 (28%)
   gap 13.1 yd at 2284 s -> 13.1 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 4. r3/realm5 2303 s (38:23) rogue_assassination:1133

```
== rogue_assassination:1133 died at 2303.5 s; tank paladin_prot:1131; window 2288.5-2303.5 s
 2288 hp 18524/18524 gap  20.0 | near: 怒骨冰骸#551@3->paladin_prot:1131
 2289 hp 18524/18524 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#551@3->paladin_prot:1131
 2290 hp 18524/18524 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#551@3->shaman_elemental:1135
 2291 hp 18524/18524 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#551@3->mage_fire:1134
 2292 hp 18524/18524 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#551@3->shaman_elemental:1135
 2293 hp 18524/18524 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#551@3->rogue_assassination:1133
 2294 hp 18524/18524 gap  20.0 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#551@3->rogue_assassination:1133
 2295 hp 18524/18524 gap  17.1 moved v 2.9 t 0.0 (gap -2.9)
 2296 hp 18524/18524 gap   9.2 moved v 8.0 t 0.0 (gap -7.9)
 2297 hp 18524/18524 gap   2.2 moved v 8.0 t 0.0 (gap -6.9)
 2298 hp 18524/18524 gap   7.1 moved v 7.8 t 0.0 (gap +4.8) | near: 阵亡的战士#550@8->shaman_elemental:1135, 阵亡的战士#548@9->shaman_elemental:1135, 阵亡的战士#547@9->shaman_elemental:1135, 阵亡的战士#549@9->shaman_elemental:1135
 2299 hp 18524/18524 gap  11.7 moved v 4.7 t 0.0 (gap +4.6) | near: 阵亡的战士#549@2->rogue_assassination:1133, 阵亡的战士#550@2->rogue_assassination:1133, 阵亡的战士#548@2->rogue_assassination:1133, 阵亡的战士#547@2->rogue_assassination:1133
 2300 hp 18524/18524 gap  12.4 moved v 0.7 t 0.0 (gap +0.7) | near: 阵亡的战士#549@1->rogue_assassination:1133, 阵亡的战士#550@1->rogue_assassination:1133, 阵亡的战士#547@1->rogue_assassination:1133, 阵亡的战士#548@1->rogue_assassination:1133
 2301 hp 13384/18524 gap  12.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->rogue_assassination:1133, 阵亡的战士#550@1->rogue_assassination:1133, 阵亡的战士#547@1->rogue_assassination:1133, 阵亡的战士#548@1->rogue_assassination:1133
      2301.2 hit   5140 阵亡的战士#548 melee TARGETED
 2302 hp  9089/18524 gap  12.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#550@1->rogue_assassination:1133, 阵亡的战士#548@2->rogue_assassination:1133, 阵亡的战士#549@2->rogue_assassination:1133, 阵亡的战士#547@3->rogue_assassination:1133
      2302.1 hit   4295 阵亡的战士#549 melee TARGETED
 2303 hp  4935/18524 gap  12.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@2->rogue_assassination:1133, 阵亡的战士#549@2->rogue_assassination:1133, 阵亡的战士#547@3->rogue_assassination:1133, 阵亡的战士#550@3->rogue_assassination:1133
      2303.2 hit   4154 阵亡的战士#548 melee TARGETED
      2303.5 hit   6104 阵亡的战士#548 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 melee 13589 (69%); TARGETED 阵亡的战士 Arcing Slice 6104 (31%)
   gap 20.0 yd at 2288 s -> 12.4 at death; closed by the victim +7.6 yd, by the tank +0.0 yd
```

### 5. r3/realm5 2305 s (38:25) mage_fire:1134

```
== mage_fire:1134 died at 2305.1 s; tank paladin_prot:1131; window 2290.1-2305.1 s
 2290 hp 11997/16473 gap  13.4 | near: 阵亡的战士#549@4->mage_fire:1134, 阵亡的战士#550@5->mage_fire:1134, 阵亡的战士#548@7->mage_fire:1134, 阵亡的战士#547@9->mage_fire:1134
 2291 hp  8982/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@3->mage_fire:1134, 阵亡的战士#549@3->mage_fire:1134, 阵亡的战士#550@3->mage_fire:1134, 阵亡的战士#547@5->mage_fire:1134
      2291.1 hit   4305 阵亡的战士#548 melee TARGETED
      2291.5 hit      0 阵亡的战士#550 melee TARGETED
 2292 hp  8982/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#547@3->mage_fire:1134, 阵亡的战士#549@3->mage_fire:1134, 阵亡的战士#548@3->mage_fire:1134, 阵亡的战士#550@3->mage_fire:1134
 2293 hp  4927/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#547@3->mage_fire:1134, 阵亡的战士#549@3->mage_fire:1134, 阵亡的战士#548@3->mage_fire:1134, 阵亡的战士#550@3->mage_fire:1134
      2293.1 hit   3618 阵亡的战士#548 melee TARGETED
      2293.3 hit   5132 阵亡的战士#549 melee TARGETED
      2293.4 hit   2855 阵亡的战士#547 melee TARGETED
      2293.5 hit   4845 阵亡的战士#550 melee TARGETED
 2294 hp    82/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#547@3->mage_fire:1134, 阵亡的战士#549@3->mage_fire:1134, 阵亡的战士#548@3->mage_fire:1134, 阵亡的战士#550@3->mage_fire:1134
 2295 hp  4155/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@1->priest_disc:1132, 阵亡的战士#550@1->priest_disc:1132, 阵亡的战士#547@2->priest_disc:1132, 阵亡的战士#548@2->priest_disc:1132
 2296 hp 13719/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#547@3->priest_disc:1132, 阵亡的战士#549@6->priest_disc:1132, 阵亡的战士#550@6->priest_disc:1132, 阵亡的战士#548@6->priest_disc:1132
 2297 hp 13719/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#549@4->shaman_elemental:1135, 阵亡的战士#550@5->shaman_elemental:1135, 阵亡的战士#548@5->shaman_elemental:1135, 阵亡的战士#547@5->shaman_elemental:1135
 2298 hp 13719/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@3->shaman_elemental:1135, 阵亡的战士#549@3->shaman_elemental:1135, 阵亡的战士#547@3->shaman_elemental:1135, 阵亡的战士#550@4->shaman_elemental:1135
 2299 hp 15224/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@0->rogue_assassination:1133, 阵亡的战士#547@1->rogue_assassination:1133, 阵亡的战士#549@2->rogue_assassination:1133, 阵亡的战士#550@2->rogue_assassination:1133
 2300 hp 15224/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@0->rogue_assassination:1133, 阵亡的战士#547@1->rogue_assassination:1133, 阵亡的战士#549@2->rogue_assassination:1133, 阵亡的战士#550@2->rogue_assassination:1133
 2301 hp 15224/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@0->rogue_assassination:1133, 阵亡的战士#547@1->rogue_assassination:1133, 阵亡的战士#549@2->rogue_assassination:1133, 阵亡的战士#550@2->rogue_assassination:1133
 2302 hp 16473/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@1->rogue_assassination:1133, 阵亡的战士#547@2->rogue_assassination:1133, 阵亡的战士#550@2->rogue_assassination:1133, 阵亡的战士#549@3->rogue_assassination:1133
 2303 hp 16473/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@1->rogue_assassination:1133, 阵亡的战士#547@2->rogue_assassination:1133, 阵亡的战士#549@3->rogue_assassination:1133, 阵亡的战士#550@3->rogue_assassination:1133
 2304 hp 16473/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@1->shaman_elemental:1135, 阵亡的战士#550@1->mage_fire:1134, 阵亡的战士#547@2->mage_fire:1134, 阵亡的战士#549@3->mage_fire:1134
      2304.6 hit   4228 阵亡的战士#550 Arcing Slice TARGETED
      2304.8 hit   3899 阵亡的战士#547 melee TARGETED
      2304.8 hit   7426 阵亡的战士#549 Arcing Slice TARGETED
 2305 hp 16473/16473 gap  13.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#548@1->shaman_elemental:1135, 阵亡的战士#550@1->mage_fire:1134, 阵亡的战士#547@2->mage_fire:1134, 阵亡的战士#549@3->mage_fire:1134
      2305.1 hit   7104 阵亡的战士#547 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 melee 24654 (57%); TARGETED 阵亡的战士 Arcing Slice 18758 (43%)
   gap 13.4 yd at 2290 s -> 13.4 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

