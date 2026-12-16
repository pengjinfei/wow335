# 死亡表：docs/investigations/an-regress-2026-12-16/a2

8 场，8 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | a2/realm3 | 157 s (2:37) | priest_disc:1072 | pack 204 1xAnub'ar Warrior, 1xAnub'ar Skirmisher, 1xAnub'ar Webspinner (18 yd) | damage in window: TARGETED 阿努巴尔散兵 melee 21489 (57%); TARGETED 阿努巴尔散兵 Backstab 12953 (35%); DOT 看守者希尔希克 Poison Spray 3087 (8%)<br>gap 34.9 yd at 148 s -> 21.0 at death; closed by the victim +13.5 yd, by the tank +0.5 yd | replay/a2-realm3.html#t=154 ([截图](replay/a2-realm3-154.png)) | 237 组取消等待，牧师前迎后被锁定，转身回跑吃 12953 背刺 | 验证 237 stay=1 |
| 2 | a2/realm3 | 947 s (15:47) | paladin_prot:1071 | pack 720 12xAnub'ar Brood Keeper (30 yd) | damage in window: TARGETED 哈多诺克斯 melee 11389 (65%); DOT 哈多诺克斯 Leech Poison 3285 (19%); DOT 阿努巴尔勇士 Rend 2251 (13%); TARGETED 阿努巴尔地穴魔 melee 244 (1%); TARGETED 阿努巴尔勇士 melee 227 (1%); TARGETED 阿努巴尔通灵师 melee 185 (1%)<br>gap 0.0 yd at 932 s -> 0.0 at death; closed by the victim -6.9 yd, by the tank -6.9 yd | replay/a2-realm3.html#t=944 ([截图](replay/a2-realm3-944.png)) | 516 秒走向门怪，残留奉献 533.338 截停王，持续增援耗尽治疗后普攻、毒和流血倒坦 | 440 拉回南侧，646 等织网再接，查门怪长尾 |
| 3 | a2/realm3 | 951 s (15:51) | mage_fire:1074 | pack 720 12xAnub'ar Brood Keeper (6 yd) | damage in window: TARGETED 哈多诺克斯 melee 5600 (71%); DOT 哈多诺克斯 Leech Poison 2318 (29%)<br>gap 29.2 yd at 936 s -> 26.7 at death; closed by the victim +0.0 yd, by the tank +2.5 yd | replay/a2-realm3.html#t=948 ([截图](replay/a2-realm3-948.png)) | 同一截停，倒坦后王追向远处法师，毒加普攻 5600 收尾 | 440 拉回南侧，646 等织网再接，查门怪长尾 |
| 4 | a2/realm3 | 953 s (15:53) | rogue_assassination:1073 | pack 720 12xAnub'ar Brood Keeper (33 yd) | damage in window: DOT 哈多诺克斯 Leech Poison 7288 (61%); DOT 阿努巴尔勇士 Rend 3970 (33%); DOT 哈多诺克斯 Acid Cloud 492 (4%); ? 重生的白骨 melee 140 (1%); TARGETED 重生的白骨 melee 0 (0%)<br>gap 6.0 yd at 939 s -> 3.0 at death; closed by the victim +1.4 yd, by the tank -2.0 yd | replay/a2-realm3.html#t=950 ([截图](replay/a2-realm3-950.png)) | 同一截停，增援撕裂 3970 和吸血毒 7288 持续至倒坦后 | 440 拉回南侧，646 等织网再接，查门怪长尾 |
| 5 | a2/realm3 | 954 s (15:54) | priest_disc:1072 | pack 720 12xAnub'ar Brood Keeper (4 yd) | damage in window: DOT 哈多诺克斯 Acid Cloud 4338 (48%); TARGETED 哈多诺克斯 melee 4320 (48%); TARGETED 阿努巴尔勇士 melee 310 (3%); DOT 阿努巴尔地穴魔 Crushing Webs 0 (0%)<br>gap 29.1 yd at 946 s -> 25.9 at death; closed by the victim +3.2 yd, by the tank +0.0 yd | replay/a2-realm3.html#t=951 ([截图](replay/a2-realm3-951.png)) | 同一截停，空蓝后酸云 4338 加王普攻 4320 | 440 拉回南侧，646 等织网再接，查门怪长尾 |
| 6 | a2/realm3 | 957 s (15:57) | shaman_elemental:1075 | pack 720 12xAnub'ar Brood Keeper (7 yd) | damage in window: DOT 哈多诺克斯 Acid Cloud 4474 (52%); TARGETED 哈多诺克斯 melee 3564 (41%); TARGETED 重生的白骨 melee 334 (4%); TARGETED 阿努巴尔地穴魔 melee 247 (3%)<br>gap 27.2 yd at 946 s -> 22.9 at death; closed by the victim +4.3 yd, by the tank +0.0 yd | replay/a2-realm3.html#t=954 ([截图](replay/a2-realm3-954.png)) | 同一截停，酸云 4474 和王普攻 3564 后小怪收尾 | 440 拉回南侧，646 等织网再接，查门怪长尾 |
| 7 | a2/realm5 | 874 s (14:34) | rogue_assassination:1073 | boss 800 1xAnub'arak (19 yd) | damage in window: CAST 阿努巴拉克 Pound 33322 (99%); TARGETED 腐尸甲虫 melee 463 (1%)<br>gap 22.4 yd at 873 s -> 21.3 at death; closed by the victim +1.0 yd, by the tank +0.0 yd | replay/a2-realm5.html#t=871 ([截图](replay/a2-realm5-871.png)) | 读条未完就两次 reach melee 回正面，874.473 命中 33322 | 59433 读条期非坦不追击，查 pound.py |
| 8 | a2/realm6 | 142 s (2:22) | rogue_assassination:1073 | pack 204 1xAnub'ar Warrior, 1xAnub'ar Skirmisher, 1xAnub'ar Webspinner (9 yd) | damage in window: TARGETED 阿努巴尔散兵 melee 14184 (66%); SPLASH 阿努巴尔暗影法师 Shadow Nova 3596 (17%); DOT 看守者希尔希克 Poison Spray 3573 (17%)<br>gap 41.6 yd at 136 s -> 35.9 at death; closed by the victim +5.7 yd, by the tank +0.0 yd | replay/a2-realm6.html#t=139 ([截图](replay/a2-realm6-139.png)) | 237 组取消等待，盗贼前迎后在离坦克 35.9 码处独吃锁定、毒和新星 | 验证 237 stay=1 |

