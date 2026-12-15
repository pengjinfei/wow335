# 死亡表：docs/investigations/regress-hos-2026-12-15/r4

8 场，11 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r4/realm4 | 1306 s (21:46) | mage_fire:1134 | pack 900 1xPlagueborn Horror (28 yd) | damage in window: DOT 天灾恶灵 Pustulant Flesh 12072 (72%); SPLASH 天灾恶灵 Blight Bomb 4585 (28%)<br>gap 8.6 yd at 1293 s -> 6.6 at death; closed by the victim -10.6 yd, by the tank -1.4 yd | - | 第 900 组瘟疫恶灵：法师吃脓疮之肉 DOT 12k+枯萎炸弹溅射 4.6k，自己后退 10.6 码仍在范围内 | 不修：PoS 已知小怪段，与 HoS 改动无关（无控制光环） |
| 2 | r4/realm4 | 2427 s (40:27) | paladin_prot:1131 | summoned 1040 second ambush, upper (14 yd) | damage in window: TARGETED 阵亡的战士 Arcing Slice 25061 (37%); TARGETED 阵亡的战士 melee 24847 (37%); TARGETED 怒骨冰骸 Frostbolt 15438 (23%); TARGETED 怒骨冰骸 melee 2530 (4%)<br>gap 0.0 yd at 2412 s -> 0.0 at death; closed by the victim -4.3 yd, by the tank -4.3 yd | - | 第二次伏击上层（item 42，along 1040）：4 只阵亡的战士全压坦克，近战+弧形斩，坦克 15 s 内被打死后全队依次倒下；牧师此段对坦克施法 43–53 次（以往 6 场 57–81）。无迷惑/可打断昏迷光环（Spell.dbc 核对），人人为己门不触发；HoS 策略未加载（日志 0 次 wotlk-hos） | 不修（本次 HoS 提交）：与 HoS 改动无关。待查：以往 5 次回归 PoS 第二次伏击 0 死、本次 2/2 崩；候选=牧师治疗变少、魔枢合并 e9344565 的拉怪点等待规则（未在 PoS 回归过） |
| 3 | r4/realm4 | 2428 s (40:28) | mage_fire:1134 | summoned 1040 second ambush, upper (27 yd) | damage in window: TARGETED 阵亡的战士 melee 9976 (58%); TARGETED 阵亡的战士 Arcing Slice 7354 (42%)<br>gap 14.7 yd at 2427 s -> 13.6 at death; closed by the victim +1.1 yd, by the tank +0.0 yd | - | 第二次伏击上层（item 42，along 1040）：4 只阵亡的战士全压坦克，近战+弧形斩，坦克 15 s 内被打死后全队依次倒下；牧师此段对坦克施法 43–53 次（以往 6 场 57–81）。无迷惑/可打断昏迷光环（Spell.dbc 核对），人人为己门不触发；HoS 策略未加载（日志 0 次 wotlk-hos） | 不修（本次 HoS 提交）：与 HoS 改动无关。待查：以往 5 次回归 PoS 第二次伏击 0 死、本次 2/2 崩；候选=牧师治疗变少、魔枢合并 e9344565 的拉怪点等待规则（未在 PoS 回归过） |
| 4 | r4/realm4 | 2433 s (40:33) | priest_disc:1132 | summoned 1040 second ambush, upper (34 yd) | damage in window: TARGETED 阵亡的战士 melee 28390 (100%)<br>gap 20.7 yd at 2427 s -> 20.7 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | - | 第二次伏击上层（item 42，along 1040）：4 只阵亡的战士全压坦克，近战+弧形斩，坦克 15 s 内被打死后全队依次倒下；牧师此段对坦克施法 43–53 次（以往 6 场 57–81）。无迷惑/可打断昏迷光环（Spell.dbc 核对），人人为己门不触发；HoS 策略未加载（日志 0 次 wotlk-hos） | 不修（本次 HoS 提交）：与 HoS 改动无关。待查：以往 5 次回归 PoS 第二次伏击 0 死、本次 2/2 崩；候选=牧师治疗变少、魔枢合并 e9344565 的拉怪点等待规则（未在 PoS 回归过） |
| 5 | r4/realm4 | 2440 s (40:40) | rogue_assassination:1133 | summoned 1040 second ambush, upper (9 yd) | damage in window: TARGETED 阵亡的战士 melee 28396 (100%)<br>gap 22.1 yd at 2425 s -> 21.2 at death; closed by the victim +0.0 yd, by the tank +0.9 yd | - | 第二次伏击上层（item 42，along 1040）：4 只阵亡的战士全压坦克，近战+弧形斩，坦克 15 s 内被打死后全队依次倒下；牧师此段对坦克施法 43–53 次（以往 6 场 57–81）。无迷惑/可打断昏迷光环（Spell.dbc 核对），人人为己门不触发；HoS 策略未加载（日志 0 次 wotlk-hos） | 不修（本次 HoS 提交）：与 HoS 改动无关。待查：以往 5 次回归 PoS 第二次伏击 0 死、本次 2/2 崩；候选=牧师治疗变少、魔枢合并 e9344565 的拉怪点等待规则（未在 PoS 回归过） |
| 6 | r4/realm8 | 931 s (15:31) | rogue_assassination:1073 | pack 720 12xAnub'ar Brood Keeper (29 yd) | damage in window: DOT 哈多诺克斯 Leech Poison 4850 (48%); DOT 哈多诺克斯 Acid Cloud 4341 (43%); TARGETED 阿努巴尔勇士 melee 993 (10%)<br>gap 10.4 yd at 928 s -> 0.3 at death; closed by the victim +0.0 yd, by the tank +10.1 yd | - | 哈多诺克斯段从 520 s 起连续战斗 500 s（along 473 不动），哈多诺克斯与第 720 组等小怪混战，盗贼 916 s 已残血，死于哈多诺克斯吸血毒+酸云，其后全队依次倒下；无迷惑/可打断昏迷光环（只有压碎之网定身），人人为己门不触发 | 不修（本次 HoS 提交）：与 HoS 改动无关；归 AN 哈多诺克斯遗留（门不封、小怪不断，见 an-hadronox-walk-and-vanish-reset）。逐秒倒推未做 |
| 7 | r4/realm8 | 965 s (16:05) | mage_fire:1074 | boss 646 1xHadronox (17 yd) | damage in window: DOT 哈多诺克斯 Leech Poison 8263 (84%); DOT 哈多诺克斯 Acid Cloud 1437 (15%); TARGETED 重生的白骨 melee 141 (1%)<br>gap 10.8 yd at 964 s -> 10.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | - | 哈多诺克斯段从 520 s 起连续战斗 500 s（along 473 不动），哈多诺克斯与第 720 组等小怪混战，盗贼 916 s 已残血，死于哈多诺克斯吸血毒+酸云，其后全队依次倒下；无迷惑/可打断昏迷光环（只有压碎之网定身），人人为己门不触发 | 不修（本次 HoS 提交）：与 HoS 改动无关；归 AN 哈多诺克斯遗留（门不封、小怪不断，见 an-hadronox-walk-and-vanish-reset）。逐秒倒推未做 |
| 8 | r4/realm8 | 989 s (16:29) | shaman_elemental:1075 | pack 720 12xAnub'ar Brood Keeper (19 yd) | damage in window: DOT 哈多诺克斯 Acid Cloud 9120 (56%); DOT 哈多诺克斯 Leech Poison 5820 (36%); DOT 阿努巴尔地穴魔 Crushing Webs 928 (6%); TARGETED 阿努巴尔地穴魔 melee 281 (2%)<br>gap 10.6 yd at 986 s -> 8.2 at death; closed by the victim +0.0 yd, by the tank +2.4 yd | - | 哈多诺克斯段从 520 s 起连续战斗 500 s（along 473 不动），哈多诺克斯与第 720 组等小怪混战，盗贼 916 s 已残血，死于哈多诺克斯吸血毒+酸云，其后全队依次倒下；无迷惑/可打断昏迷光环（只有压碎之网定身），人人为己门不触发 | 不修（本次 HoS 提交）：与 HoS 改动无关；归 AN 哈多诺克斯遗留（门不封、小怪不断，见 an-hadronox-walk-and-vanish-reset）。逐秒倒推未做 |
| 9 | r4/realm8 | 1010 s (16:50) | paladin_prot:1071 | pack 720 12xAnub'ar Brood Keeper (29 yd) | damage in window: TARGETED 哈多诺克斯 melee 15494 (49%); DOT 哈多诺克斯 Leech Poison 6309 (20%); DOT 阿努巴尔勇士 Rend 6173 (19%); TARGETED 阿努巴尔勇士 melee 1988 (6%); DOT 阿努巴尔地穴魔 Crushing Webs 1668 (5%); TARGETED 阿努巴尔地穴魔 melee 279 (1%); DOT 哈多诺克斯 Acid Cloud 25 (0%)<br>gap 0.0 yd at 995 s -> 0.0 at death; closed by the victim -33.8 yd, by the tank -33.8 yd | - | 哈多诺克斯段从 520 s 起连续战斗 500 s（along 473 不动），哈多诺克斯与第 720 组等小怪混战，盗贼 916 s 已残血，死于哈多诺克斯吸血毒+酸云，其后全队依次倒下；无迷惑/可打断昏迷光环（只有压碎之网定身），人人为己门不触发 | 不修（本次 HoS 提交）：与 HoS 改动无关；归 AN 哈多诺克斯遗留（门不封、小怪不断，见 an-hadronox-walk-and-vanish-reset）。逐秒倒推未做 |
| 10 | r4/realm8 | 1014 s (16:54) | priest_disc:1072 | pack 720 12xAnub'ar Brood Keeper (35 yd) | damage in window: TARGETED 哈多诺克斯 melee 9336 (50%); DOT 哈多诺克斯 Leech Poison 8640 (46%); TARGETED 阿努巴尔勇士 melee 346 (2%); TARGETED 阿努巴尔地穴魔 melee 328 (2%)<br>gap 12.2 yd at 1001 s -> 8.1 at death; closed by the victim +2.0 yd, by the tank +2.7 yd | - | 哈多诺克斯段从 520 s 起连续战斗 500 s（along 473 不动），哈多诺克斯与第 720 组等小怪混战，盗贼 916 s 已残血，死于哈多诺克斯吸血毒+酸云，其后全队依次倒下；无迷惑/可打断昏迷光环（只有压碎之网定身），人人为己门不触发 | 不修（本次 HoS 提交）：与 HoS 改动无关；归 AN 哈多诺克斯遗留（门不封、小怪不断，见 an-hadronox-walk-and-vanish-reset）。逐秒倒推未做 |
| 11 | r4/realm8 | 1019 s (16:59) | shaman_elemental:1075 | pack 720 12xAnub'ar Brood Keeper (16 yd) | damage in window: TARGETED 哈多诺克斯 melee 5573 (61%); DOT 哈多诺克斯 Acid Cloud 1440 (16%); TARGETED 阿努巴尔勇士 melee 1090 (12%); TARGETED 阿努巴尔地穴魔 melee 778 (9%); DOT 阿努巴尔地穴魔 Crushing Webs 240 (3%)<br>gap 19.6 yd at 1004 s -> 17.7 at death; closed by the victim +1.0 yd, by the tank +0.9 yd | - | 哈多诺克斯段从 520 s 起连续战斗 500 s（along 473 不动），哈多诺克斯与第 720 组等小怪混战，盗贼 916 s 已残血，死于哈多诺克斯吸血毒+酸云，其后全队依次倒下；无迷惑/可打断昏迷光环（只有压碎之网定身），人人为己门不触发 | 不修（本次 HoS 提交）：与 HoS 改动无关；归 AN 哈多诺克斯遗留（门不封、小怪不断，见 an-hadronox-walk-and-vanish-reset）。逐秒倒推未做 |

