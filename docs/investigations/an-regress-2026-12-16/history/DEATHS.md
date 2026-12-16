# 死亡表：docs/investigations/regress-hos-2026-12-15/r4/realm8, docs/investigations/regress-hos-2026-12-15/r2/realm3

2 场，8 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r4/realm8 | 931 s (15:31) | rogue_assassination:1073 | pack 720 12xAnub'ar Brood Keeper (29 yd) | damage in window: DOT 哈多诺克斯 Leech Poison 4850 (48%); DOT 哈多诺克斯 Acid Cloud 4341 (43%); TARGETED 阿努巴尔勇士 melee 993 (10%)<br>gap 10.4 yd at 928 s -> 0.3 at death; closed by the victim +0.0 yd, by the tank +10.1 yd | replay/r4-realm8.html#t=928 ([截图](replay/r4-realm8-928.png)) | 551.655 秒正义防御后第三段中断，未织网。盗贼中毒叠酸云，治疗已空蓝 | 验证核心 6bc2192eb，复核到点及后续门怪数 |
| 2 | r4/realm8 | 965 s (16:05) | mage_fire:1074 | boss 646 1xHadronox (17 yd) | damage in window: DOT 哈多诺克斯 Leech Poison 8263 (84%); DOT 哈多诺克斯 Acid Cloud 1437 (15%); TARGETED 重生的白骨 melee 141 (1%)<br>gap 10.8 yd at 964 s -> 10.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/r4-realm8.html#t=962 ([截图](replay/r4-realm8-962.png)) | 551.655 秒正义防御后第三段中断，未织网。法师持续吃毒和酸云 | 验证核心 6bc2192eb，复核到点及后续门怪数 |
| 3 | r4/realm8 | 989 s (16:29) | shaman_elemental:1075 | pack 720 12xAnub'ar Brood Keeper (19 yd) | damage in window: DOT 哈多诺克斯 Acid Cloud 9120 (56%); DOT 哈多诺克斯 Leech Poison 5820 (36%); DOT 阿努巴尔地穴魔 Crushing Webs 928 (6%); TARGETED 阿努巴尔地穴魔 melee 281 (2%)<br>gap 10.6 yd at 986 s -> 8.2 at death; closed by the victim +0.0 yd, by the tank +2.4 yd | replay/r4-realm8.html#t=986 ([截图](replay/r4-realm8-986.png)) | 551.655 秒正义防御后第三段中断，未织网。萨满留在酸云内且被缠网 | 验证核心 6bc2192eb，复核到点及后续门怪数 |
| 4 | r4/realm8 | 1010 s (16:50) | paladin_prot:1071 | pack 720 12xAnub'ar Brood Keeper (29 yd) | damage in window: TARGETED 哈多诺克斯 melee 15494 (49%); DOT 哈多诺克斯 Leech Poison 6309 (20%); DOT 阿努巴尔勇士 Rend 6173 (19%); TARGETED 阿努巴尔勇士 melee 1988 (6%); DOT 阿努巴尔地穴魔 Crushing Webs 1668 (5%); TARGETED 阿努巴尔地穴魔 melee 279 (1%); DOT 哈多诺克斯 Acid Cloud 25 (0%)<br>gap 0.0 yd at 995 s -> 0.0 at death; closed by the victim -33.8 yd, by the tank -33.8 yd | replay/r4-realm8.html#t=1007 ([截图](replay/r4-realm8-1007.png)) | 551.655 秒正义防御后第三段中断，未织网。坦克长期扛王及门怪，治疗耗尽 | 验证核心 6bc2192eb，复核到点及后续门怪数 |
| 5 | r4/realm8 | 1014 s (16:54) | priest_disc:1072 | pack 720 12xAnub'ar Brood Keeper (35 yd) | damage in window: TARGETED 哈多诺克斯 melee 9336 (50%); DOT 哈多诺克斯 Leech Poison 8640 (46%); TARGETED 阿努巴尔勇士 melee 346 (2%); TARGETED 阿努巴尔地穴魔 melee 328 (2%)<br>gap 12.2 yd at 1001 s -> 8.1 at death; closed by the victim +2.0 yd, by the tank +2.7 yd | replay/r4-realm8.html#t=1011 ([截图](replay/r4-realm8-1011.png)) | 551.655 秒正义防御后第三段中断，未织网。倒坦后王转牧师 | 验证核心 6bc2192eb，复核到点及后续门怪数 |
| 6 | r4/realm8 | 1019 s (16:59) | shaman_elemental:1075 | pack 720 12xAnub'ar Brood Keeper (16 yd) | damage in window: TARGETED 哈多诺克斯 melee 5573 (61%); DOT 哈多诺克斯 Acid Cloud 1440 (16%); TARGETED 阿努巴尔勇士 melee 1090 (12%); TARGETED 阿努巴尔地穴魔 melee 778 (9%); DOT 阿努巴尔地穴魔 Crushing Webs 240 (3%)<br>gap 19.6 yd at 1004 s -> 17.7 at death; closed by the victim +1.0 yd, by the tank +0.9 yd | replay/r4-realm8.html#t=1016 ([截图](replay/r4-realm8-1016.png)) | 551.655 秒正义防御后第三段中断，未织网。萨满复起再被王打死 | 验证核心 6bc2192eb，复核到点及后续门怪数 |
| 7 | r2/realm3 | 876 s (14:36) | mage_fire:1074 | boss 800 1xAnub'arak (31 yd) | damage in window: CAST 阿努巴拉克 Pound 38790 (100%); TARGETED 腐尸甲虫 melee 150 (0%)<br>gap 30.5 yd at 863 s -> 5.5 at death; closed by the victim +21.5 yd, by the tank +6.1 yd | replay/r2-realm3.html#t=873 ([截图](replay/r2-realm3-873.png)) | 坡道开怪时队伍未进门，法师跟随未停，进入锥内 | 整队进门，坦克在平台接王，统计分隔与践踏 |
| 8 | r2/realm3 | 876 s (14:36) | shaman_elemental:1075 | boss 800 1xAnub'arak (24 yd) | damage in window: CAST 阿努巴拉克 Pound 22413 (97%); TARGETED 腐尸甲虫 melee 577 (3%)<br>gap 23.5 yd at 863 s -> 13.1 at death; closed by the victim +8.4 yd, by the tank +2.8 yd | replay/r2-realm3.html#t=873 ([截图](replay/r2-realm3-873.png)) | 坡道开怪时队伍未进门，萨满跟随后保距横穿正面 | 整队进门，坦克在平台接王，统计分隔与践踏 |