## 逐次倒推

### 1. a2/realm3 157 s (2:37) priest_disc:1072

```
== priest_disc:1072 died at 157.9 s; tank paladin_prot:1071; window 142.9-157.9 s
  142 hp 17050/17050 gap  16.0 | near: World Trigger#74@8->0 | tank did: pull action
  143 hp 17050/17050 gap   7.6 moved v 7.6 t 0.9 (gap -8.4) | near: World Trigger#74@5->0
  144 hp 17050/17050 gap   4.4 moved v 4.0 t 8.0 (gap -11.1) | near: World Trigger#74@7->0
  145 hp 17050/17050 gap  12.5 moved v 0.0 t 8.1 (gap +8.1) | near: World Trigger#74@7->0
  146 hp 17050/17050 gap  20.6 moved v 0.0 t 8.1 (gap +8.1) | near: 看守者希尔希克#52@3->paladin_prot:1071, World Trigger#74@7->0
  147 hp 17050/17050 gap  28.5 moved v 0.0 t 8.0 (gap +8.0) | near: 看守者希尔希克#52@7->paladin_prot:1071, World Trigger#74@7->0, 阿努巴尔散兵#54@9->paladin_prot:1071
  148 hp 17050/17050 gap  34.9 moved v 0.2 t 6.7 (gap +6.3) | near: 阿努巴尔散兵#54@4->paladin_prot:1071, World Trigger#74@7->0
      148.8 hit   4270 阿努巴尔散兵#54 melee TARGETED
  149 hp 14070/17050 gap  32.8 moved v 4.5 t 6.9 (gap -2.2) | near: 阿努巴尔散兵#54@3->priest_disc:1072, World Trigger#74@5->0
  150 hp 14070/17050 gap  30.1 moved v 0.3 t 5.1 (gap -2.8) | near: 阿努巴尔散兵#54@2->priest_disc:1072, World Trigger#74@5->0
      150.1 hit      0 阿努巴尔散兵#54 melee TARGETED
  151 hp 14070/17050 gap  29.6 moved v 0.2 t 0.8 (gap -0.5) | near: 阿努巴尔散兵#54@3->priest_disc:1072, World Trigger#74@5->0 | tank did: holy shield
      151.4 hit   3832 阿努巴尔散兵#54 melee TARGETED
  152 hp 14960/17050 gap  25.2 moved v 4.5 t 0.0 (gap -4.4) | near: 阿努巴尔散兵#54@3->priest_disc:1072, World Trigger#74@7->0
      152.8 hit   3660 阿努巴尔散兵#54 melee TARGETED
  153 hp 11300/17050 gap  24.8 moved v 0.3 t 0.0 (gap -0.3) | near: 阿努巴尔散兵#54@2->priest_disc:1072, World Trigger#74@7->0
      153.6 hit   3087 看守者希尔希克#52 Poison Spray DOT
  154 hp 11222/17050 gap  24.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔散兵#54@2->priest_disc:1072, World Trigger#74@7->0
      154.1 hit   4258 阿努巴尔散兵#54 melee TARGETED
  155 hp 16555/17050 gap  24.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔散兵#54@2->priest_disc:1072, World Trigger#74@7->0
      155.5 hit   3017 阿努巴尔散兵#54 melee TARGETED
  156 hp 13538/17050 gap  24.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔散兵#54@2->priest_disc:1072, World Trigger#74@7->0
      156.6 hit  12953 阿努巴尔散兵#54 Backstab TARGETED
  157 hp   585/17050 gap  21.0 moved v 3.9 t 0.0 (gap -3.8) | near: 阿努巴尔散兵#54@2->priest_disc:1072
      157.9 hit   2452 阿努巴尔散兵#54 melee TARGETED
   damage in window: TARGETED 阿努巴尔散兵 melee 21489 (57%); TARGETED 阿努巴尔散兵 Backstab 12953 (35%); DOT 看守者希尔希克 Poison Spray 3087 (8%)
   gap 34.9 yd at 148 s -> 21.0 at death; closed by the victim +13.5 yd, by the tank +0.5 yd
```

### 2. a2/realm3 947 s (15:47) paladin_prot:1071