## 逐次倒推

### 1. r4/realm4 1306 s (21:46) mage_fire:1134

```
== mage_fire:1134 died at 1306.3 s; tank paladin_prot:1131; window 1291.3-1306.3 s
 1291 hp 14159/16473 gap   7.1 | near: 科瑞克#154@7->0, 伊克#153@7->paladin_prot:1131, 天灾恶灵#186@8->paladin_prot:1131 | tank did: tank assist
 1292 hp 14159/16473 gap   7.2 moved v 0.0 t 1.0 (gap +0.1) | near: 天灾恶灵#186@7->paladin_prot:1131, 伊克#153@7->paladin_prot:1131, 科瑞克#154@7->0 | tank did: divine plea
 1293 hp 14159/16473 gap   8.6 moved v 0.0 t 4.3 (gap +1.4) | near: 伊克#153@8->paladin_prot:1131, 天灾恶灵#186@8->paladin_prot:1131, 科瑞克#154@8->0
 1294 hp 14159/16473 gap   4.3 moved v 0.0 t 5.1 (gap -4.3) | near: 天灾恶灵#186@6->paladin_prot:1131, 科瑞克#154@6->0, 伊克#153@6->paladin_prot:1131
 1295 hp 14159/16473 gap   0.3 moved v 0.9 t 5.1 (gap -2.7) | near: 科瑞克#154@2->0, 伊克#153@2->paladin_prot:1131, 天灾恶灵#186@2->paladin_prot:1131 | tank did: ick and krick
 1296 hp 14159/16473 gap   3.1 moved v 3.4 t 0.6 (gap +3.4) | near: 科瑞克#154@3->0, 天灾恶灵#186@3->paladin_prot:1131, 伊克#153@3->paladin_prot:1131 | tank did: set facing
 1297 hp 14159/16473 gap   3.3 moved v 0.0 t 1.0 (gap +0.2) | near: 科瑞克#154@3->0, 伊克#153@3->paladin_prot:1131, 天灾恶灵#186@5->paladin_prot:1131 | tank did: ick and krick
 1298 hp 14159/16473 gap   2.3 moved v 0.0 t 1.1 (gap -1.0) | near: 科瑞克#154@3->0, 伊克#153@3->paladin_prot:1131, 天灾恶灵#186@4->paladin_prot:1131 | tank did: tank assist
 1299 hp 14159/16473 gap   2.3 moved v 0.0 t 0.5 (gap -0.0) | near: 天灾恶灵#186@2->paladin_prot:1131, 科瑞克#154@3->0, 伊克#153@3->paladin_prot:1131
 1300 hp 14159/16473 gap   2.4 moved v 0.0 t 0.2 (gap +0.1) | near: 天灾恶灵#186@2->paladin_prot:1131, 科瑞克#154@3->0, 伊克#153@3->paladin_prot:1131 | tank did: tank assist
 1301 hp  5084/16473 gap   0.4 moved v 0.0 t 2.0 (gap -2.0) | near: 天灾恶灵#186@2->paladin_prot:1131, 科瑞克#154@3->0, 伊克#153@3->paladin_prot:1131
      1301.3 hit   9075 天灾恶灵#186 Pustulant Flesh DOT
 1302 hp  5084/16473 gap   0.4 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@2->paladin_prot:1131, 科瑞克#154@3->0, 伊克#153@3->paladin_prot:1131
 1303 hp  5084/16473 gap   0.4 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@2->paladin_prot:1131, 科瑞克#154@3->0, 伊克#153@3->paladin_prot:1131
 1304 hp  5084/16473 gap   0.4 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@2->paladin_prot:1131, 科瑞克#154@3->0, 伊克#153@3->paladin_prot:1131
 1305 hp  6374/16473 gap   1.0 moved v 6.9 t 6.3 (gap +12.4) | near: 爆裂之珠#381@7->0, 爆裂之珠#384@7->0, 科瑞克#154@8->0, 天灾恶灵#186@8->paladin_prot:1131, 伊克#153@8->paladin_prot:1131, 爆裂之珠#382@8->0 ...
 1306 hp     0/13453 gap   6.6 moved v 0.1 t 7.7 (gap +5.8) | near: 爆裂之珠#381@7->0, 爆裂之珠#384@7->0, 科瑞克#154@8->0, 伊克#153@8->paladin_prot:1131, 爆裂之珠#382@9->0, 爆裂之珠#383@9->0
      1306.3 hit   4585 天灾恶灵#186 Blight Bomb SPLASH(on paladin_prot:1131)
      1306.3 hit   2997 天灾恶灵#186 Pustulant Flesh DOT
   damage in window: DOT 天灾恶灵 Pustulant Flesh 12072 (72%); SPLASH 天灾恶灵 Blight Bomb 4585 (28%)
   gap 8.6 yd at 1293 s -> 6.6 at death; closed by the victim -10.6 yd, by the tank -1.4 yd
```

### 2. r4/realm4 2427 s (40:27) paladin_prot:1131