## 逐次倒推

### 1. r4/realm8 931 s (15:31) rogue_assassination:1073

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

### 2. r4/realm8 965 s (16:05) mage_fire:1074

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

### 3. r4/realm8 989 s (16:29) shaman_elemental:1075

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

### 4. r4/realm8 1010 s (16:50) paladin_prot:1071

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

### 5. r4/realm8 1014 s (16:54) priest_disc:1072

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

### 6. r4/realm8 1019 s (16:59) shaman_elemental:1075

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

### 7. r2/realm3 876 s (14:36) mage_fire:1074

```
== mage_fire:1074 died at 876.3 s; tank paladin_prot:1071; window 861.3-876.3 s
  861 hp 16473/16473 gap  19.9
  862 hp 16473/16473 gap  27.6 moved v 0.0 t 8.0 (gap +7.8)
  863 hp 16473/16473 gap  30.5 moved v 0.0 t 2.9 (gap +2.9)
  864 hp 16473/16473 gap  30.5 moved v 0.0 t 0.0 (gap -0.0)
  865 hp 16473/16473 gap  30.5 moved v 0.0 t 0.0 (gap -0.0)
  866 hp 16473/16473 gap  30.5 moved v 0.0 t 0.0 (gap -0.0)
  867 hp 16473/16473 gap  30.5 moved v 0.0 t 0.0 (gap -0.0)
  868 hp 16473/16473 gap  27.4 moved v 0.0 t 3.3 (gap -3.1) | near: 腐尸甲虫#674@6->mage_fire:1074, 腐尸甲虫#675@7->paladin_prot:1071
      868.4 hit    150 腐尸甲虫#674 melee TARGETED
  869 hp 16323/16473 gap  24.3 moved v 0.0 t 3.3 (gap -3.1)
  870 hp 16323/16473 gap  21.6 moved v 0.0 t 4.0 (gap -2.8) | near: 腐尸甲虫#680@10->shaman_elemental:1075, 腐尸甲虫#678@10->shaman_elemental:1075, 腐尸甲虫#679@10->shaman_elemental:1075 | tank did: drop target
  871 hp 16323/16473 gap  23.1 moved v 0.0 t 1.7 (gap +1.6) | tank did: set facing
  872 hp 16323/16473 gap  23.1 moved v 0.0 t 0.0 (gap -0.0)
  873 hp 16323/16473 gap  21.8 moved v 4.6 t 3.4 (gap -1.3)
  874 hp 16323/16473 gap  14.5 moved v 7.3 t 0.0 (gap -7.3)
  875 hp 16323/16473 gap   8.0 moved v 7.4 t 0.0 (gap -6.5) | tank did: hammer of the righteous
  876 hp     0/13453 gap   5.5 moved v 6.9 t 2.6 (gap -5.2) | near: 阿努巴拉克#104@10->paladin_prot:1071
      876.3 hit  38790 阿努巴拉克#104 Pound CAST(on him; meleeing paladin_prot:1071)
   damage in window: CAST 阿努巴拉克 Pound 38790 (100%); TARGETED 腐尸甲虫 melee 150 (0%)
   gap 30.5 yd at 863 s -> 5.5 at death; closed by the victim +21.5 yd, by the tank +6.1 yd
```