```
== paladin_prot:1071 died at 947.3 s; tank paladin_prot:1071; window 932.3-947.3 s
  932 hp 11252/26874 gap   0.0 | near: 阿努巴尔地穴魔#909@2->50, 阿努巴尔勇士#916@2->50, 哈多诺克斯#50@3->paladin_prot:1071, 阿努巴尔地穴魔#899@4->50, 阿努巴尔勇士#902@4->50, 阿努巴尔勇士#915@6->50 ...
      932.3 hit      0 哈多诺克斯#50 melee TARGETED
  933 hp 11252/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#909@2->50, 阿努巴尔勇士#902@3->50, 阿努巴尔地穴魔#899@4->50, 阿努巴尔通灵师#905@4->50, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#915@6->50 ...
  934 hp 11252/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#909@2->50, 阿努巴尔勇士#902@3->50, 阿努巴尔地穴魔#899@4->50, 阿努巴尔通灵师#905@4->50, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#915@6->50
      934.4 hit    857 阿努巴尔勇士#916 Rend DOT
  935 hp 10395/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#902@3->50, 阿努巴尔地穴魔#899@4->50, 阿努巴尔通灵师#905@4->50, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#915@6->50 | tank did: drop target
  936 hp  7839/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#902@3->50, 阿努巴尔地穴魔#899@4->50, 阿努巴尔通灵师#905@4->50, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#915@6->50
      936.3 hit   2556 哈多诺克斯#50 melee TARGETED
  937 hp  7839/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#902@2->paladin_prot:1071, 阿努巴尔地穴魔#899@4->50, 阿努巴尔通灵师#905@4->paladin_prot:1071, 阿努巴尔勇士#914@4->50, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#915@8->50
      937.4 hit    686 阿努巴尔勇士#916 Rend DOT
  938 hp  4689/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#914@2->50, 阿努巴尔勇士#902@2->paladin_prot:1071, 阿努巴尔地穴魔#899@4->50, 阿努巴尔通灵师#905@4->paladin_prot:1071, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#915@8->50
      938.3 hit   2464 哈多诺克斯#50 melee TARGETED
      938.5 hit    645 哈多诺克斯#50 Leech Poison DOT
  939 hp  7192/26874 gap   0.0 moved v 4.1 t 4.1 (gap +8.1) | near: 哈多诺克斯#50@1->paladin_prot:1071, 阿努巴尔勇士#902@2->paladin_prot:1071, 阿努巴尔地穴魔#899@3->paladin_prot:1071, 阿努巴尔勇士#914@4->50, 阿努巴尔勇士#915@4->50, 阿努巴尔通灵师#905@7->paladin_prot:1071 | tank did: righteous defense on party
      939.5 hit    645 哈多诺克斯#50 Leech Poison DOT
      939.6 hit    244 阿努巴尔地穴魔#899 melee TARGETED
  940 hp  6823/26874 gap   0.0 moved v 1.1 t 1.1 (gap +2.2) | near: 阿努巴尔勇士#902@1->paladin_prot:1071, 哈多诺克斯#50@1->paladin_prot:1071, 阿努巴尔地穴魔#899@2->paladin_prot:1071, 阿努巴尔勇士#915@3->50, 阿努巴尔勇士#914@5->50, 阿努巴尔通灵师#905@8->paladin_prot:1071
      940.0 hit    227 阿努巴尔勇士#902 melee TARGETED
      940.3 hit   2401 哈多诺克斯#50 melee TARGETED
      940.4 hit    708 阿努巴尔勇士#916 Rend DOT
      940.5 hit    665 哈多诺克斯#50 Leech Poison DOT
  941 hp  5450/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 哈多诺克斯#50@1->paladin_prot:1071, 阿努巴尔勇士#902@1->paladin_prot:1071, 阿努巴尔地穴魔#899@2->paladin_prot:1071, 阿努巴尔勇士#914@5->50, 阿努巴尔地穴魔#921@6->paladin_prot:1071, 阿努巴尔地穴魔#922@6->50 ...
      941.5 hit    665 哈多诺克斯#50 Leech Poison DOT
  942 hp  3856/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 哈多诺克斯#50@1->paladin_prot:1071, 阿努巴尔勇士#902@1->paladin_prot:1071, 阿努巴尔地穴魔#899@2->50, 重生的白骨#929@2->rogue_assassination:1073, 阿努巴尔地穴魔#921@3->paladin_prot:1071, 阿努巴尔勇士#914@5->50 ...
      942.3 hit    929 哈多诺克斯#50 melee TARGETED
      942.5 hit    665 哈多诺克斯#50 Leech Poison DOT
  943 hp  3191/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#902@1->paladin_prot:1071, 重生的白骨#929@2->rogue_assassination:1073, 阿努巴尔地穴魔#921@3->50, 阿努巴尔地穴魔#922@4->50, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#914@5->50 ... | tank did: stoneform
  944 hp   880/26874 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#902@1->paladin_prot:1071, 重生的白骨#929@2->rogue_assassination:1073, 阿努巴尔地穴魔#921@3->50, 阿努巴尔地穴魔#922@4->50, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#914@5->50 ...
      944.3 hit   2311 哈多诺克斯#50 melee TARGETED
  945 hp   880/26874 gap   0.0 moved v 0.3 t 0.3 (gap +0.5) | near: 阿努巴尔地穴魔#921@2->paladin_prot:1071, 阿努巴尔地穴魔#922@3->paladin_prot:1071, 阿努巴尔勇士#902@3->paladin_prot:1071, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔勇士#914@4->50, 阿努巴尔通灵师#917@5->paladin_prot:1071 ...
      945.7 hit    185 阿努巴尔通灵师#918 melee TARGETED
  946 hp   695/26874 gap   0.0 moved v 1.5 t 1.5 (gap +2.9) | near: 阿努巴尔地穴魔#922@1->paladin_prot:1071, 阿努巴尔勇士#902@1->paladin_prot:1071, 阿努巴尔地穴魔#921@2->paladin_prot:1071, 哈多诺克斯#50@3->paladin_prot:1071, 阿努巴尔勇士#914@3->50, 阿努巴尔勇士#924@3->50 ...
  947 hp     0/24524 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#924@1->50, 阿努巴尔地穴魔#922@1->50, 阿努巴尔勇士#914@1->50, 阿努巴尔地穴魔#921@2->50, 阿努巴尔通灵师#905@3->50, 阿努巴尔通灵师#917@3->50 ...
      947.3 hit    728 哈多诺克斯#50 melee TARGETED
   damage in window: TARGETED 哈多诺克斯 melee 11389 (65%); DOT 哈多诺克斯 Leech Poison 3285 (19%); DOT 阿努巴尔勇士 Rend 2251 (13%); TARGETED 阿努巴尔地穴魔 melee 244 (1%); TARGETED 阿努巴尔勇士 melee 227 (1%); TARGETED 阿努巴尔通灵师 melee 185 (1%)
   gap 0.0 yd at 932 s -> 0.0 at death; closed by the victim -6.9 yd, by the tank -6.9 yd
```