```
== paladin_prot:1131 died at 2427.1 s; tank paladin_prot:1131; window 2412.1-2427.1 s
 2412 hp 24640/28894 gap   0.0 | near: 阵亡的战士#556@2->paladin_prot:1131, 阵亡的战士#554@2->paladin_prot:1131, 阵亡的战士#555@2->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 怒骨冰骸#559@6->shaman_elemental:1135
      2412.5 hit    693 阵亡的战士#557 Arcing Slice TARGETED
      2412.6 hit   1267 阵亡的战士#555 Arcing Slice TARGETED
 2413 hp 21988/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#556@2->paladin_prot:1131, 阵亡的战士#554@2->paladin_prot:1131, 阵亡的战士#555@2->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 怒骨冰骸#559@6->shaman_elemental:1135
      2413.0 hit    737 阵亡的战士#555 melee TARGETED
      2413.2 hit    743 阵亡的战士#554 melee TARGETED
      2413.2 hit    843 阵亡的战士#556 melee TARGETED
      2413.3 hit    750 阵亡的战士#557 melee TARGETED
 2414 hp 18883/28894 gap   0.0 moved v 2.1 t 2.1 (gap +4.2) | near: 阵亡的战士#554@1->paladin_prot:1131, 阵亡的战士#557@1->paladin_prot:1131, 阵亡的战士#556@1->paladin_prot:1131, 阵亡的战士#555@2->paladin_prot:1131, 怒骨冰骸#559@4->shaman_elemental:1135
      2414.1 hit   2355 怒骨冰骸#558 Frostbolt TARGETED
 2415 hp 20019/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@1->paladin_prot:1131, 阵亡的战士#554@1->paladin_prot:1131, 阵亡的战士#556@2->paladin_prot:1131, 阵亡的战士#555@2->paladin_prot:1131, 怒骨冰骸#559@4->shaman_elemental:1135
      2415.1 hit   1196 阵亡的战士#555 melee TARGETED
      2415.2 hit   1368 阵亡的战士#554 melee TARGETED
      2415.3 hit   1443 阵亡的战士#557 melee TARGETED
 2416 hp 20207/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@1->paladin_prot:1131, 阵亡的战士#554@1->paladin_prot:1131, 阵亡的战士#556@2->paladin_prot:1131, 阵亡的战士#555@2->paladin_prot:1131, 怒骨冰骸#559@4->paladin_prot:1131 | tank did: holy shield
 2417 hp 20207/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@1->paladin_prot:1131, 阵亡的战士#554@1->paladin_prot:1131, 阵亡的战士#556@2->paladin_prot:1131, 阵亡的战士#555@2->paladin_prot:1131, 怒骨冰骸#559@4->paladin_prot:1131
 2418 hp 20207/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#554@1->paladin_prot:1131, 阵亡的战士#557@1->paladin_prot:1131, 阵亡的战士#556@1->paladin_prot:1131, 阵亡的战士#555@2->paladin_prot:1131, 怒骨冰骸#559@4->paladin_prot:1131
      2418.6 hit   2530 怒骨冰骸#559 melee TARGETED
 2419 hp 13061/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@1->paladin_prot:1131, 阵亡的战士#554@1->paladin_prot:1131, 阵亡的战士#556@2->paladin_prot:1131, 阵亡的战士#555@2->paladin_prot:1131, 怒骨冰骸#559@4->paladin_prot:1131
      2419.2 hit   2777 阵亡的战士#554 melee TARGETED
      2419.2 hit   3470 阵亡的战士#554 Arcing Slice TARGETED
      2419.4 hit    466 阵亡的战士#557 melee TARGETED
      2419.5 hit   1480 阵亡的战士#557 Arcing Slice TARGETED
      2419.8 hit   3354 阵亡的战士#556 Arcing Slice TARGETED
 2420 hp  7761/26874 gap   0.0 moved v 1.3 t 1.3 (gap +2.6) | near: 阵亡的战士#554@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#555@3->paladin_prot:1131, 阵亡的战士#556@3->paladin_prot:1131
      2420.5 hit   3916 阵亡的战士#555 Arcing Slice TARGETED
 2421 hp 14405/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#554@1->paladin_prot:1131, 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#556@3->paladin_prot:1131, 阵亡的战士#555@3->paladin_prot:1131 | tank did: tank assist
      2421.0 hit   5114 怒骨冰骸#558 Frostbolt TARGETED
      2421.1 hit      0 阵亡的战士#555 melee TARGETED
      2421.4 hit    795 阵亡的战士#557 melee TARGETED
 2422 hp 18808/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#554@2->paladin_prot:1131, 阵亡的战士#556@3->paladin_prot:1131, 阵亡的战士#555@3->paladin_prot:1131
 2423 hp 18088/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#554@2->paladin_prot:1131, 阵亡的战士#556@3->paladin_prot:1131, 阵亡的战士#555@3->paladin_prot:1131 | tank did: tank assist
      2423.1 hit   3084 阵亡的战士#555 melee TARGETED
      2423.3 hit   2306 阵亡的战士#554 melee TARGETED
 2424 hp 18088/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#554@2->paladin_prot:1131, 阵亡的战士#556@3->paladin_prot:1131, 阵亡的战士#555@3->paladin_prot:1131
      2424.5 hit   7969 怒骨冰骸#558 Frostbolt TARGETED
 2425 hp 12946/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#554@2->paladin_prot:1131, 阵亡的战士#556@3->paladin_prot:1131, 阵亡的战士#555@3->paladin_prot:1131
      2425.1 hit      0 阵亡的战士#555 melee TARGETED
      2425.2 hit    340 阵亡的战士#556 melee TARGETED
      2425.4 hit   3102 阵亡的战士#557 melee TARGETED
      2425.7 hit   2277 阵亡的战士#554 melee TARGETED
 2426 hp  7567/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#557@2->paladin_prot:1131, 阵亡的战士#554@2->paladin_prot:1131, 阵亡的战士#556@3->paladin_prot:1131, 阵亡的战士#555@3->paladin_prot:1131
      2426.7 hit   3266 阵亡的战士#557 Arcing Slice TARGETED
      2426.7 hit   4200 阵亡的战士#554 Arcing Slice TARGETED
 2427 hp     0/24524 gap   0.0 moved v 0.9 t 0.9 (gap +1.8) | near: Frostbite Invisible Stalker#583@1->0, 阵亡的战士#554@3->mage_fire:1134, 阵亡的战士#556@3->mage_fire:1134, 阵亡的战士#557@3->mage_fire:1134, 阵亡的战士#555@3->mage_fire:1134
      2427.1 hit   2620 阵亡的战士#555 melee TARGETED
      2427.1 hit   3415 阵亡的战士#556 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 Arcing Slice 25061 (37%); TARGETED 阵亡的战士 melee 24847 (37%); TARGETED 怒骨冰骸 Frostbolt 15438 (23%); TARGETED 怒骨冰骸 melee 2530 (4%)
   gap 0.0 yd at 2412 s -> 0.0 at death; closed by the victim -4.3 yd, by the tank -4.3 yd
```

### 3. r4/realm4 2428 s (40:28) mage_fire:1134

```
== mage_fire:1134 died at 2428.5 s; tank paladin_prot:1131; window 2413.5-2428.5 s
 2413 hp 16473/16473 gap   9.7 | near: 阵亡的战士#556@8->paladin_prot:1131, 阵亡的战士#555@8->paladin_prot:1131, 阵亡的战士#557@8->paladin_prot:1131, 阵亡的战士#554@8->paladin_prot:1131
 2414 hp 16473/16473 gap  11.7 moved v 0.0 t 2.1 (gap +2.1)
 2415 hp 16473/16473 gap  11.7 moved v 0.0 t 0.0 (gap -0.0)
 2416 hp 16473/16473 gap  11.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
 2417 hp 16473/16473 gap  11.7 moved v 0.0 t 0.0 (gap -0.0)
 2418 hp 16473/16473 gap  11.7 moved v 0.0 t 0.0 (gap -0.0)
 2419 hp 16473/16473 gap  11.7 moved v 0.0 t 0.0 (gap -0.0)
 2420 hp 16473/16473 gap  13.0 moved v 0.0 t 1.3 (gap +1.3)
 2421 hp 16473/16473 gap  11.9 moved v 1.1 t 0.0 (gap -1.1) | near: 阵亡的战士#556@9->paladin_prot:1131, 阵亡的战士#555@10->paladin_prot:1131 | tank did: tank assist
 2422 hp 16473/16473 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#556@9->paladin_prot:1131, 阵亡的战士#555@10->paladin_prot:1131
 2423 hp 16473/16473 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#556@9->paladin_prot:1131, 阵亡的战士#555@10->paladin_prot:1131 | tank did: tank assist
 2424 hp 16473/16473 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#556@9->paladin_prot:1131, 阵亡的战士#555@10->paladin_prot:1131
 2425 hp 16473/16473 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#556@9->paladin_prot:1131, 阵亡的战士#555@10->paladin_prot:1131
 2426 hp 16473/16473 gap  11.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#556@9->paladin_prot:1131, 阵亡的战士#555@10->paladin_prot:1131
 2427 hp 16473/16473 gap  14.7 moved v 2.1 t 0.9 (gap +2.8)
      2427.7 hit   5270 阵亡的战士#556 melee TARGETED
 2428 hp  6497/16473 gap  13.6 moved v 1.7 t 0.0 (gap -1.1) | near: 阵亡的战士#555@3->mage_fire:1134, 阵亡的战士#556@3->mage_fire:1134, 阵亡的战士#554@4->mage_fire:1134, 阵亡的战士#557@7->mage_fire:1134
      2428.1 hit   4706 阵亡的战士#554 melee TARGETED
      2428.5 hit   7354 阵亡的战士#555 Arcing Slice TARGETED
   damage in window: TARGETED 阵亡的战士 melee 9976 (58%); TARGETED 阵亡的战士 Arcing Slice 7354 (42%)
   gap 14.7 yd at 2427 s -> 13.6 at death; closed by the victim +1.1 yd, by the tank +0.0 yd
```

### 4. r4/realm4 2433 s (40:33) priest_disc:1132

