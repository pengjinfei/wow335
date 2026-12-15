# 死亡表：docs/investigations/hos-run-2026-12-14/h25

8 场，3 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h25/realm3 | 1122 s (18:42) | rogue_assassination:1143 | boss 1072 Maiden of Grief (7 yd) | damage in window: TARGETED 悲伤圣女 melee 13852 (60%); DOT 悲伤圣女 Storm of Grief 6475 (28%); SPLASH 悲伤圣女 Shock of Sorrow 2641 (11%)<br>gap 10.8 yd at 1111 s -> 6.4 at death; closed by the victim +4.4 yd, by the tank +0.0 yd | replay/h25-realm3.html#t=1119 ([截图](replay/h25-realm3-1119.png)) | 盗贼按"站身后"走进圣女脚下的悲伤风暴（圣女读震击不动），风暴伤害在 1113.6 打断它的昏迷，成为全队唯一醒着的目标 | 第 30 项（近战选风暴外的近战点、打圣女时压住 set behind） |
| 2 | h25/realm5 | 1710 s (28:30) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (29 yd) | damage in window: TARGETED 黑暗符文保卫者 melee 7972 (44%); SPLASH 黑暗符文保卫者 Cleave 4809 (26%); TARGETED 黑暗符文唤雷者 Lightning Bolt 4514 (25%); SPLASH 卡德拉克 Glare of the Tribunal 959 (5%)<br>gap 23.6 yd at 1695 s -> 5.5 at death; closed by the victim +11.4 yd, by the tank +8.4 yd | replay/h25-realm5.html#t=1707 ([截图](replay/h25-realm5-1707.png)) | 坦克锁定楼梯上的唤雷者 1692–1707 原地空站（h20 只禁止走过去，没换目标），三只护卫落到盗贼/法师/萨满 | 第 28 项（坦克目标排除楼梯上唤雷者） |
| 3 | h25/realm7 | 682 s (11:22) | rogue_assassination:1143 | pack 427 1xDark Rune Worker, 1xDark Rune Scholar, 1xDark Rune Shaper (17 yd) | damage in window: TARGETED 黑暗符文学者 melee 18931 (100%)<br>gap 20.9 yd at 678 s -> 4.5 at death; closed by the victim +0.0 yd, by the tank +16.4 yd | replay/h25-realm7.html#t=679 ([截图](replay/h25-realm7-679.png)) | 427 组无集合点，队员跟到拉怪位置后坦克回退，盗贼留在最前，学者走过时盗贼先出手抢仇恨（坦克对学者仇恨 0）；锁定 3.3 s 后坦克又掉进非战斗引擎 3 s | 第 29 项（路线 hold+stay）；非战斗引擎 3 s 待查（PLAN h26 第 29 项附注） |

## 逐次倒推

### 1. h25/realm3 1122 s (18:42) rogue_assassination:1143