### 3. a2/realm3 951 s (15:51) mage_fire:1074

```
== mage_fire:1074 died at 951.5 s; tank paladin_prot:1071; window 936.5-951.5 s
  936 hp  3190/15593 gap  29.2
  937 hp  3190/15593 gap  29.2 moved v 0.0 t 0.0 (gap -0.0)
  938 hp  3190/15593 gap  29.2 moved v 0.0 t 0.0 (gap -0.0)
  939 hp  3190/15593 gap  25.8 moved v 0.0 t 4.1 (gap -3.4) | tank did: righteous defense on party
  940 hp  3190/15593 gap  24.9 moved v 0.0 t 1.1 (gap -0.9)
  941 hp  3190/15593 gap  24.9 moved v 0.0 t 0.0 (gap -0.0)
  942 hp  7228/15593 gap  24.9 moved v 0.0 t 0.0 (gap -0.0)
  943 hp  7228/15593 gap  24.9 moved v 0.0 t 0.0 (gap -0.0) | tank did: stoneform
  944 hp  7228/15593 gap  24.9 moved v 0.0 t 0.0 (gap -0.0)
  945 hp  7228/15593 gap  25.2 moved v 0.0 t 0.3 (gap +0.3)
  946 hp  7228/15593 gap  26.7 moved v 0.0 t 1.5 (gap +1.5)
  947 hp  7228/15593 gap  26.7 moved v 0.0 t 0.0 (gap -0.0)
  948 hp  7228/15593 gap  26.7 moved v 0.0 t 0.0 (gap -0.0)
  949 hp  7228/15593 gap  26.7 moved v 0.0 t 0.0 (gap -0.0)
      949.5 hit   5600 哈多诺克斯#50 melee TARGETED
  950 hp  1628/15593 gap  26.7 moved v 0.0 t 0.0 (gap -0.0) | near: 哈多诺克斯#50@8->mage_fire:1074
      950.5 hit    987 哈多诺克斯#50 Leech Poison DOT
  951 hp   641/15593 gap  26.7 moved v 0.0 t 0.0 (gap -0.0) | near: 哈多诺克斯#50@8->mage_fire:1074
      951.5 hit   1331 哈多诺克斯#50 Leech Poison DOT
   damage in window: TARGETED 哈多诺克斯 melee 5600 (71%); DOT 哈多诺克斯 Leech Poison 2318 (29%)
   gap 29.2 yd at 936 s -> 26.7 at death; closed by the victim +0.0 yd, by the tank +2.5 yd
```

### 4. a2/realm3 953 s (15:53) rogue_assassination:1073