```
== priest_disc:1132 died at 2433.7 s; tank paladin_prot:1131; window 2418.7-2433.7 s
 2418 hp 17050/17050 gap  18.7
 2419 hp 17050/17050 gap  18.7 moved v 0.0 t 0.0 (gap -0.0)
 2420 hp 17050/17050 gap  19.9 moved v 0.0 t 1.3 (gap +1.2)
 2421 hp 17050/17050 gap  19.9 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 2422 hp 17050/17050 gap  19.9 moved v 0.0 t 0.0 (gap -0.0)
 2423 hp 17050/17050 gap  19.9 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 2424 hp 17050/17050 gap  19.9 moved v 0.0 t 0.0 (gap -0.0)
 2425 hp 17050/17050 gap  19.9 moved v 0.0 t 0.0 (gap -0.0)
 2426 hp 17050/17050 gap  19.9 moved v 0.0 t 0.0 (gap -0.0)
 2427 hp 17050/17050 gap  20.7 moved v 0.0 t 0.9 (gap +0.8)
 2428 hp 17050/17050 gap  20.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#555@10->mage_fire:1134, 阵亡的战士#556@10->mage_fire:1134
 2429 hp 17050/17050 gap  20.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#556@3->priest_disc:1132, 阵亡的战士#555@3->priest_disc:1132, 阵亡的战士#554@3->priest_disc:1132
      2429.1 hit      0 阵亡的战士#555 melee TARGETED
      2429.7 hit   1563 阵亡的战士#556 melee TARGETED
 2430 hp 15487/17050 gap  20.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#555@3->priest_disc:1132, 阵亡的战士#556@3->priest_disc:1132, 阵亡的战士#554@3->priest_disc:1132, 阵亡的战士#557@6->priest_disc:1132
      2430.5 hit      0 阵亡的战士#554 melee TARGETED
      2430.7 hit   2847 阵亡的战士#557 melee TARGETED
 2431 hp  9841/17050 gap  20.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#556@3->priest_disc:1132, 阵亡的战士#554@3->priest_disc:1132, 阵亡的战士#555@3->priest_disc:1132, 阵亡的战士#557@3->priest_disc:1132
      2431.1 hit   4089 阵亡的战士#555 melee TARGETED
      2431.7 hit   3860 阵亡的战士#556 melee TARGETED
 2432 hp 12360/17050 gap  20.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#554@3->priest_disc:1132, 阵亡的战士#555@3->priest_disc:1132, 阵亡的战士#556@3->priest_disc:1132, 阵亡的战士#557@3->priest_disc:1132
      2432.7 hit   4030 阵亡的战士#557 melee TARGETED
      2432.9 hit   3966 阵亡的战士#554 melee TARGETED
 2433 hp    71/17050 gap  20.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#554@3->priest_disc:1132, 阵亡的战士#555@3->priest_disc:1132, 阵亡的战士#556@3->priest_disc:1132, 阵亡的战士#557@3->priest_disc:1132
      2433.1 hit   4293 阵亡的战士#555 melee TARGETED
      2433.7 hit   3742 阵亡的战士#556 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 28390 (100%)
   gap 20.7 yd at 2427 s -> 20.7 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 5. r4/realm4 2440 s (40:40) rogue_assassination:1133

```
== rogue_assassination:1133 died at 2440.1 s; tank paladin_prot:1131; window 2425.1-2440.1 s
 2425 hp 18524/18524 gap  22.1 | near: 怒骨冰骸#558@3->paladin_prot:1131
 2426 hp 18524/18524 gap  22.1 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->paladin_prot:1131
 2427 hp 18524/18524 gap  21.2 moved v 0.0 t 0.9 (gap -0.9) | near: 怒骨冰骸#558@3->mage_fire:1134
 2428 hp 18524/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->mage_fire:1134
 2429 hp 18524/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->shaman_elemental:1135
 2430 hp 18524/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->shaman_elemental:1135
 2431 hp 18524/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->shaman_elemental:1135
 2432 hp 18524/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->shaman_elemental:1135
 2433 hp 18524/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->rogue_assassination:1133
 2434 hp 18524/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->rogue_assassination:1133
 2435 hp 18524/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->rogue_assassination:1133
 2436 hp 18524/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->rogue_assassination:1133
 2437 hp 18524/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->rogue_assassination:1133
 2438 hp  3745/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@3->rogue_assassination:1133, 阵亡的战士#557@3->rogue_assassination:1133, 阵亡的战士#555@3->rogue_assassination:1133, 阵亡的战士#554@3->rogue_assassination:1133, 阵亡的战士#556@3->rogue_assassination:1133
      2438.0 hit   3921 阵亡的战士#557 melee TARGETED
      2438.1 hit  10034 阵亡的战士#554 melee TARGETED
      2438.1 hit   4745 阵亡的战士#556 melee TARGETED
 2439 hp  3745/18524 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#555@3->rogue_assassination:1133, 怒骨冰骸#558@3->rogue_assassination:1133, 阵亡的战士#557@3->rogue_assassination:1133, 阵亡的战士#556@3->rogue_assassination:1133, 阵亡的战士#554@3->rogue_assassination:1133
 2440 hp     0/16384 gap  21.2 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#558@4->shaman_elemental:1135, 阵亡的战士#554@4->0, 阵亡的战士#555@5->0, 阵亡的战士#556@5->0, 阵亡的战士#557@5->0
      2440.1 hit   9696 阵亡的战士#556 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 28396 (100%)
   gap 22.1 yd at 2425 s -> 21.2 at death; closed by the victim +0.0 yd, by the tank +0.9 yd
```

### 6. r4/realm8 931 s (15:31) rogue_assassination:1073

```
== rogue_assassination:1073 died at 931.4 s; tank paladin_prot:1071; window 916.4-931.4 s
  916 hp  5786/18524 gap   0.8 | near: 哈多诺克斯#50@1->paladin_prot:1071, 阿努巴尔地穴魔#863@2->paladin_prot:1071, 阿努巴尔地穴魔#862@2->paladin_prot:1071, 阿努巴尔勇士#879@3->50, 阿努巴尔勇士#867@3->paladin_prot:1071, 阿努巴尔勇士#855@7->50
  917 hp  5208/18524 gap   8.0 moved v 7.4 t 0.0 (gap +7.2) | near: 阿努巴尔地穴魔#862@5->paladin_prot:1071, 阿努巴尔勇士#879@6->shaman_elemental:1075, 阿努巴尔地穴魔#863@6->paladin_prot:1071, 哈多诺克斯#50@7->paladin_prot:1071, 阿努巴尔勇士#867@8->paladin_prot:1071 | tank did: cleanse
      917.2 hit    578 哈多诺克斯#50 Acid Cloud DOT
  918 hp  6589/18524 gap   5.6 moved v 3.9 t 0.0 (gap -2.4) | near: 阿努巴尔勇士#879@4->shaman_elemental:1075, 阿努巴尔通灵师#849@4->50, 阿努巴尔地穴魔#862@4->paladin_prot:1071, 阿努巴尔地穴魔#863@5->paladin_prot:1071, 哈多诺克斯#50@5->paladin_prot:1071, 阿努巴尔通灵师#883@5->50 ... | tank did: set facing
  919 hp  5069/18524 gap   5.7 moved v 5.0 t 0.0 (gap +0.1) | near: 阿努巴尔勇士#879@3->mage_fire:1074, 阿努巴尔地穴魔#863@6->paladin_prot:1071, 哈多诺克斯#50@6->paladin_prot:1071, 阿努巴尔地穴魔#875@6->50, 阿努巴尔通灵师#849@6->50, 阿努巴尔通灵师#871@6->50 ...
      919.3 hit   1520 哈多诺克斯#50 Acid Cloud DOT
  920 hp  3549/18524 gap   2.3 moved v 7.9 t 0.0 (gap -3.4) | near: 阿努巴尔通灵师#884@1->50, 阿努巴尔地穴魔#875@2->50, 阿努巴尔通灵师#858@2->50, 阿努巴尔通灵师#871@2->50, 阿努巴尔通灵师#849@2->50, 哈多诺克斯#50@2->paladin_prot:1071 ... | tank did: hand of reckoning
      920.3 hit   1520 哈多诺克斯#50 Acid Cloud DOT
  921 hp  4930/18524 gap   7.7 moved v 6.1 t 0.0 (gap +5.4) | near: 阿努巴尔勇士#880@2->50, 阿努巴尔地穴魔#875@2->50, 阿努巴尔通灵师#884@5->50, 重生的白骨#892@5->paladin_prot:1071, 阿努巴尔通灵师#871@6->50, 阿努巴尔勇士#867@6->paladin_prot:1071 ...
  922 hp  4930/18524 gap   6.3 moved v 1.5 t 0.0 (gap -1.4) | near: 阿努巴尔地穴魔#886@1->50, 阿努巴尔勇士#880@2->50, 阿努巴尔地穴魔#875@2->50, 阿努巴尔通灵师#871@2->50, 重生的白骨#892@4->paladin_prot:1071, 阿努巴尔勇士#867@5->paladin_prot:1071 ...
  923 hp  4930/18524 gap   6.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#886@1->50, 阿努巴尔勇士#880@2->50, 阿努巴尔地穴魔#875@2->50, 重生的白骨#892@4->paladin_prot:1071, 阿努巴尔通灵师#858@6->paladin_prot:1071, 哈多诺克斯#50@6->paladin_prot:1071 ...
  924 hp  5341/18524 gap   9.2 moved v 3.7 t 3.0 (gap +3.7) | near: 阿努巴尔地穴魔#875@3->50, 阿努巴尔勇士#880@3->50, 阿努巴尔地穴魔#886@3->50, 阿努巴尔通灵师#858@6->paladin_prot:1071, 阿努巴尔地穴魔#887@7->50, 哈多诺克斯#50@8->paladin_prot:1071 ... | tank did: reach melee
      924.1 hit    970 哈多诺克斯#50 Leech Poison DOT
  925 hp  3648/18524 gap   8.6 moved v 3.1 t 2.5 (gap -0.9) | near: 阿努巴尔地穴魔#875@1->50, 阿努巴尔勇士#880@1->50, 阿努巴尔地穴魔#886@2->50, 阿努巴尔通灵师#858@4->50, 重生的白骨#892@6->paladin_prot:1071, 重生的白骨#893@6->paladin_prot:1071 ... | tank did: reach melee
      925.2 hit    970 哈多诺克斯#50 Leech Poison DOT
      925.2 hit    723 哈多诺克斯#50 Acid Cloud DOT
  926 hp  2678/18524 gap   8.0 moved v 2.4 t 2.2 (gap -0.6) | near: 阿努巴尔地穴魔#875@1->50, 阿努巴尔勇士#880@1->50, 阿努巴尔地穴魔#886@2->50, 阿努巴尔地穴魔#887@5->50, 阿努巴尔勇士#866@5->50, 阿努巴尔地穴魔#861@6->50 ...
      926.1 hit    970 哈多诺克斯#50 Leech Poison DOT
  927 hp  1708/18524 gap   8.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#875@1->50, 阿努巴尔勇士#880@1->50, 阿努巴尔地穴魔#886@2->50, 阿努巴尔地穴魔#887@5->50, 阿努巴尔勇士#866@5->50, 阿努巴尔地穴魔#861@6->50 ... | tank did: hammer of the righteous
      927.1 hit    970 哈多诺克斯#50 Leech Poison DOT
      927.4 hit    299 阿努巴尔勇士#890 melee TARGETED
  928 hp   439/18524 gap  10.4 moved v 2.4 t 0.0 (gap +2.4) | near: 阿努巴尔勇士#890@2->rogue_assassination:1073, 阿努巴尔地穴魔#875@3->50, 阿努巴尔勇士#880@3->50, 阿努巴尔地穴魔#886@4->50, 阿努巴尔地穴魔#863@5->50, 阿努巴尔地穴魔#887@6->50 ...
      928.1 hit    970 哈多诺克斯#50 Leech Poison DOT
  929 hp   439/18524 gap   5.6 moved v 0.0 t 4.8 (gap -4.8) | near: 阿努巴尔地穴魔#875@2->50, 阿努巴尔勇士#880@2->50, 阿努巴尔勇士#890@2->rogue_assassination:1073, 阿努巴尔地穴魔#886@4->50, 阿努巴尔地穴魔#863@5->50, 阿努巴尔地穴魔#887@6->50 ...
      929.4 hit    308 阿努巴尔勇士#890 melee TARGETED
  930 hp   131/18524 gap   2.3 moved v 0.0 t 3.3 (gap -3.3) | near: 阿努巴尔地穴魔#875@1->50, 阿努巴尔勇士#880@1->50, 阿努巴尔勇士#890@2->rogue_assassination:1073, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔地穴魔#886@4->50, 重生的白骨#893@6->paladin_prot:1071 ... | tank did: judgement of wisdom
  931 hp   131/18524 gap   0.3 moved v 0.0 t 2.0 (gap -2.0) | near: 哈多诺克斯#50@2->paladin_prot:1071, 阿努巴尔勇士#880@2->paladin_prot:1071, 阿努巴尔地穴魔#875@2->paladin_prot:1071, 阿努巴尔勇士#890@2->rogue_assassination:1073, 重生的白骨#893@3->paladin_prot:1071, 重生的白骨#892@3->paladin_prot:1071 ...
      931.4 hit    386 阿努巴尔勇士#890 melee TARGETED
   damage in window: DOT 哈多诺克斯 Leech Poison 4850 (48%); DOT 哈多诺克斯 Acid Cloud 4341 (43%); TARGETED 阿努巴尔勇士 melee 993 (10%)
   gap 10.4 yd at 928 s -> 0.3 at death; closed by the victim +0.0 yd, by the tank +10.1 yd