```
== rogue_assassination:1143 died at 1122.0 s; tank paladin_prot:1141; window 1107.0-1122.0 s
 1107 hp 17036/18524 gap   8.8 | near: 悲伤圣女#91@8->paladin_prot:1141
 1108 hp 17036/18524 gap   7.6 moved v 3.9 t 4.4 (gap -3.2) | near: 悲伤圣女#91@7->paladin_prot:1141 | tank did: set facing
      1108.7 hit   1302 悲伤圣女#91 Storm of Grief DOT
 1109 hp 15734/18524 gap   2.4 moved v 4.0 t 4.2 (gap -4.5) | near: 悲伤圣女#91@7->paladin_prot:1141
 1110 hp 15734/18524 gap   8.8 moved v 8.1 t 0.0 (gap +6.4) | near: 悲伤圣女#91@4->paladin_prot:1141
 1111 hp 14399/18524 gap  10.8 moved v 2.2 t 0.0 (gap +2.1) | near: 悲伤圣女#91@4->paladin_prot:1141
      1111.2 hit   1335 悲伤圣女#91 Storm of Grief DOT
 1112 hp 10423/18524 gap   9.3 moved v 2.6 t 0.0 (gap -1.5) | near: 悲伤圣女#91@3->paladin_prot:1141
      1112.2 hit   1335 悲伤圣女#91 Storm of Grief DOT
      1112.4 hit   2641 悲伤圣女#91 Shock of Sorrow SPLASH(on paladin_prot:1141)
 1113 hp 12142/18524 gap   6.5 moved v 3.2 t 0.0 (gap -2.8) | near: 悲伤圣女#91@0->paladin_prot:1141
      1113.2 hit   1168 悲伤圣女#91 Storm of Grief DOT
 1114 hp 10807/18524 gap   6.4 moved v 3.0 t 0.0 (gap -0.1) | near: 悲伤圣女#91@3->248
      1114.2 hit   1335 悲伤圣女#91 Storm of Grief DOT
      1114.8 hit   3906 悲伤圣女#91 melee TARGETED
 1115 hp  6901/18524 gap   6.4 moved v 0.0 t 0.0 (gap -0.0) | near: 悲伤圣女#91@3->rogue_assassination:1143
 1116 hp  6901/18524 gap   6.4 moved v 0.0 t 0.0 (gap -0.0) | near: 悲伤圣女#91@3->rogue_assassination:1143
 1117 hp  6901/18524 gap   6.4 moved v 0.0 t 0.0 (gap -0.0) | near: 悲伤圣女#91@3->rogue_assassination:1143
 1118 hp  6901/18524 gap   6.4 moved v 0.0 t 0.0 (gap -0.0) | near: 悲伤圣女#91@4->rogue_assassination:1143
 1119 hp  2015/18524 gap   6.4 moved v 0.0 t 0.0 (gap -0.0) | near: 悲伤圣女#91@4->rogue_assassination:1143
      1119.6 hit   4886 悲伤圣女#91 melee TARGETED
 1120 hp  2015/18524 gap   6.4 moved v 0.0 t 0.0 (gap -0.0) | near: 悲伤圣女#91@4->rogue_assassination:1143
 1121 hp  2015/18524 gap   6.4 moved v 0.0 t 0.0 (gap -0.0) | near: 悲伤圣女#91@4->rogue_assassination:1143
 1122 hp     0/16384 gap   6.4 moved v 0.0 t 0.0 (gap -0.0) | near: 悲伤圣女#91@4->248
      1122.0 hit   5060 悲伤圣女#91 melee TARGETED
   damage in window: TARGETED 悲伤圣女 melee 13852 (60%); DOT 悲伤圣女 Storm of Grief 6475 (28%); SPLASH 悲伤圣女 Shock of Sorrow 2641 (11%)
   gap 10.8 yd at 1111 s -> 6.4 at death; closed by the victim +4.4 yd, by the tank +0.0 yd
```

### 2. h25/realm5 1710 s (28:30) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1710.9 s; tank paladin_prot:1141; window 1695.9-1710.9 s
 1695 hp 17239/17239 gap  23.6
 1696 hp 16627/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0)
 1697 hp 16627/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0)
      1697.3 hit    606 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
 1698 hp 16021/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0)
 1699 hp 16021/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0) | tank did: hand of reckoning
 1700 hp 16021/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0)
 1701 hp 16021/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0)
 1702 hp 16021/17239 gap  22.4 moved v 1.2 t 0.0 (gap -1.2)
 1703 hp 16021/17239 gap  20.3 moved v 2.1 t 0.0 (gap -2.1)
 1704 hp 16021/17239 gap  20.3 moved v 0.0 t 0.0 (gap -0.0)
 1705 hp 16021/17239 gap  20.3 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#330@10->shaman_elemental:1145
      1705.8 hit   3503 黑暗符文保卫者#330 melee TARGETED
 1706 hp 12518/17239 gap  20.3 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#330@3->shaman_elemental:1145, 黑暗符文保卫者#331@6->mage_fire:1144
      1706.4 hit   4514 黑暗符文唤雷者#328 Lightning Bolt TARGETED
 1707 hp  9294/17239 gap  20.3 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#330@3->shaman_elemental:1145, 黑暗符文保卫者#331@7->mage_fire:1144 | tank did: holy shield
      1707.2 hit      0 黑暗符文保卫者#331 Cleave SPLASH(on mage_fire:1144)
      1707.8 hit   1131 黑暗符文保卫者#330 melee TARGETED
 1708 hp  8163/17239 gap  15.2 moved v 6.1 t 0.2 (gap -5.2) | near: 黑暗符文保卫者#330@3->shaman_elemental:1145, 黑暗符文保卫者#331@8->mage_fire:1144
 1709 hp  8163/17239 gap   8.0 moved v 3.9 t 7.8 (gap -8.9) | near: 黑暗符文保卫者#330@1->shaman_elemental:1145, 黑暗符文保卫者#331@10->mage_fire:1144
      1709.3 hit   4809 黑暗符文保卫者#332 Cleave SPLASH(on paladin_prot:1141)
      1709.8 hit   3338 黑暗符文保卫者#330 melee TARGETED
 1710 hp    16/17239 gap   5.5 moved v 0.0 t 4.2 (gap -2.6) | near: 黑暗符文保卫者#330@1->shaman_elemental:1145, 黑暗符文保卫者#332@8->paladin_prot:1141, 黑暗符文保卫者#331@8->paladin_prot:1141
      1710.9 hit    353 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
   damage in window: TARGETED 黑暗符文保卫者 melee 7972 (44%); SPLASH 黑暗符文保卫者 Cleave 4809 (26%); TARGETED 黑暗符文唤雷者 Lightning Bolt 4514 (25%); SPLASH 卡德拉克 Glare of the Tribunal 959 (5%)
   gap 23.6 yd at 1695 s -> 5.5 at death; closed by the victim +11.4 yd, by the tank +8.4 yd