```
== rogue_assassination:1073 died at 953.7 s; tank paladin_prot:1071; window 938.7-953.7 s
  938 hp  1086/18524 gap   3.3 | near: 阿努巴尔地穴魔#899@1->50, 阿努巴尔勇士#902@1->paladin_prot:1071, 阿努巴尔通灵师#905@2->paladin_prot:1071, 阿努巴尔勇士#914@2->50, 哈多诺克斯#50@6->paladin_prot:1071, 阿努巴尔勇士#915@10->50
  939 hp  3264/18524 gap   6.0 moved v 0.0 t 4.1 (gap +2.6) | near: 阿努巴尔通灵师#905@2->paladin_prot:1071, 阿努巴尔勇士#914@2->50, 阿努巴尔地穴魔#899@3->paladin_prot:1071, 阿努巴尔勇士#902@4->paladin_prot:1071, 哈多诺克斯#50@6->paladin_prot:1071, 阿努巴尔勇士#915@10->50 | tank did: righteous defense on party
      939.5 hit    970 哈多诺克斯#50 Leech Poison DOT
  940 hp  5442/18524 gap   1.0 moved v 6.2 t 1.1 (gap -3.8) | near: 阿努巴尔勇士#902@0->paladin_prot:1071, 哈多诺克斯#50@1->paladin_prot:1071, 阿努巴尔地穴魔#899@1->paladin_prot:1071, 阿努巴尔勇士#915@4->50, 阿努巴尔勇士#914@4->50, 阿努巴尔通灵师#905@8->paladin_prot:1071
      940.5 hit   1000 哈多诺克斯#50 Leech Poison DOT
  941 hp  9164/18524 gap   3.0 moved v 3.6 t 0.0 (gap +2.0) | near: 阿努巴尔勇士#902@3->paladin_prot:1071, 阿努巴尔地穴魔#921@4->paladin_prot:1071, 阿努巴尔地穴魔#922@4->50, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔地穴魔#899@4->paladin_prot:1071, 阿努巴尔勇士#914@8->50
      941.5 hit      0 重生的白骨#929 melee TARGETED
      941.5 hit      0 哈多诺克斯#50 Leech Poison DOT
      941.6 hit    492 哈多诺克斯#50 Acid Cloud DOT
  942 hp  8672/18524 gap   3.2 moved v 2.9 t 0.0 (gap +0.2) | near: 重生的白骨#929@2->rogue_assassination:1073, 阿努巴尔地穴魔#921@4->paladin_prot:1071, 阿努巴尔勇士#902@4->paladin_prot:1071, 哈多诺克斯#50@4->paladin_prot:1071, 阿努巴尔地穴魔#899@5->50, 阿努巴尔地穴魔#922@7->50 ...
      942.5 hit   1000 哈多诺克斯#50 Leech Poison DOT
  943 hp  7672/18524 gap   1.9 moved v 1.3 t 0.0 (gap -1.2) | near: 重生的白骨#929@2->rogue_assassination:1073, 阿努巴尔地穴魔#921@3->50, 阿努巴尔勇士#902@3->paladin_prot:1071, 阿努巴尔地穴魔#922@4->50, 哈多诺克斯#50@6->paladin_prot:1071, 阿努巴尔勇士#914@7->50 ... | tank did: stoneform
      943.7 hit   1000 阿努巴尔勇士#902 Rend DOT
  944 hp  6672/18524 gap   1.9 moved v 0.0 t 0.0 (gap -0.0) | near: 重生的白骨#929@2->rogue_assassination:1073, 阿努巴尔地穴魔#921@3->50, 阿努巴尔勇士#902@3->paladin_prot:1071, 阿努巴尔地穴魔#922@4->50, 哈多诺克斯#50@6->paladin_prot:1071, 阿努巴尔勇士#914@7->50 ...
  945 hp  6532/18524 gap   2.0 moved v 1.7 t 0.3 (gap +0.3) | near: 阿努巴尔地穴魔#921@4->paladin_prot:1071, 阿努巴尔地穴魔#922@4->paladin_prot:1071, 阿努巴尔勇士#902@5->paladin_prot:1071, 哈多诺克斯#50@5->paladin_prot:1071, 阿努巴尔勇士#914@5->50, 阿努巴尔通灵师#905@6->50 ...
      945.3 hit    140 重生的白骨#930 melee ?
  946 hp  6532/18524 gap   2.5 moved v 4.7 t 1.5 (gap +2.8) | near: 阿努巴尔地穴魔#922@1->paladin_prot:1071, 阿努巴尔地穴魔#921@2->paladin_prot:1071, 哈多诺克斯#50@2->paladin_prot:1071, 阿努巴尔勇士#914@2->50, 阿努巴尔勇士#924@2->50, 阿努巴尔地穴魔#920@2->50 ...
      946.7 hit   1000 阿努巴尔勇士#902 Rend DOT
  947 hp  5532/18524 gap   2.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#922@1->50, 阿努巴尔勇士#914@2->50, 阿努巴尔地穴魔#921@2->50, 阿努巴尔通灵师#905@2->50, 阿努巴尔通灵师#917@2->50, 阿努巴尔通灵师#918@2->50 ...
  948 hp  5532/18524 gap   2.5 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔通灵师#917@2->50, 阿努巴尔通灵师#918@2->50, 阿努巴尔地穴魔#922@2->50, 阿努巴尔勇士#914@2->50, 阿努巴尔地穴魔#920@3->50, 阿努巴尔地穴魔#921@3->50 ...
  949 hp  5532/18524 gap   0.5 moved v 3.0 t 0.0 (gap -2.0) | near: 阿努巴尔地穴魔#921@3->50, 阿努巴尔通灵师#917@3->50, 阿努巴尔通灵师#918@3->50, 阿努巴尔地穴魔#922@5->50, 阿努巴尔通灵师#926@7->50, 阿努巴尔地穴魔#920@9->50 ...
      949.7 hit   1000 阿努巴尔勇士#902 Rend DOT
  950 hp  4532/18524 gap   4.6 moved v 4.1 t 0.0 (gap +4.1) | near: 阿努巴尔通灵师#918@4->mage_fire:1074, 阿努巴尔通灵师#926@7->50, 阿努巴尔通灵师#917@7->50, 阿努巴尔勇士#925@8->50, 阿努巴尔勇士#924@8->50, 阿努巴尔地穴魔#920@8->50
      950.7 hit   1000 哈多诺克斯#50 Leech Poison DOT
  951 hp  3532/18524 gap   2.9 moved v 7.6 t 0.0 (gap -1.7) | near: 阿努巴尔通灵师#917@1->50, 阿努巴尔通灵师#926@2->50
      951.7 hit   1000 哈多诺克斯#50 Leech Poison DOT
  952 hp  2532/18524 gap   3.0 moved v 0.1 t 0.0 (gap +0.1) | near: 阿努巴尔通灵师#917@1->50, 阿努巴尔通灵师#926@3->50, 阿努巴尔勇士#923@5->50
      952.7 hit    970 阿努巴尔勇士#902 Rend DOT
      952.7 hit    970 哈多诺克斯#50 Leech Poison DOT
  953 hp   592/18524 gap   3.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔通灵师#917@1->50, 阿努巴尔通灵师#926@3->50, 阿努巴尔勇士#923@4->50, 哈多诺克斯#50@8->rogue_assassination:1073
      953.7 hit   1348 哈多诺克斯#50 Leech Poison DOT
   damage in window: DOT 哈多诺克斯 Leech Poison 7288 (61%); DOT 阿努巴尔勇士 Rend 3970 (33%); DOT 哈多诺克斯 Acid Cloud 492 (4%); ? 重生的白骨 melee 140 (1%); TARGETED 重生的白骨 melee 0 (0%)
   gap 6.0 yd at 939 s -> 3.0 at death; closed by the victim +1.4 yd, by the tank -2.0 yd
```