```

### 7. r4/realm8 965 s (16:05) mage_fire:1074

```
== mage_fire:1074 died at 965.2 s; tank paladin_prot:1071; window 950.2-965.2 s
  950 hp  9007/15593 gap   1.5 | near: 哈多诺克斯#50@2->paladin_prot:1071, 重生的白骨#915@3->paladin_prot:1071, 阿努巴尔地穴魔#885@3->50, 阿努巴尔勇士#880@4->50, 重生的白骨#916@5->paladin_prot:1071, 阿努巴尔通灵师#870@8->50 ...
      950.3 hit      0 哈多诺克斯#50 Leech Poison DOT
  951 hp  9007/15593 gap   3.2 moved v 0.0 t 2.6 (gap +1.7) | near: 重生的白骨#915@2->paladin_prot:1071, 哈多诺克斯#50@2->paladin_prot:1071, 重生的白骨#916@2->paladin_prot:1071, 阿努巴尔地穴魔#885@3->50, 阿努巴尔勇士#903@6->50, 阿努巴尔勇士#878@6->50 ... | tank did: reach melee
      951.3 hit      0 哈多诺克斯#50 Leech Poison DOT
  952 hp  9007/15593 gap   6.7 moved v 0.0 t 3.8 (gap +3.5) | near: 阿努巴尔勇士#878@3->50, 阿努巴尔勇士#903@3->50, 阿努巴尔勇士#904@3->50, 阿努巴尔地穴魔#898@3->50, 阿努巴尔勇士#891@3->50, 阿努巴尔地穴魔#899@3->50 ... | tank did: reach melee
      952.3 hit      0 哈多诺克斯#50 Leech Poison DOT
  953 hp  9007/15593 gap   9.6 moved v 0.0 t 2.9 (gap +2.9) | near: 阿努巴尔勇士#878@3->50, 阿努巴尔勇士#903@3->50, 阿努巴尔勇士#904@3->50, 阿努巴尔地穴魔#898@3->50, 阿努巴尔勇士#891@3->50, 阿努巴尔地穴魔#873@3->50 ...
      953.3 hit      0 哈多诺克斯#50 Leech Poison DOT
      953.9 hit      0 重生的白骨#916 melee TARGETED
  954 hp  9007/15593 gap   5.2 moved v 0.0 t 4.4 (gap -4.4) | near: 重生的白骨#916@2->mage_fire:1074, 阿努巴尔勇士#878@3->50, 阿努巴尔勇士#903@3->50, 阿努巴尔勇士#904@3->50, 阿努巴尔勇士#891@3->50, 阿努巴尔地穴魔#898@3->50 ... | tank did: drop target
      954.3 hit     67 哈多诺克斯#50 Leech Poison DOT
  955 hp  8940/15593 gap   4.5 moved v 0.0 t 0.8 (gap -0.8) | near: 重生的白骨#916@2->mage_fire:1074, 阿努巴尔勇士#878@3->50, 阿努巴尔勇士#903@3->50, 阿努巴尔勇士#904@3->50, 阿努巴尔地穴魔#898@3->50, 阿努巴尔勇士#891@3->50 ...
      955.3 hit    755 哈多诺克斯#50 Leech Poison DOT
      955.9 hit    141 重生的白骨#916 melee TARGETED
  956 hp  8044/15593 gap   4.0 moved v 0.0 t 0.4 (gap -0.4) | near: 阿努巴尔勇士#904@3->50, 阿努巴尔地穴魔#898@3->50, 阿努巴尔勇士#878@3->50, 阿努巴尔勇士#903@3->50, 阿努巴尔勇士#891@3->50, 阿努巴尔通灵师#882@3->50 ... | tank did: reach melee
      956.3 hit    987 哈多诺克斯#50 Leech Poison DOT
  957 hp  7057/15593 gap   1.1 moved v 0.0 t 4.9 (gap -2.9) | near: 阿努巴尔勇士#904@2->50, 重生的白骨#924@2->paladin_prot:1071, 阿努巴尔地穴魔#898@2->50, 阿努巴尔勇士#891@2->50, 阿努巴尔勇士#903@2->50, 重生的白骨#920@2->paladin_prot:1071 ... | tank did: set facing
      957.3 hit    784 哈多诺克斯#50 Leech Poison DOT
  958 hp  6273/15593 gap   3.1 moved v 0.0 t 2.0 (gap +2.0) | near: 重生的白骨#924@1->50, 阿努巴尔通灵师#884@2->50, 重生的白骨#920@2->50, 阿努巴尔勇士#904@2->50, 阿努巴尔地穴魔#898@2->50, 阿努巴尔勇士#891@2->50 ... | tank did: reach melee
  959 hp  4836/15593 gap   5.1 moved v 3.4 t 2.9 (gap +2.5) | near: 哈多诺克斯#50@2->paladin_prot:1071, 阿努巴尔勇士#878@3->50, 阿努巴尔勇士#903@3->50, 阿努巴尔通灵师#884@3->50, 阿努巴尔勇士#891@3->50, 阿努巴尔地穴魔#898@4->50 ... | tank did: use trinket
      959.3 hit   1437 哈多诺克斯#50 Acid Cloud DOT
  960 hp  4055/15593 gap   8.2 moved v 4.4 t 2.3 (gap +4.2) | near: 哈多诺克斯#50@6->paladin_prot:1071, 阿努巴尔通灵师#884@7->50, 阿努巴尔勇士#878@7->50, 阿努巴尔勇士#903@7->50, 阿努巴尔勇士#891@7->50, 阿努巴尔地穴魔#898@7->50 ... | tank did: hadronox tank leave acid
      960.2 hit    781 哈多诺克斯#50 Leech Poison DOT
  961 hp  3100/15593 gap   9.4 moved v 0.7 t 4.2 (gap +1.4) | near: 哈多诺克斯#50@6->paladin_prot:1071, 阿努巴尔勇士#918@8->shaman_elemental:1075, 阿努巴尔勇士#878@8->50, 阿努巴尔勇士#903@8->50, 阿努巴尔地穴魔#898@8->50, 阿努巴尔勇士#904@8->50 ... | tank did: reach melee
      961.2 hit    955 哈多诺克斯#50 Leech Poison DOT
  962 hp  2318/15593 gap   7.5 moved v 2.7 t 5.8 (gap -2.7) | near: 阿努巴尔勇士#918@6->shaman_elemental:1075, 哈多诺克斯#50@9->paladin_prot:1071, 重生的白骨#931@9->0
      962.2 hit    782 哈多诺克斯#50 Leech Poison DOT
  963 hp  1363/15593 gap   9.4 moved v 2.3 t 1.0 (gap +1.8) | near: 阿努巴尔勇士#918@8->paladin_prot:1071, 重生的白骨#931@9->paladin_prot:1071
      963.2 hit    955 哈多诺克斯#50 Leech Poison DOT
  964 hp   538/15593 gap  10.8 moved v 0.0 t 1.4 (gap +1.4)
      964.2 hit    825 哈多诺克斯#50 Leech Poison DOT
  965 hp     0/13453 gap  10.8 moved v 0.0 t 0.0 (gap -0.0)
      965.2 hit   1372 哈多诺克斯#50 Leech Poison DOT
   damage in window: DOT 哈多诺克斯 Leech Poison 8263 (84%); DOT 哈多诺克斯 Acid Cloud 1437 (15%); TARGETED 重生的白骨 melee 141 (1%)
   gap 10.8 yd at 964 s -> 10.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 8. r4/realm8 989 s (16:29) shaman_elemental:1075