### 8. r2/realm3 876 s (14:36) shaman_elemental:1075

```
== shaman_elemental:1075 died at 876.3 s; tank paladin_prot:1071; window 861.3-876.3 s
  861 hp 17239/17239 gap  12.7
  862 hp 17239/17239 gap  20.6 moved v 0.0 t 8.0 (gap +7.9)
  863 hp 17239/17239 gap  23.5 moved v 0.0 t 2.9 (gap +2.9)
  864 hp 17239/17239 gap  23.5 moved v 0.0 t 0.0 (gap -0.0)
  865 hp 17239/17239 gap  23.5 moved v 0.0 t 0.0 (gap -0.0)
  866 hp 17239/17239 gap  23.5 moved v 0.0 t 0.0 (gap -0.0)
  867 hp 17239/17239 gap  23.5 moved v 0.0 t 0.0 (gap -0.0)
      867.8 hit     87 腐尸甲虫#675 melee TARGETED
  868 hp 17152/17239 gap  20.3 moved v 0.0 t 3.3 (gap -3.2) | near: 腐尸甲虫#675@0->paladin_prot:1071, 腐尸甲虫#674@1->mage_fire:1074
  869 hp 17061/17239 gap  17.2 moved v 0.0 t 3.3 (gap -3.1) | near: 腐尸甲虫#676@3->shaman_elemental:1075, 腐尸甲虫#674@6->paladin_prot:1071
      869.2 hit     91 腐尸甲虫#676 melee TARGETED
  870 hp 16662/17239 gap  14.3 moved v 0.0 t 4.0 (gap -2.9) | near: 腐尸甲虫#678@3->shaman_elemental:1075, 腐尸甲虫#680@3->shaman_elemental:1075, 腐尸甲虫#679@3->shaman_elemental:1075, 腐尸甲虫#677@4->shaman_elemental:1075, 腐尸甲虫#676@10->paladin_prot:1071 | tank did: drop target
      870.1 hit    104 腐尸甲虫#678 melee TARGETED
      870.1 hit     92 腐尸甲虫#680 melee TARGETED
      870.1 hit     92 腐尸甲虫#679 melee TARGETED
      870.3 hit    111 腐尸甲虫#677 melee TARGETED
  871 hp 16662/17239 gap  15.9 moved v 0.0 t 1.7 (gap +1.6) | tank did: set facing
  872 hp 16662/17239 gap  15.9 moved v 0.0 t 0.0 (gap -0.0)
  873 hp 16662/17239 gap  12.9 moved v 6.5 t 3.4 (gap -3.1)
  874 hp 16662/17239 gap   6.9 moved v 7.5 t 0.0 (gap -6.0)
  875 hp 16662/17239 gap   5.6 moved v 7.5 t 0.0 (gap -1.3) | tank did: hammer of the righteous
  876 hp     0/14149 gap  13.1 moved v 6.9 t 2.6 (gap +6.7)
      876.3 hit  22413 阿努巴拉克#104 Pound CAST(on him; meleeing paladin_prot:1071)
   damage in window: CAST 阿努巴拉克 Pound 22413 (97%); TARGETED 腐尸甲虫 melee 577 (3%)
   gap 23.5 yd at 863 s -> 13.1 at death; closed by the victim +8.4 yd, by the tank +2.8 yd
```

