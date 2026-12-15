# 死亡表：docs/investigations/hos-run-2026-12-14/h34

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h34/realm7 | 78 s (1:18) | shaman_elemental:1145 | pack 40 2xDark Rune Warrior, 1xDark Rune Theurgist (17 yd) | damage in window: SPLASH 冷酷的构造体 Short Circuit 18487 (100%)<br>gap 9.7 yd at 63 s -> 9.7 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/h34-realm7.html#t=75 ([截图](replay/h34-realm7-75.png)) | 两只冷酷的构造体 25% 血时读短路（61513：3 s 读条、10 码、基础 8.8k，脚本 smart_scripts 27971 血量 0–25% 施放），萨满站在 8–9 码处原地施法未走开，0.3 s 内吃两发 18.5k；每批非坦克吃短路 28–50 发 | 第 36 项：非坦克在读短路的构造体 11 码内时，走到所有正在读短路的构造体 12.5 码外（坦克 30 码内），打断自身读条，FORCED |
| 2 | h34/realm7 | 1789 s (29:49) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (29 yd) | damage in window: CAST 黑暗符文唤雷者 Lightning Bolt 8837 (51%); TARGETED 黑暗符文保卫者 melee 6743 (39%); SPLASH 卡德拉克 Glare of the Tribunal 1693 (10%)<br>gap 29.4 yd at 1775 s -> 12.1 at death; closed by the victim +20.2 yd, by the tank -2.7 yd | replay/h34-realm7.html#t=1786 ([截图](replay/h34-realm7-1786.png)) | 萨满躲灼热凝视（1784–1788）后横移 6.8 码，正好进入新一波护卫与唤雷者，1788.8–1789 两发闪电箭+两刀近战约 15k；第 35 项本批打断成功只 62 次（失败 3252 次：多为射程外） | 第 35 项修正：打断前检查打断技能射程、先停下自身读条（h35 一并验证）；新一波护卫先打非坦克另列待办 |

## 逐次倒推

### 1. h34/realm7 78 s (1:18) shaman_elemental:1145

```
== shaman_elemental:1145 died at 78.1 s; tank paladin_prot:1141; window 63.1-78.1 s
   63 hp 15164/17239 gap   9.7 | near: 黑暗符文施法者#125@7->paladin_prot:1141, 冷酷的构造体#133@8->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141
   64 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文施法者#125@7->paladin_prot:1141, 冷酷的构造体#133@8->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141
   65 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文施法者#125@7->paladin_prot:1141, 冷酷的构造体#133@8->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141
   66 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文施法者#125@7->paladin_prot:1141, 冷酷的构造体#133@8->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141 | tank did: holy shield
   67 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文施法者#125@7->paladin_prot:1141, 冷酷的构造体#133@8->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141
   68 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文施法者#125@7->paladin_prot:1141, 冷酷的构造体#133@8->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141
   69 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 冷酷的构造体#133@8->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141
   70 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 冷酷的构造体#133@8->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141
   71 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 冷酷的构造体#133@8->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141 | tank did: tank assist
   72 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 冷酷的构造体#133@5->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141
   73 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 冷酷的构造体#133@0->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141 | tank did: tank assist
   74 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 冷酷的构造体#133@6->paladin_prot:1141, 冷酷的构造体#132@9->paladin_prot:1141
   75 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 冷酷的构造体#133@8->paladin_prot:1141, 冷酷的构造体#132@9->0
   76 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 冷酷的构造体#133@8->0, 冷酷的构造体#132@9->0
   77 hp 15164/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 冷酷的构造体#133@8->0, 冷酷的构造体#132@9->0
      77.8 hit   8936 冷酷的构造体#132 Short Circuit SPLASH(on 0)
   78 hp  9376/17239 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 冷酷的构造体#133@8->0, 冷酷的构造体#132@9->0
      78.1 hit   9551 冷酷的构造体#133 Short Circuit SPLASH(on 0)
   damage in window: SPLASH 冷酷的构造体 Short Circuit 18487 (100%)
   gap 9.7 yd at 63 s -> 9.7 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 2. h34/realm7 1789 s (29:49) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1789.0 s; tank paladin_prot:1141; window 1774.0-1789.0 s
 1774 hp 16678/17239 gap  22.3 | tank did: drop target
 1775 hp 16678/17239 gap  29.4 moved v 7.1 t 0.0 (gap +7.1)
 1776 hp 16678/17239 gap  28.0 moved v 1.4 t 0.0 (gap -1.4)
 1777 hp 16678/17239 gap  27.5 moved v 0.5 t 0.0 (gap -0.5)
 1778 hp 16678/17239 gap  25.1 moved v 3.0 t 1.1 (gap -2.4)
 1779 hp 16678/17239 gap  20.1 moved v 7.6 t 3.4 (gap -5.3)
 1780 hp 16678/17239 gap  13.8 moved v 6.4 t 0.0 (gap -6.3)
 1781 hp 16111/17239 gap   6.3 moved v 7.6 t 0.0 (gap -7.5)
      1781.0 hit    567 卡德拉克#292 Glare of the Tribunal SPLASH(on 0)
 1782 hp 16111/17239 gap   3.2 moved v 3.3 t 0.0 (gap -3.1)
 1783 hp 16111/17239 gap   3.2 moved v 0.0 t 0.0 (gap -0.0)
 1784 hp 15562/17239 gap   8.0 moved v 4.8 t 0.0 (gap +4.8) | near: 灼热凝视#346@10->0
      1784.2 hit    549 卡德拉克#292 Glare of the Tribunal SPLASH(on 0)
 1785 hp 15562/17239 gap   8.0 moved v 0.3 t 0.0 (gap -0.0) | near: 灼热凝视#346@10->0 | tank did: drop target
      1785.6 hit    577 卡德拉克#292 Glare of the Tribunal SPLASH(on 0)
 1786 hp 14985/17239 gap   9.3 moved v 1.7 t 0.0 (gap +1.4) | near: 灼热凝视#346@8->0
 1787 hp 14985/17239 gap   6.5 moved v 3.3 t 0.0 (gap -2.8) | tank did: tank assist
 1788 hp 14985/17239 gap  13.3 moved v 7.1 t 0.0 (gap +6.8) | near: 灼热凝视#346@5->0
      1788.8 hit   4008 黑暗符文唤雷者#344 Lightning Bolt CAST(on him; meleeing 340)
      1788.9 hit   3552 黑暗符文保卫者#351 melee TARGETED
      1788.9 hit   3191 黑暗符文保卫者#350 melee TARGETED
 1789 hp     0/14149 gap  12.1 moved v 2.0 t 0.0 (gap -1.1) | near: 灼热凝视#346@7->0, 黑暗符文保卫者#350@9->paladin_prot:1141, 黑暗符文保卫者#351@9->paladin_prot:1141
      1789.0 hit   4829 黑暗符文唤雷者#345 Lightning Bolt CAST(on him; meleeing mage_fire:1144)
   damage in window: CAST 黑暗符文唤雷者 Lightning Bolt 8837 (51%); TARGETED 黑暗符文保卫者 melee 6743 (39%); SPLASH 卡德拉克 Glare of the Tribunal 1693 (10%)
   gap 29.4 yd at 1775 s -> 12.1 at death; closed by the victim +20.2 yd, by the tank -2.7 yd
```