```
== shaman_elemental:1075 died at 989.3 s; tank paladin_prot:1071; window 974.3-989.3 s
  974 hp 12201/16289 gap   6.6 | near: 阿努巴尔地穴魔#928@7->50, 重生的白骨#925@7->paladin_prot:1071, 重生的白骨#931@7->paladin_prot:1071, 阿努巴尔地穴魔#927@7->50, 阿努巴尔通灵师#923@7->50, 阿努巴尔通灵师#922@7->50 ...
  975 hp 12201/16289 gap   6.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#928@7->50, 阿努巴尔地穴魔#927@7->paladin_prot:1071, 重生的白骨#925@7->paladin_prot:1071, 重生的白骨#931@7->paladin_prot:1071, 阿努巴尔通灵师#923@7->50, 阿努巴尔勇士#902@7->50 ... | tank did: avenger's shield
  976 hp 12201/16289 gap   6.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#928@7->paladin_prot:1071, 阿努巴尔地穴魔#927@7->paladin_prot:1071, 重生的白骨#925@7->paladin_prot:1071, 重生的白骨#931@7->paladin_prot:1071, 阿努巴尔通灵师#923@7->50, 阿努巴尔勇士#902@7->50 ...
  977 hp 12201/16289 gap   6.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#928@6->paladin_prot:1071, 阿努巴尔地穴魔#927@7->paladin_prot:1071, 重生的白骨#925@7->paladin_prot:1071, 重生的白骨#931@7->paladin_prot:1071, 阿努巴尔通灵师#923@7->50, 阿努巴尔通灵师#922@8->50 ... | tank did: drop target
  978 hp 12201/16289 gap   6.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#928@5->paladin_prot:1071, 阿努巴尔地穴魔#927@7->paladin_prot:1071, 重生的白骨#925@7->paladin_prot:1071, 重生的白骨#931@7->paladin_prot:1071, 阿努巴尔通灵师#923@7->paladin_prot:1071, 阿努巴尔通灵师#922@8->50 ...
  979 hp 12201/16289 gap   6.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#928@5->paladin_prot:1071, 阿努巴尔地穴魔#927@7->paladin_prot:1071, 重生的白骨#925@7->paladin_prot:1071, 重生的白骨#931@7->paladin_prot:1071, 阿努巴尔通灵师#923@7->paladin_prot:1071, 重生的白骨#944@8->paladin_prot:1071 ...
  980 hp 12201/16289 gap   6.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#928@5->paladin_prot:1071, 阿努巴尔地穴魔#912@6->shaman_elemental:1075, 阿努巴尔地穴魔#927@7->paladin_prot:1071, 重生的白骨#925@7->paladin_prot:1071, 重生的白骨#931@7->paladin_prot:1071, 阿努巴尔通灵师#922@8->50 ... | tank did: holy shield
  981 hp 12201/16289 gap   6.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#912@3->shaman_elemental:1075, 阿努巴尔地穴魔#928@5->paladin_prot:1071, 阿努巴尔地穴魔#927@7->paladin_prot:1071, 重生的白骨#945@9->930, 阿努巴尔通灵师#894@10->50
  982 hp 11920/16289 gap   6.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#912@4->50, 阿努巴尔地穴魔#928@5->50, 阿努巴尔地穴魔#927@7->paladin_prot:1071, 重生的白骨#945@9->930, 阿努巴尔通灵师#894@10->50
      982.0 hit    281 阿努巴尔地穴魔#912 melee TARGETED
  983 hp 11920/16289 gap   6.6 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#912@3->shaman_elemental:1075, 阿努巴尔地穴魔#928@5->50, 阿努巴尔地穴魔#927@7->paladin_prot:1071, 重生的白骨#945@8->50
  984 hp  9430/16289 gap   6.2 moved v 1.3 t 0.8 (gap -0.4) | near: 阿努巴尔地穴魔#912@2->shaman_elemental:1075, 阿努巴尔地穴魔#928@6->50, 阿努巴尔地穴魔#927@7->paladin_prot:1071
      984.2 hit    970 哈多诺克斯#50 Leech Poison DOT
      984.3 hit   1520 哈多诺克斯#50 Acid Cloud DOT
  985 hp  6940/16289 gap   9.8 moved v 0.0 t 4.7 (gap +3.6) | near: 阿努巴尔地穴魔#928@6->50, 阿努巴尔地穴魔#943@6->shaman_elemental:1075, 阿努巴尔地穴魔#927@7->paladin_prot:1071
      985.2 hit    970 哈多诺克斯#50 Leech Poison DOT
      985.3 hit   1520 哈多诺克斯#50 Acid Cloud DOT
      985.5 hit    232 阿努巴尔地穴魔#912 Crushing Webs DOT
  986 hp  4218/16289 gap  10.6 moved v 0.0 t 0.8 (gap +0.7) | near: 阿努巴尔地穴魔#943@6->50, 阿努巴尔地穴魔#928@8->paladin_prot:1071, 阿努巴尔地穴魔#927@10->paladin_prot:1071 | tank did: reach melee
      986.2 hit    970 哈多诺克斯#50 Leech Poison DOT
      986.3 hit   1520 哈多诺克斯#50 Acid Cloud DOT
      986.5 hit    232 阿努巴尔地穴魔#912 Crushing Webs DOT
  987 hp  5258/16289 gap   8.2 moved v 0.0 t 3.1 (gap -2.4) | near: 阿努巴尔地穴魔#943@6->50, 阿努巴尔地穴魔#928@8->paladin_prot:1071, 阿努巴尔勇士#917@9->50, 阿努巴尔地穴魔#927@10->paladin_prot:1071
      987.2 hit    970 哈多诺克斯#50 Leech Poison DOT
      987.3 hit   1520 哈多诺克斯#50 Acid Cloud DOT
      987.5 hit    232 阿努巴尔地穴魔#912 Crushing Webs DOT
  988 hp  2536/16289 gap   8.2 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#943@6->50, 阿努巴尔勇士#917@9->50
      988.2 hit    970 哈多诺克斯#50 Leech Poison DOT
      988.3 hit   1520 哈多诺克斯#50 Acid Cloud DOT
      988.5 hit    232 阿努巴尔地穴魔#912 Crushing Webs DOT
  989 hp     0/14149 gap   8.2 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#943@6->50, 阿努巴尔勇士#948@8->paladin_prot:1071, 阿努巴尔勇士#917@9->50
      989.2 hit    970 哈多诺克斯#50 Leech Poison DOT
      989.3 hit   1520 哈多诺克斯#50 Acid Cloud DOT
   damage in window: DOT 哈多诺克斯 Acid Cloud 9120 (56%); DOT 哈多诺克斯 Leech Poison 5820 (36%); DOT 阿努巴尔地穴魔 Crushing Webs 928 (6%); TARGETED 阿努巴尔地穴魔 melee 281 (2%)
   gap 10.6 yd at 986 s -> 8.2 at death; closed by the victim +0.0 yd, by the tank +2.4 yd
```

### 9. r4/realm8 1010 s (16:50) paladin_prot:1071