### 5. a2/realm3 954 s (15:54) priest_disc:1072

```
== priest_disc:1072 died at 955.0 s; tank paladin_prot:1071; window 940.0-955.0 s
  939 hp  6806/16110 gap  28.9 | near: 阿努巴尔地穴魔#921@3->paladin_prot:1071, 阿努巴尔地穴魔#922@5->paladin_prot:1071 | tank did: righteous defense on party
  940 hp  6806/16110 gap  27.8 moved v 0.0 t 1.1 (gap -1.1)
  941 hp  6806/16110 gap  27.8 moved v 0.0 t 0.0 (gap -0.0)
  942 hp  6806/16110 gap  27.8 moved v 0.0 t 0.0 (gap -0.0)
  943 hp  6806/16110 gap  27.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#925@8->priest_disc:1072, 阿努巴尔勇士#924@9->priest_disc:1072 | tank did: stoneform
      943.8 hit    310 阿努巴尔勇士#924 melee TARGETED
  944 hp  6496/16110 gap  27.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#924@2->priest_disc:1072, 阿努巴尔勇士#925@2->priest_disc:1072
  945 hp  6496/16110 gap  28.0 moved v 0.0 t 0.3 (gap +0.2) | near: 阿努巴尔勇士#924@3->priest_disc:1072, 阿努巴尔勇士#925@5->priest_disc:1072
  946 hp  6496/16110 gap  29.1 moved v 0.0 t 1.5 (gap +1.1)
  947 hp  6496/16110 gap  29.0 moved v 1.1 t 0.0 (gap -0.1)
  948 hp  5080/16110 gap  28.8 moved v 3.8 t 0.0 (gap -0.3)
      948.2 hit   1416 哈多诺克斯#50 Acid Cloud DOT
  949 hp  3619/16110 gap  24.0 moved v 4.8 t 0.0 (gap -4.8)
      949.0 hit   1461 哈多诺克斯#50 Acid Cloud DOT
  950 hp  3619/16110 gap  22.0 moved v 4.7 t 0.0 (gap -2.0) | near: 哈多诺克斯#50@8->mage_fire:1074
  951 hp  2158/16110 gap  25.9 moved v 5.0 t 0.0 (gap +3.9) | near: 哈多诺克斯#50@9->mage_fire:1074
      951.0 hit   1461 哈多诺克斯#50 Acid Cloud DOT
  952 hp  3448/16110 gap  25.9 moved v 0.0 t 0.0 (gap -0.0)
      952.0 hit      0 哈多诺克斯#50 Acid Cloud DOT
      952.1 hit      0 阿努巴尔地穴魔#921 Crushing Webs DOT
  953 hp  3448/16110 gap  25.9 moved v 0.0 t 0.0 (gap -0.0)
      953.0 hit      0 哈多诺克斯#50 Acid Cloud DOT
      953.1 hit      0 阿努巴尔地穴魔#921 Crushing Webs DOT
  954 hp  3448/16110 gap  25.9 moved v 0.0 t 0.0 (gap -0.0)
      954.0 hit      0 哈多诺克斯#50 Acid Cloud DOT
      954.1 hit      0 阿努巴尔地穴魔#921 Crushing Webs DOT
      955.0 hit   4320 哈多诺克斯#50 melee TARGETED
   damage in window: DOT 哈多诺克斯 Acid Cloud 4338 (48%); TARGETED 哈多诺克斯 melee 4320 (48%); TARGETED 阿努巴尔勇士 melee 310 (3%); DOT 阿努巴尔地穴魔 Crushing Webs 0 (0%)
   gap 29.1 yd at 946 s -> 25.9 at death; closed by the victim +3.2 yd, by the tank +0.0 yd
```

### 6. a2/realm3 957 s (15:57) shaman_elemental:1075

