# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/g3

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | g3/realm1 | 807 s (13:27) | mage_fire:1184 | boss 69 Falric: intro and waves 1-4 (11 yd) | damage in window: SPLASH 鬼影雇佣兵 Shadowstep 6294 (38%); CAST 鬼魂法师 Frostbolt 5563 (34%); CAST 受尽折磨的火枪手 Ice Shot 4677 (28%); DOT 鬼魂法师 Frostbite 0 (0%)<br>gap 19.0 yd at 794 s -> 10.1 at death; closed by the victim +0.0 yd, by the tank +8.9 yd | replay/g3-realm1.html#t=804 ([截图](replay/g3-realm1-804.png)) | 映像大厅法瑞克前的波次。全队按波次规则叠站在一角；法师先吃鬼魂法师的寒冰箭 5563 和火枪手的冰射 4677，795–800 秒从 14252 掉到 4012（21%），之后 8 秒没有任何治疗，807.8 秒被雇佣兵暗影步的溅射 6294 打死。同一时间坦克 804–811 秒跌到 11.2%，牧师在全力抬坦克，痛苦压制在冷却。回放 804 秒截图已看：五人挤在平台东南角，法师 4012/19383，牧师满血，坦克 16434/34704。真人：远程不和坦克叠在一起吃溅射；治疗在坦克稳住的间隙给残血队友补一口，或法师自己用寒冰屏障（截图里他只剩 6 秒）。 | 不在本批改。映像大厅波次的老问题（此前映像大厅 11 场里非坦克跌破 40% 是 16 本里第二多，f1 死过盗贼）。不经过拉怪：波次不拉怪。减伤那项：本场圣佑术 7 次、同窗口叠用 0 次。证据: 死前 8 秒治疗事件里没有任何一条的目标是法师（`heal:` 行），同一时段牧师对坦克连续施法。副本层，记入清单。 |
| 2 | g3/realm7 | 672 s (11:12) | priest_disc:1157 | pack 561 1xYmirjar Savage, 1xYmirjar Flesh Hunter, 1xBloodthirsty Tundra Wolf (39 yd) | damage in window: TARGETED 嗜血的苔原狼 melee 11532 (69%); SPLASH 伊米亚猎血者 Multi-Shot 5194 (31%)<br>gap 25.0 yd at 657 s -> 6.7 at death; closed by the victim +4.4 yd, by the tank +13.9 yd | replay/g3-realm7.html#t=669 ([截图](replay/g3-realm7-669.png)) | 乌特加德之巅 pack 561（野蛮者、猎血者、嗜血的苔原狼）。苔原狼对牧师放凝视（脚本锁定，嘲讽接不走），666.8 起连咬 6 秒：2628、4717、4187，加猎血者多重射击溅射 5194，672.8 死亡。牧师这 6 秒在给法师和萨满加血，没有给自己上盾或加血；她的血量上限只有 14600（坚韧已掉）。回放 669 秒截图已看：牧师身上有“凝视 7 秒”，坦克目标是狼、清算之手就绪但对锁定无效。真人：被狼盯上的人自己保命（盾、绝望祷言、跑开），其余人先杀狼。 | 不在本批改。已知遗留项“乌特加德之巅狼锁定”（12-12 结项时就列着）。证据: `tauntgap.py` 把这段标成 `fixate`；核心脚本里凝视是强制目标，仇恨和嘲讽都改不了。副本层：被凝视的治疗先保自己、输出转火狼。记入清单。 |

## 逐次倒推

### 1. g3/realm1 807 s (13:27) mage_fire:1184