```
== paladin_prot:1071 died at 1010.9 s; tank paladin_prot:1071; window 995.9-1010.9 s
  995 hp  2193/28894 gap   0.0 | near: 阿努巴尔勇士#917@3->paladin_prot:1071, 重生的白骨#957@3->50, 哈多诺克斯#50@7->paladin_prot:1071
  996 hp   176/28894 gap   0.0 moved v 1.1 t 1.1 (gap +2.1) | near: 阿努巴尔勇士#917@0->paladin_prot:1071, 哈多诺克斯#50@3->paladin_prot:1071, 重生的白骨#957@4->50, 阿努巴尔勇士#948@9->50, 阿努巴尔勇士#947@9->50, 阿努巴尔地穴魔#926@9->50 | tank did: reach melee
      996.2 hit    686 阿努巴尔勇士#947 Rend DOT
      996.2 hit    645 哈多诺克斯#50 Leech Poison DOT
      996.9 hit      0 哈多诺克斯#50 melee TARGETED
  997 hp 13416/28894 gap   0.0 moved v 5.2 t 5.2 (gap +10.4) | near: 哈多诺克斯#50@2->paladin_prot:1071, 阿努巴尔勇士#917@2->paladin_prot:1071, 阿努巴尔勇士#947@4->50, 阿努巴尔地穴魔#926@4->50, 阿努巴尔勇士#948@4->50, 阿努巴尔地穴魔#955@9->50
      997.2 hit    645 哈多诺克斯#50 Leech Poison DOT
      997.2 hit      0 阿努巴尔勇士#917 melee TARGETED
      997.3 hit     25 哈多诺克斯#50 Acid Cloud DOT
  998 hp 16632/28894 gap   0.0 moved v 7.5 t 7.5 (gap +15.1) | near: 阿努巴尔勇士#917@3->paladin_prot:1071, 阿努巴尔地穴魔#955@5->50, 哈多诺克斯#50@8->paladin_prot:1071
      998.2 hit    806 哈多诺克斯#50 Leech Poison DOT
      998.6 hit    857 阿努巴尔勇士#948 Rend DOT
      998.9 hit    569 哈多诺克斯#50 melee TARGETED
  999 hp 13388/28894 gap   0.0 moved v 6.3 t 6.3 (gap +12.5) | near: 哈多诺克斯#50@2->paladin_prot:1071, 阿努巴尔勇士#917@3->paladin_prot:1071, 阿努巴尔勇士#948@4->50, 阿努巴尔勇士#947@4->50, 阿努巴尔地穴魔#926@4->50, 阿努巴尔地穴魔#954@6->50 ... | tank did: reach melee
      999.2 hit    857 阿努巴尔勇士#947 Rend DOT
      999.2 hit    806 哈多诺克斯#50 Leech Poison DOT
      999.2 hit    155 阿努巴尔勇士#917 melee TARGETED
 1000 hp 12582/28894 gap   0.0 moved v 4.7 t 4.7 (gap +9.5) | near: 阿努巴尔勇士#917@3->paladin_prot:1071, 哈多诺克斯#50@3->paladin_prot:1071, 阿努巴尔勇士#933@4->50, 阿努巴尔地穴魔#955@6->50, 阿努巴尔地穴魔#926@9->50, 阿努巴尔地穴魔#954@10->50 | tank did: hammer of wrath
      1000.2 hit    806 哈多诺克斯#50 Leech Poison DOT
      1000.9 hit   2366 哈多诺克斯#50 melee TARGETED
 1001 hp  9550/28894 gap   0.0 moved v 3.0 t 3.0 (gap +6.0) | near: 阿努巴尔勇士#933@2->50, 阿努巴尔勇士#917@2->50, 哈多诺克斯#50@6->paladin_prot:1071, 阿努巴尔地穴魔#955@8->50
      1001.2 hit    666 哈多诺克斯#50 Leech Poison DOT
      1001.6 hit    686 阿努巴尔勇士#948 Rend DOT
 1002 hp  8178/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#933@2->paladin_prot:1071, 哈多诺克斯#50@6->paladin_prot:1071, 阿努巴尔地穴魔#955@8->50 | tank did: tank assist
      1002.2 hit    686 阿努巴尔勇士#947 Rend DOT
      1002.9 hit    409 哈多诺克斯#50 melee TARGETED
 1003 hp  7769/28894 gap   0.0 moved v 4.0 t 4.0 (gap +8.0) | near: 阿努巴尔勇士#964@1->paladin_prot:1071, 阿努巴尔勇士#933@2->paladin_prot:1071, 阿努巴尔地穴魔#955@4->50, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#963@9->50, 阿努巴尔地穴魔#954@9->50 ...
 1004 hp  7388/28894 gap   0.0 moved v 1.7 t 1.7 (gap +3.4) | near: 阿努巴尔勇士#964@1->paladin_prot:1071, 阿努巴尔地穴魔#955@2->paladin_prot:1071, 哈多诺克斯#50@2->paladin_prot:1071, 阿努巴尔勇士#933@2->paladin_prot:1071, 阿努巴尔勇士#963@7->50, 阿努巴尔地穴魔#954@8->50 | tank did: reach melee
      1004.3 hit    174 阿努巴尔勇士#933 melee TARGETED
      1004.3 hit    207 阿努巴尔勇士#964 melee TARGETED
      1004.6 hit    686 阿努巴尔勇士#948 Rend DOT
      1004.9 hit   1334 哈多诺克斯#50 melee TARGETED
 1005 hp  7924/28894 gap   0.0 moved v 0.3 t 0.3 (gap +0.6) | near: 阿努巴尔勇士#933@1->paladin_prot:1071, 阿努巴尔勇士#964@2->paladin_prot:1071, 阿努巴尔地穴魔#955@2->paladin_prot:1071, 哈多诺克斯#50@2->paladin_prot:1071, 阿努巴尔勇士#963@6->50, 阿努巴尔地穴魔#954@7->50
      1005.2 hit    686 阿努巴尔勇士#947 Rend DOT
      1005.4 hit    188 阿努巴尔地穴魔#955 Crushing Webs DOT
 1006 hp 10662/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#933@1->paladin_prot:1071, 阿努巴尔勇士#964@2->paladin_prot:1071, 阿努巴尔地穴魔#955@2->paladin_prot:1071, 哈多诺克斯#50@2->paladin_prot:1071, 阿努巴尔勇士#963@6->50, 阿努巴尔地穴魔#954@7->50
      1006.3 hit    316 阿努巴尔勇士#933 melee TARGETED
      1006.4 hit    352 阿努巴尔地穴魔#955 Crushing Webs DOT
      1006.9 hit   3365 哈多诺克斯#50 melee TARGETED
 1007 hp  6945/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#933@1->paladin_prot:1071, 阿努巴尔勇士#964@2->paladin_prot:1071, 阿努巴尔地穴魔#955@2->paladin_prot:1071, 哈多诺克斯#50@2->paladin_prot:1071, 阿努巴尔勇士#963@6->50, 阿努巴尔地穴魔#954@7->50
      1007.4 hit    282 阿努巴尔地穴魔#955 Crushing Webs DOT
 1008 hp  8709/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#933@1->paladin_prot:1071, 阿努巴尔勇士#964@2->paladin_prot:1071, 阿努巴尔地穴魔#955@2->paladin_prot:1071, 阿努巴尔地穴魔#954@4->paladin_prot:1071, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#963@6->50 | tank did: tank assist
      1008.2 hit    645 哈多诺克斯#50 Leech Poison DOT
      1008.3 hit    263 阿努巴尔勇士#933 melee TARGETED
      1008.3 hit    288 阿努巴尔勇士#964 melee TARGETED
      1008.4 hit    282 阿努巴尔地穴魔#955 Crushing Webs DOT
      1008.9 hit   3251 哈多诺克斯#50 melee TARGETED
 1009 hp  4531/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#933@1->paladin_prot:1071, 阿努巴尔勇士#964@2->paladin_prot:1071, 阿努巴尔地穴魔#955@2->paladin_prot:1071, 阿努巴尔地穴魔#954@3->paladin_prot:1071, 哈多诺克斯#50@4->paladin_prot:1071
      1009.2 hit    645 哈多诺克斯#50 Leech Poison DOT
      1009.4 hit    282 阿努巴尔地穴魔#955 Crushing Webs DOT
 1010 hp  3019/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#933@1->paladin_prot:1071, 阿努巴尔勇士#964@2->paladin_prot:1071, 阿努巴尔地穴魔#955@2->paladin_prot:1071, 阿努巴尔地穴魔#954@3->paladin_prot:1071, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔地穴魔#941@9->50 | tank did: hand of reckoning
      1010.2 hit    645 哈多诺克斯#50 Leech Poison DOT
      1010.3 hit    296 阿努巴尔勇士#933 melee TARGETED
      1010.3 hit    289 阿努巴尔勇士#964 melee TARGETED
      1010.4 hit    282 阿努巴尔地穴魔#955 Crushing Webs DOT
      1010.5 hit   1029 阿努巴尔勇士#964 Rend DOT
      1010.9 hit    279 阿努巴尔地穴魔#954 melee TARGETED
      1010.9 hit   4200 哈多诺克斯#50 melee TARGETED
   damage in window: TARGETED 哈多诺克斯 melee 15494 (49%); DOT 哈多诺克斯 Leech Poison 6309 (20%); DOT 阿努巴尔勇士 Rend 6173 (19%); TARGETED 阿努巴尔勇士 melee 1988 (6%); DOT 阿努巴尔地穴魔 Crushing Webs 1668 (5%); TARGETED 阿努巴尔地穴魔 melee 279 (1%); DOT 哈多诺克斯 Acid Cloud 25 (0%)
   gap 0.0 yd at 995 s -> 0.0 at death; closed by the victim -33.8 yd, by the tank -33.8 yd
```

### 10. r4/realm8 1014 s (16:54) priest_disc:1072