```

### 3. h25/realm7 682 s (11:22) rogue_assassination:1143

```
== rogue_assassination:1143 died at 682.3 s; tank paladin_prot:1141; window 667.3-682.3 s
  667 hp 18524/18524 gap   1.2 | near: 晶化碎片#66@2->shaman_elemental:1145
  668 hp 18524/18524 gap   1.2 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#66@2->shaman_elemental:1145
  669 hp 18524/18524 gap   1.2 moved v 0.0 t 0.0 (gap -0.0)
  670 hp 18524/18524 gap   0.7 moved v 0.0 t 0.5 (gap -0.5) | tank did: dungeon run advance
  671 hp 18524/18524 gap   7.4 moved v 0.0 t 8.0 (gap +6.8) | tank did: dungeon run advance
  672 hp 18524/18524 gap   8.3 moved v 7.2 t 8.1 (gap +1.5) | tank did: cast blessing
  673 hp 18524/18524 gap   9.8 moved v 6.3 t 7.8 (gap +1.6)
  674 hp 18524/18524 gap   9.6 moved v 8.0 t 8.1 (gap -0.6)
  675 hp 18524/18524 gap  10.3 moved v 6.2 t 7.0 (gap +0.6) | tank did: drop target
  676 hp 18524/18524 gap   5.2 moved v 7.6 t 7.8 (gap -15.2)
  677 hp 18524/18524 gap  14.4 moved v 1.5 t 8.0 (gap +9.3) | near: 黑暗符文学者#33@2->paladin_prot:1141
      677.5 hit   8410 黑暗符文学者#33 melee TARGETED
  678 hp 10114/18524 gap  20.9 moved v 0.7 t 7.5 (gap +6.6) | near: 黑暗符文学者#33@1->rogue_assassination:1143
  679 hp  6067/18524 gap  19.0 moved v 0.0 t 2.5 (gap -1.9) | near: 黑暗符文学者#33@1->rogue_assassination:1143, 黑暗符文工人#27@6->paladin_prot:1141
      679.1 hit   4047 黑暗符文学者#33 melee TARGETED
  680 hp  6067/18524 gap  12.5 moved v 0.0 t 7.3 (gap -6.5) | near: 黑暗符文学者#33@1->rogue_assassination:1143, 黑暗符文工人#27@2->paladin_prot:1141
  681 hp  6067/18524 gap   4.6 moved v 0.0 t 8.0 (gap -7.9) | near: 黑暗符文学者#33@1->rogue_assassination:1143, 黑暗符文工人#27@6->paladin_prot:1141 | tank did: add all loot
  682 hp     0/16384 gap   4.5 moved v 0.0 t 0.1 (gap -0.1) | near: 黑暗符文学者#33@1->paladin_prot:1141, 黑暗符文工人#27@6->paladin_prot:1141
      682.3 hit   6474 黑暗符文学者#33 melee TARGETED
   damage in window: TARGETED 黑暗符文学者 melee 18931 (100%)
   gap 20.9 yd at 678 s -> 4.5 at death; closed by the victim +0.0 yd, by the tank +16.4 yd
```