```
== mage_fire:1184 died at 807.8 s; tank paladin_prot:1181; window 792.8-807.8 s
  792 hp 14252/19383 gap  14.3 | near: 幽灵祭司#22@10->paladin_prot:1181
  793 hp 14252/19383 gap  16.8 moved v 0.0 t 5.0 (gap +2.5) | tank did: holy shield
  794 hp 14252/19383 gap  19.0 moved v 0.0 t 3.4 (gap +2.2) | tank did: avoid aoe
  795 hp  8689/19383 gap  16.2 moved v 0.0 t 3.1 (gap -2.8) | tank did: hor wave stack
      795.2 hit   5563 鬼魂法师#31 Frostbolt CAST(on him; meleeing paladin_prot:1181)
  796 hp  8689/19383 gap  10.4 moved v 0.0 t 7.5 (gap -5.8) | tank did: consecration
  797 hp  8689/19383 gap   8.6 moved v 0.0 t 2.2 (gap -1.8) | near: 鬼影雇佣兵#10@8->paladin_prot:1181, 幽灵步兵#41@8->paladin_prot:1181, 幽灵祭司#22@8->paladin_prot:1181 | tank did: reach melee
  798 hp  8689/19383 gap   7.9 moved v 0.0 t 3.8 (gap -0.6) | near: 鬼影雇佣兵#10@8->paladin_prot:1181, 幽灵步兵#41@8->paladin_prot:1181, 幽灵祭司#22@9->paladin_prot:1181, 鬼魂法师#31@10->paladin_prot:1181 | tank did: avoid aoe
  799 hp  8689/19383 gap   7.6 moved v 0.0 t 0.8 (gap -0.3) | near: 鬼影雇佣兵#10@7->paladin_prot:1181, 幽灵步兵#41@7->paladin_prot:1181, 幽灵祭司#22@8->paladin_prot:1181, 鬼魂法师#31@8->paladin_prot:1181 | tank did: tank assist
      799.3 hit      0 鬼魂法师#31 Frostbite DOT
      799.5 hit   4677 受尽折磨的火枪手#17 Ice Shot CAST(on him; meleeing paladin_prot:1181)
  800 hp  4012/19383 gap   7.6 moved v 0.0 t 0.0 (gap -0.0) | near: 幽灵步兵#41@7->paladin_prot:1181, 幽灵祭司#22@8->paladin_prot:1181, 鬼魂法师#31@8->paladin_prot:1181, 鬼影雇佣兵#10@9->paladin_prot:1181
  801 hp  4012/19383 gap   7.6 moved v 0.0 t 0.0 (gap -0.0) | near: 幽灵步兵#41@7->paladin_prot:1181, 幽灵祭司#22@8->paladin_prot:1181, 鬼魂法师#31@8->paladin_prot:1181, 鬼影雇佣兵#10@10->paladin_prot:1181
  802 hp  4012/19383 gap   7.6 moved v 0.0 t 0.0 (gap -0.0) | near: 幽灵步兵#41@7->paladin_prot:1181, 鬼魂法师#31@8->paladin_prot:1181, 幽灵祭司#22@9->paladin_prot:1181, 鬼影雇佣兵#10@10->paladin_prot:1181 | tank did: holy shield
  803 hp  4012/19383 gap   7.1 moved v 0.0 t 4.6 (gap -0.5) | near: 幽灵步兵#41@8->paladin_prot:1181, 鬼魂法师#31@8->paladin_prot:1181, 鬼影雇佣兵#10@9->paladin_prot:1181
  804 hp  4012/19383 gap   9.0 moved v 0.0 t 2.0 (gap +1.9) | near: 鬼影雇佣兵#10@8->paladin_prot:1181, 鬼魂法师#31@8->paladin_prot:1181, 幽灵步兵#41@9->paladin_prot:1181 | tank did: tank assist
  805 hp  4012/19383 gap  10.1 moved v 0.0 t 1.1 (gap +1.1) | near: 鬼魂法师#31@8->paladin_prot:1181, 幽灵步兵#41@9->paladin_prot:1181, 鬼影雇佣兵#10@9->paladin_prot:1181
  806 hp  4012/19383 gap  10.1 moved v 0.0 t 0.0 (gap -0.0) | near: 鬼影雇佣兵#10@8->paladin_prot:1181, 鬼魂法师#31@8->paladin_prot:1181, 幽灵步兵#41@9->paladin_prot:1181
  807 hp  4012/19383 gap  10.1 moved v 0.0 t 0.0 (gap -0.0) | near: 鬼影雇佣兵#10@8->paladin_prot:1181, 鬼魂法师#31@8->paladin_prot:1181, 幽灵步兵#41@9->paladin_prot:1181 | tank did: shield of righteousness
      807.8 hit   6294 鬼影雇佣兵#10 Shadowstep SPLASH(on paladin_prot:1181)
   damage in window: SPLASH 鬼影雇佣兵 Shadowstep 6294 (38%); CAST 鬼魂法师 Frostbolt 5563 (34%); CAST 受尽折磨的火枪手 Ice Shot 4677 (28%); DOT 鬼魂法师 Frostbite 0 (0%)
   gap 19.0 yd at 794 s -> 10.1 at death; closed by the victim +0.0 yd, by the tank +8.9 yd
```