```
== shaman_elemental:1075 died at 957.5 s; tank paladin_prot:1071; window 942.5-957.5 s
  942 hp  8442/16289 gap  25.9
  943 hp  8442/16289 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#925@7->priest_disc:1072, 阿努巴尔勇士#924@10->priest_disc:1072 | tank did: stoneform
  944 hp  8442/16289 gap  25.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔勇士#925@2->priest_disc:1072, 阿努巴尔勇士#924@4->priest_disc:1072
  945 hp  8442/16289 gap  26.1 moved v 0.0 t 0.3 (gap +0.2) | near: 阿努巴尔勇士#924@2->priest_disc:1072, 阿努巴尔勇士#925@3->priest_disc:1072
  946 hp  8442/16289 gap  27.2 moved v 0.0 t 1.5 (gap +1.1)
  947 hp  8442/16289 gap  27.2 moved v 0.0 t 0.0 (gap -0.0)
  948 hp  6966/16289 gap  24.8 moved v 2.4 t 0.0 (gap -2.4)
      948.2 hit   1476 哈多诺克斯#50 Acid Cloud DOT
  949 hp  6966/16289 gap  23.5 moved v 2.1 t 0.0 (gap -1.3)
  950 hp  5490/16289 gap  24.7 moved v 3.5 t 0.0 (gap +1.3)
      950.2 hit   1476 哈多诺克斯#50 Acid Cloud DOT
  951 hp  3968/16289 gap  23.5 moved v 4.6 t 0.0 (gap -1.2) | near: 哈多诺克斯#50@9->mage_fire:1074
      951.0 hit   1522 哈多诺克斯#50 Acid Cloud DOT
  952 hp  3968/16289 gap  22.9 moved v 4.0 t 0.0 (gap -0.6)
  953 hp  3968/16289 gap  22.9 moved v 0.0 t 0.0 (gap -0.0)
  954 hp  3968/16289 gap  22.9 moved v 0.0 t 0.0 (gap -0.0)
  955 hp  3968/16289 gap  22.9 moved v 0.0 t 0.0 (gap -0.0) | near: 哈多诺克斯#50@6->shaman_elemental:1075, 重生的白骨#937@7->shaman_elemental:1075
      955.5 hit     82 重生的白骨#937 melee TARGETED
  956 hp  3639/16289 gap  22.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#932@3->shaman_elemental:1075, 重生的白骨#937@3->shaman_elemental:1075, 哈多诺克斯#50@6->shaman_elemental:1075
      956.0 hit    247 阿努巴尔地穴魔#932 melee TARGETED
      957.0 hit   3564 哈多诺克斯#50 melee TARGETED
  957 hp    75/16289 gap  22.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔地穴魔#932@3->50, 重生的白骨#937@3->shaman_elemental:1075, 哈多诺克斯#50@6->shaman_elemental:1075
      957.5 hit    252 重生的白骨#937 melee TARGETED
   damage in window: DOT 哈多诺克斯 Acid Cloud 4474 (52%); TARGETED 哈多诺克斯 melee 3564 (41%); TARGETED 重生的白骨 melee 334 (4%); TARGETED 阿努巴尔地穴魔 melee 247 (3%)
   gap 27.2 yd at 946 s -> 22.9 at death; closed by the victim +4.3 yd, by the tank +0.0 yd
```

### 7. a2/realm5 874 s (14:34) rogue_assassination:1073

```
== rogue_assassination:1073 died at 874.5 s; tank paladin_prot:1071; window 859.5-874.5 s
  859 hp 18524/18524 gap   6.1 | near: 阿努巴拉克#104@10->paladin_prot:1071
  860 hp 18524/18524 gap  13.5 moved v 7.5 t 8.0 (gap +10.8) | near: 阿努巴拉克#104@6->paladin_prot:1071
  861 hp 18524/18524 gap  21.0 moved v 6.9 t 3.1 (gap +8.1)
  862 hp 18524/18524 gap  21.0 moved v 0.0 t 0.0 (gap -0.0)
  863 hp 18524/18524 gap  21.0 moved v 0.0 t 0.0 (gap -0.0)
  864 hp 18524/18524 gap  21.0 moved v 0.0 t 0.0 (gap -0.0)
  865 hp 18524/18524 gap  22.0 moved v 2.3 t 0.0 (gap +1.0) | near: 腐尸甲虫#647@3->paladin_prot:1071, 腐尸甲虫#646@4->paladin_prot:1071
  866 hp 18524/18524 gap  22.0 moved v 0.0 t 0.0 (gap -0.0) | near: 腐尸甲虫#648@10->shaman_elemental:1075, 腐尸甲虫#649@10->shaman_elemental:1075 | tank did: drop target
  867 hp 18524/18524 gap  15.4 moved v 4.7 t 2.9 (gap -6.8) | near: 腐尸甲虫#650@8->shaman_elemental:1075, 阿努巴拉克#104@9->paladin_prot:1071, 腐尸甲虫#651@10->shaman_elemental:1075 | tank did: reach melee
  868 hp 18524/18524 gap  10.9 moved v 0.8 t 7.2 (gap -4.2) | near: 腐尸甲虫#650@3->rogue_assassination:1073, 腐尸甲虫#651@5->mage_fire:1074, 腐尸甲虫#652@6->shaman_elemental:1075, 腐尸甲虫#653@7->shaman_elemental:1075, 阿努巴拉克#104@9->paladin_prot:1071 | tank did: consecration
      868.8 hit    149 腐尸甲虫#650 melee TARGETED
  869 hp 18524/18524 gap  12.9 moved v 5.3 t 6.9 (gap +3.6) | near: 腐尸甲虫#653@2->shaman_elemental:1075, 腐尸甲虫#650@3->rogue_assassination:1073
      869.8 hit    159 腐尸甲虫#650 melee TARGETED
  870 hp 18365/18524 gap   6.9 moved v 1.3 t 6.2 (gap -6.0) | near: 腐尸甲虫#650@1->rogue_assassination:1073
      870.8 hit    155 腐尸甲虫#650 melee TARGETED
  871 hp 18210/18524 gap   7.6 moved v 3.5 t 1.4 (gap +0.9) | tank did: drop target
  872 hp 18210/18524 gap  18.1 moved v 4.0 t 8.1 (gap +9.8)
  873 hp 18210/18524 gap  22.4 moved v 2.5 t 2.0 (gap +4.2)
  874 hp     0/16384 gap  21.3 moved v 1.1 t 0.0 (gap -1.0)
      874.5 hit  33322 阿努巴拉克#104 Pound CAST(on him; meleeing paladin_prot:1071)
   damage in window: CAST 阿努巴拉克 Pound 33322 (99%); TARGETED 腐尸甲虫 melee 463 (1%)
   gap 22.4 yd at 873 s -> 21.3 at death; closed by the victim +1.0 yd, by the tank +0.0 yd
```