```
== priest_disc:1072 died at 1014.9 s; tank paladin_prot:1071; window 999.9-1014.9 s
  999 hp  8226/16110 gap   7.2 | near: 阿努巴尔地穴魔#954@4->50, 阿努巴尔地穴魔#955@5->50, 阿努巴尔地穴魔#926@6->50, 哈多诺克斯#50@7->paladin_prot:1071, 阿努巴尔勇士#947@7->50, 阿努巴尔勇士#948@8->50 ... | tank did: reach melee
 1000 hp  7266/16110 gap   9.9 moved v 0.0 t 4.7 (gap +2.6) | near: 阿努巴尔地穴魔#954@4->50, 阿努巴尔地穴魔#955@5->50, 阿努巴尔地穴魔#926@6->50, 哈多诺克斯#50@7->paladin_prot:1071, 阿努巴尔勇士#917@8->paladin_prot:1071 | tank did: hammer of wrath
      1000.2 hit    960 哈多诺克斯#50 Leech Poison DOT
 1001 hp  6306/16110 gap  12.2 moved v 0.0 t 3.0 (gap +2.3) | near: 阿努巴尔地穴魔#954@4->50, 阿努巴尔地穴魔#955@5->50, 阿努巴尔地穴魔#926@6->50, 哈多诺克斯#50@7->paladin_prot:1071
      1001.2 hit    960 哈多诺克斯#50 Leech Poison DOT
 1002 hp  5000/16110 gap  12.2 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#954@4->50, 阿努巴尔勇士#964@5->priest_disc:1072, 阿努巴尔地穴魔#955@5->50, 阿努巴尔地穴魔#926@6->50, 哈多诺克斯#50@7->paladin_prot:1071, 阿努巴尔勇士#963@10->priest_disc:1072 | tank did: tank assist
      1002.2 hit    960 哈多诺克斯#50 Leech Poison DOT
      1002.3 hit    346 阿努巴尔勇士#964 melee TARGETED
 1003 hp  4040/16110 gap   7.5 moved v 1.3 t 4.0 (gap -4.6) | near: 阿努巴尔勇士#963@4->50, 阿努巴尔地穴魔#955@4->50, 阿努巴尔地穴魔#954@5->50, 阿努巴尔勇士#964@7->paladin_prot:1071, 阿努巴尔地穴魔#926@7->50, 哈多诺克斯#50@7->paladin_prot:1071 ...
      1003.2 hit    960 哈多诺克斯#50 Leech Poison DOT
 1004 hp  3080/16110 gap   5.6 moved v 3.7 t 1.7 (gap -2.7) | near: 阿努巴尔地穴魔#955@4->paladin_prot:1071, 阿努巴尔勇士#964@5->paladin_prot:1071, 阿努巴尔勇士#963@7->50, 阿努巴尔勇士#933@7->paladin_prot:1071, 哈多诺克斯#50@7->paladin_prot:1071, 阿努巴尔地穴魔#954@8->50 | tank did: reach melee
      1004.2 hit    960 哈多诺克斯#50 Leech Poison DOT
 1005 hp  5268/16110 gap   5.5 moved v 0.0 t 0.3 (gap -0.1) | near: 阿努巴尔地穴魔#955@4->paladin_prot:1071, 阿努巴尔勇士#964@5->paladin_prot:1071, 阿努巴尔勇士#933@6->paladin_prot:1071, 阿努巴尔勇士#963@7->50, 哈多诺克斯#50@7->paladin_prot:1071, 阿努巴尔地穴魔#954@8->50
      1005.2 hit    960 哈多诺克斯#50 Leech Poison DOT
 1006 hp  5268/16110 gap   5.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#955@4->paladin_prot:1071, 阿努巴尔勇士#964@5->paladin_prot:1071, 阿努巴尔勇士#933@6->paladin_prot:1071, 阿努巴尔勇士#963@7->50, 哈多诺克斯#50@7->paladin_prot:1071, 阿努巴尔地穴魔#954@8->50
 1007 hp  5268/16110 gap   5.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#955@4->paladin_prot:1071, 阿努巴尔勇士#964@5->paladin_prot:1071, 阿努巴尔勇士#933@6->paladin_prot:1071, 阿努巴尔勇士#963@7->50, 哈多诺克斯#50@7->paladin_prot:1071, 阿努巴尔地穴魔#954@8->50
 1008 hp  7456/16110 gap   5.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#955@4->paladin_prot:1071, 阿努巴尔勇士#964@5->paladin_prot:1071, 阿努巴尔地穴魔#954@6->paladin_prot:1071, 阿努巴尔勇士#933@6->paladin_prot:1071, 阿努巴尔勇士#963@7->50, 哈多诺克斯#50@9->paladin_prot:1071 | tank did: tank assist
      1008.2 hit    960 哈多诺克斯#50 Leech Poison DOT
 1009 hp  6496/16110 gap   5.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#955@4->paladin_prot:1071, 阿努巴尔勇士#964@5->paladin_prot:1071, 阿努巴尔地穴魔#954@6->paladin_prot:1071, 阿努巴尔勇士#933@6->paladin_prot:1071, 哈多诺克斯#50@9->paladin_prot:1071
      1009.2 hit    960 哈多诺克斯#50 Leech Poison DOT
 1010 hp  5536/16110 gap   5.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#955@4->paladin_prot:1071, 阿努巴尔勇士#964@5->paladin_prot:1071, 阿努巴尔地穴魔#954@6->paladin_prot:1071, 阿努巴尔勇士#933@6->paladin_prot:1071, 哈多诺克斯#50@9->paladin_prot:1071 | tank did: hand of reckoning
      1010.2 hit    960 哈多诺克斯#50 Leech Poison DOT
 1011 hp  5536/16110 gap   8.1 moved v 0.0 t 2.9 (gap +2.6) | near: 阿努巴尔地穴魔#955@5->50, 阿努巴尔勇士#964@6->50, 阿努巴尔地穴魔#954@6->50, 阿努巴尔勇士#933@6->50, 阿努巴尔地穴魔#970@9->priest_disc:1072, 哈多诺克斯#50@9->954
      1011.8 hit    328 阿努巴尔地穴魔#970 melee TARGETED
 1012 hp  5208/16110 gap   8.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#970@2->shaman_elemental:1075, 阿努巴尔地穴魔#954@5->50, 阿努巴尔地穴魔#955@5->50, 阿努巴尔勇士#964@6->50, 阿努巴尔勇士#933@6->50, 哈多诺克斯#50@8->priest_disc:1072
      1012.9 hit   4127 哈多诺克斯#50 melee TARGETED
 1013 hp  1081/16110 gap   8.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#954@5->50, 阿努巴尔地穴魔#955@5->50, 阿努巴尔勇士#964@6->50, 阿努巴尔勇士#933@6->50, 阿努巴尔地穴魔#969@7->50, 哈多诺克斯#50@8->priest_disc:1072
 1014 hp  1081/16110 gap   8.1 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#954@5->50, 阿努巴尔地穴魔#955@5->50, 阿努巴尔勇士#964@6->50, 阿努巴尔勇士#933@6->50, 阿努巴尔地穴魔#969@7->50, 哈多诺克斯#50@8->priest_disc:1072
      1014.9 hit   5209 哈多诺克斯#50 melee TARGETED
   damage in window: TARGETED 哈多诺克斯 melee 9336 (50%); DOT 哈多诺克斯 Leech Poison 8640 (46%); TARGETED 阿努巴尔勇士 melee 346 (2%); TARGETED 阿努巴尔地穴魔 melee 328 (2%)
   gap 12.2 yd at 1001 s -> 8.1 at death; closed by the victim +2.0 yd, by the tank +2.7 yd
```

### 11. r4/realm8 1019 s (16:59) shaman_elemental:1075

```
== shaman_elemental:1075 died at 1019.3 s; tank paladin_prot:1071; window 1004.3-1019.3 s
 1004 hp  4419/14149 gap  19.6 | tank did: reach melee
 1005 hp  4419/14149 gap  19.4 moved v 0.0 t 0.3 (gap -0.2)
 1006 hp  4419/14149 gap  19.4 moved v 0.0 t 0.0 (gap -0.0)
 1007 hp  4419/14149 gap  19.4 moved v 0.0 t 0.0 (gap -0.0)
 1008 hp  4419/14149 gap  19.4 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1009 hp  4419/14149 gap  18.4 moved v 1.3 t 0.0 (gap -1.0) | near: 阿努巴尔勇士#963@8->shaman_elemental:1075
      1009.7 hit    284 阿努巴尔勇士#963 melee TARGETED
 1010 hp  4135/14149 gap  18.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#963@3->paladin_prot:1071 | tank did: hand of reckoning
 1011 hp  4135/14149 gap  17.7 moved v 0.0 t 2.9 (gap -0.7) | near: 阿努巴尔勇士#963@4->shaman_elemental:1075
      1011.7 hit    241 阿努巴尔勇士#963 melee TARGETED
 1012 hp  3894/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#963@2->shaman_elemental:1075
 1013 hp  7822/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#963@2->shaman_elemental:1075, 阿努巴尔地穴魔#941@5->shaman_elemental:1075
      1013.4 hit    278 阿努巴尔地穴魔#941 melee TARGETED
      1013.7 hit    287 阿努巴尔勇士#963 melee TARGETED
 1014 hp  7257/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#941@3->shaman_elemental:1075
 1015 hp  7257/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#941@3->shaman_elemental:1075
      1015.4 hit    232 阿努巴尔地穴魔#941 melee TARGETED
 1016 hp  7025/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#941@3->shaman_elemental:1075, 阿努巴尔地穴魔#970@3->shaman_elemental:1075, 哈多诺克斯#50@8->shaman_elemental:1075
      1016.9 hit   5573 哈多诺克斯#50 melee TARGETED
 1017 hp  1452/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#941@3->shaman_elemental:1075, 阿努巴尔地穴魔#970@3->shaman_elemental:1075, 哈多诺克斯#50@8->shaman_elemental:1075
 1018 hp  1174/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#946@5->shaman_elemental:1075, 阿努巴尔地穴魔#941@5->50, 阿努巴尔地穴魔#970@5->shaman_elemental:1075, 哈多诺克斯#50@8->shaman_elemental:1075, 阿努巴尔勇士#964@8->50, 阿努巴尔勇士#974@8->50 ...
      1018.3 hit    278 阿努巴尔勇士#946 melee TARGETED
      1018.4 hit    268 阿努巴尔地穴魔#970 melee TARGETED
      1019.0 hit    240 阿努巴尔地穴魔#941 Crushing Webs DOT
 1019 hp  1174/14149 gap  17.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#946@5->shaman_elemental:1075, 阿努巴尔地穴魔#941@5->50, 阿努巴尔地穴魔#970@5->shaman_elemental:1075, 哈多诺克斯#50@8->shaman_elemental:1075, 阿努巴尔勇士#964@8->50, 阿努巴尔勇士#974@8->50 ...
      1019.3 hit   1440 哈多诺克斯#50 Acid Cloud DOT
   damage in window: TARGETED 哈多诺克斯 melee 5573 (61%); DOT 哈多诺克斯 Acid Cloud 1440 (16%); TARGETED 阿努巴尔勇士 melee 1090 (12%); TARGETED 阿努巴尔地穴魔 melee 778 (9%); DOT 阿努巴尔地穴魔 Crushing Webs 240 (3%)
   gap 19.6 yd at 1004 s -> 17.7 at death; closed by the victim +1.0 yd, by the tank +0.9 yd
```