### 2. g3/realm7 672 s (11:12) priest_disc:1157

```
== priest_disc:1157 died at 672.8 s; tank paladin_prot:1156; window 657.8-672.8 s
  657 hp 17050/17050 gap  25.0 | tank did: dungeon run advance
  658 hp 17050/17050 gap  20.7 moved v 4.4 t 0.0 (gap -4.4) | tank did: hand of reckoning
  659 hp 17050/17050 gap  20.1 moved v 0.0 t 1.3 (gap -0.6) | tank did: lay on hands on party
  660 hp 17050/17050 gap  19.0 moved v 0.0 t 3.1 (gap -1.1) | tank did: use trinket
  661 hp 14600/14600 gap  19.0 moved v 0.0 t 0.0 (gap -0.0)
  662 hp 14600/14600 gap  19.0 moved v 0.0 t 0.0 (gap -0.0)
  663 hp 14600/14600 gap  16.8 moved v 0.0 t 6.5 (gap -2.2)
  664 hp 14600/14600 gap  16.7 moved v 0.0 t 4.3 (gap -0.1)
  665 hp 14600/14600 gap  17.8 moved v 0.0 t 1.1 (gap +1.1) | tank did: tank face
  666 hp 14600/14600 gap  13.5 moved v 0.0 t 4.4 (gap -4.4) | near: 嗜血的苔原狼#35@8->priest_disc:1157
      666.8 hit      0 嗜血的苔原狼#35 melee TARGETED
  667 hp 14600/14600 gap   8.9 moved v 0.0 t 4.6 (gap -4.6) | near: 嗜血的苔原狼#35@3->priest_disc:1157 | tank did: seal of vengeance
  668 hp 14600/14600 gap   6.7 moved v 0.0 t 2.1 (gap -2.1) | near: 嗜血的苔原狼#35@3->priest_disc:1157, 伊米亚猎血者#31@9->paladin_prot:1156, 伊米亚野蛮者#27@9->paladin_prot:1156
      668.8 hit   2628 嗜血的苔原狼#35 melee TARGETED
  669 hp 11972/14600 gap   6.7 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#35@3->priest_disc:1157, 伊米亚猎血者#31@9->paladin_prot:1156, 伊米亚野蛮者#27@9->paladin_prot:1156
  670 hp 11972/14600 gap   6.7 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#35@3->priest_disc:1157, 伊米亚猎血者#31@9->paladin_prot:1156, 伊米亚野蛮者#27@9->paladin_prot:1156
      670.8 hit   4717 嗜血的苔原狼#35 melee TARGETED
  671 hp  7255/14600 gap   6.7 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#35@3->priest_disc:1157, 伊米亚猎血者#31@9->paladin_prot:1156, 伊米亚野蛮者#27@9->paladin_prot:1156
  672 hp  7255/14600 gap   6.7 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#35@3->priest_disc:1157, 伊米亚猎血者#31@9->paladin_prot:1156, 伊米亚野蛮者#27@9->paladin_prot:1156, 伊米亚猎血者#30@9->paladin_prot:1156
      672.4 hit   5194 伊米亚猎血者#30 Multi-Shot SPLASH(on paladin_prot:1156)
      672.8 hit   4187 嗜血的苔原狼#35 melee TARGETED
   damage in window: TARGETED 嗜血的苔原狼 melee 11532 (69%); SPLASH 伊米亚猎血者 Multi-Shot 5194 (31%)
   gap 25.0 yd at 657 s -> 6.7 at death; closed by the victim +4.4 yd, by the tank +13.9 yd
```