### 8. a2/realm6 142 s (2:22) rogue_assassination:1073

```
== rogue_assassination:1073 died at 142.5 s; tank paladin_prot:1071; window 127.5-142.5 s
  127 hp 18524/18524 gap  41.0 | tank did: pull start
  128 hp 18524/18524 gap  38.4 moved v 6.3 t 0.0 (gap -2.6) | tank did: reach pull
  129 hp 18524/18524 gap  36.7 moved v 6.3 t 1.6 (gap -1.7)
  130 hp 18524/18524 gap  29.1 moved v 3.1 t 4.5 (gap -7.6)
  131 hp 18524/18524 gap  16.9 moved v 4.2 t 8.0 (gap -12.2)
  132 hp 18524/18524 gap   1.7 moved v 8.1 t 8.1 (gap -16.0)
  133 hp 18524/18524 gap  15.6 moved v 8.1 t 8.1 (gap +11.8) | near: World Trigger#74@5->0, 看守者希尔希克#52@8->paladin_prot:1071
  134 hp 18524/18524 gap  31.4 moved v 8.0 t 7.8 (gap +15.8) | near: 阿努巴尔散兵#54@7->paladin_prot:1071, World Trigger#74@7->0
  135 hp 18524/18524 gap  39.6 moved v 3.8 t 6.0 (gap +8.2) | near: 阿努巴尔散兵#54@2->paladin_prot:1071, World Trigger#74@10->0 | tank did: set facing
  136 hp 18524/18524 gap  41.6 moved v 0.0 t 4.8 (gap +2.0) | near: 阿努巴尔散兵#54@7->paladin_prot:1071, World Trigger#74@10->0 | tank did: pull end
  137 hp 18524/18524 gap  41.0 moved v 0.5 t 0.0 (gap -0.5) | near: 阿努巴尔散兵#54@8->rogue_assassination:1073, World Trigger#74@9->0
  138 hp 18524/18524 gap  35.9 moved v 5.2 t 0.0 (gap -5.1) | near: 阿努巴尔散兵#54@1->rogue_assassination:1073, World Trigger#74@6->0
      138.5 hit   3618 阿努巴尔散兵#54 melee TARGETED
      138.5 hit   3596 阿努巴尔暗影法师#53 Shadow Nova SPLASH(on paladin_prot:1071)
  139 hp 13245/18524 gap  35.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔散兵#54@1->rogue_assassination:1073, 阿努巴尔暗影法师#53@6->paladin_prot:1071, World Trigger#74@6->0
      139.8 hit      0 阿努巴尔散兵#54 melee TARGETED
  140 hp 13245/18524 gap  35.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔暗影法师#53@1->shaman_elemental:1075, 阿努巴尔散兵#54@1->rogue_assassination:1073, World Trigger#74@6->0
  141 hp 13245/18524 gap  35.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔暗影法师#53@1->mage_fire:1074, 阿努巴尔散兵#54@1->rogue_assassination:1073, World Trigger#74@6->0
      141.1 hit   5874 阿努巴尔散兵#54 melee TARGETED
      141.5 hit   3573 看守者希尔希克#52 Poison Spray DOT
  142 hp  3798/18524 gap  35.9 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔暗影法师#53@1->shaman_elemental:1075, 阿努巴尔散兵#54@1->rogue_assassination:1073, World Trigger#74@6->0
      142.5 hit   4692 阿努巴尔散兵#54 melee TARGETED
   damage in window: TARGETED 阿努巴尔散兵 melee 14184 (66%); SPLASH 阿努巴尔暗影法师 Shadow Nova 3596 (17%); DOT 看守者希尔希克 Poison Spray 3573 (17%)
   gap 41.6 yd at 136 s -> 35.9 at death; closed by the victim +5.7 yd, by the tank +0.0 yd
```

