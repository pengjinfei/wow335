# 死亡表：docs/investigations/hos-run-2026-12-14/h35

8 场，3 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h35/realm1 | 1827 s (30:27) | rogue_assassination:1143 | gossip 1660 Brann: start the Tribunal of Ages (29 yd) | damage in window: SPLASH 黑暗符文保卫者 Cleave 13619 (64%); SPLASH Dark Matter Target Dark Matter 4842 (23%); SPLASH 铁魔像看守者 Ground Smash 2334 (11%); SPLASH 卡德拉克 Glare of the Tribunal 595 (3%)<br>gap 12.9 yd at 1814 s -> 10.4 at death; closed by the victim -0.8 yd, by the tank -8.0 yd | replay/h35-realm1.html#t=1824 ([截图](replay/h35-realm1-1824.png)) | 黑暗物质命中盗贼（59868：20 s 受到伤害 +100%），随后贴坦克 10.4 码处吃一发打坦克的护卫顺劈连锁 13.6k（翻倍后）；h28–h35 黑暗物质命中非坦克后再挨打仅 4 次、死亡仅此 1 次 | 本批不修：第 32 项后黑暗物质命中非坦克已很少（h28–h35 每批 0–2 次），列为低频遗留 |
| 2 | h35/realm3 | 1789 s (29:49) | mage_fire:1144 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (20 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 10126 (59%); TARGETED 黑暗符文保卫者 Charge 6325 (37%); SPLASH 卡德拉克 Glare of the Tribunal 608 (4%); TARGETED 黑暗符文保卫者 melee 0 (0%)<br>gap 21.9 yd at 1786 s -> 10.1 at death; closed by the victim +0.0 yd, by the tank +11.8 yd | replay/h35-realm3.html#t=1786 ([截图](replay/h35-realm3-1786.png)) | 新一波护卫冲锋法师 6.3k + 唤雷者闪电箭 10.1k（同 h29/h34 的新一波首击非坦克类型）；第 35 项本批打断 55 次成功，闪电箭对非坦克 157 次（基线 182–206） | 待办：新一波落地前坦克的仇恨建立（护卫英雄 23.5 s 固定间隔，brann_bronzebeard.cpp）；本批先不改，h36 原二进制复跑积累样本 |
| 3 | h35/realm5 | 826 s (13:46) | mage_fire:1144 | boss 549 Krystallus (24 yd) | damage in window: member paladin_prot:1141 Shatter 16095 (63%); member rogue_assassination:1143 Shatter 9648 (37%); CAST 克莱斯塔卢斯 Ground Spike 0 (0%)<br>gap 24.6 yd at 811 s -> 8.9 at death; closed by the victim +4.4 yd, by the tank +10.8 yd | replay/h35-realm5.html#t=823 ([截图](replay/h35-realm5-823.png)) | Krystallus：法师预散时往东坡走到 (1017.5,782.8)，地面践踏把坦克击退 8.8 码正好落到法师 7.5 码处；石化后散开 13 个候选全被地面高度拒绝（坡地），碎裂吃坦克 16.1k + 盗贼 9.6k | 本批不修：坡地+击退方向的组合，属 Krystallus 地形遗留（记忆 hos-krystallus-shatter）；第 34 项的走近规则未参与 |

## 逐次倒推

### 1. h35/realm1 1827 s (30:27) rogue_assassination:1143

```
== rogue_assassination:1143 died at 1827.7 s; tank paladin_prot:1141; window 1812.7-1827.7 s
 1812 hp 17304/18524 gap   3.6
 1813 hp 17304/18524 gap   4.9 moved v 0.0 t 1.3 (gap +1.3)
 1814 hp 17304/18524 gap  12.9 moved v 0.0 t 7.9 (gap +7.9)
 1815 hp 17304/18524 gap  12.9 moved v 0.0 t 0.0 (gap -0.0)
 1816 hp 17304/18524 gap  12.9 moved v 0.0 t 0.0 (gap -0.0)
 1817 hp 17304/18524 gap  12.9 moved v 0.9 t 3.1 (gap +0.1) | tank did: reach melee
 1818 hp 17304/18524 gap   4.5 moved v 7.4 t 2.7 (gap -7.6) | near: 黑暗符文唤雷者#350@4->paladin_prot:1141, 铁魔像看守者#352@9->paladin_prot:1141 | tank did: reach melee
 1819 hp 17304/18524 gap   4.8 moved v 2.7 t 3.3 (gap +0.3) | near: 黑暗符文唤雷者#350@1->paladin_prot:1141, 铁魔像看守者#352@4->paladin_prot:1141 | tank did: tank face
 1820 hp 14970/18524 gap   4.8 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#350@1->paladin_prot:1141, 铁魔像看守者#352@4->paladin_prot:1141
      1820.1 hit   2334 铁魔像看守者#352 Ground Smash SPLASH(on paladin_prot:1141)
      1821.0 hit    595 卡德拉克#276 Glare of the Tribunal SPLASH(on 0)
 1821 hp 17262/18524 gap   4.8 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#352@1->shaman_elemental:1145, 黑暗符文唤雷者#350@1->paladin_prot:1141
 1822 hp 17262/18524 gap   4.3 moved v 0.0 t 1.5 (gap -0.5) | near: 铁魔像看守者#352@7->shaman_elemental:1145, 黑暗符文保卫者#359@9->priest_disc:1142, 黑暗符文保卫者#360@9->priest_disc:1142, 黑暗符文保卫者#361@9->priest_disc:1142 | tank did: judgement of wisdom
 1823 hp 17262/18524 gap   1.4 moved v 7.0 t 7.9 (gap +6.7) | near: 黑暗符文保卫者#359@3->paladin_prot:1141, 黑暗符文保卫者#360@3->priest_disc:1142, 黑暗符文保卫者#361@3->priest_disc:1142, 铁魔像看守者#352@4->paladin_prot:1141 | tank did: tank assist
 1824 hp 17262/18524 gap   6.1 moved v 8.0 t 0.6 (gap +5.8) | near: 黑暗符文保卫者#360@9->paladin_prot:1141, 黑暗符文保卫者#359@9->paladin_prot:1141, 黑暗符文保卫者#361@9->paladin_prot:1141, 铁魔像看守者#352@9->paladin_prot:1141 | tank did: tank face
 1825 hp 17262/18524 gap   4.0 moved v 5.0 t 1.2 (gap -2.4) | near: Dark Matter Target#356@4->0, 黑暗符文保卫者#360@4->paladin_prot:1141, 铁魔像看守者#352@4->paladin_prot:1141, 黑暗符文保卫者#361@5->paladin_prot:1141, 黑暗符文保卫者#359@6->paladin_prot:1141 | tank did: tank face
      1825.9 hit   4842 Dark Matter Target#356 Dark Matter SPLASH(on 0)
 1826 hp 12420/18524 gap   8.5 moved v 5.0 t 0.5 (gap +4.6) | near: Dark Matter Target#356@2->0, 铁魔像看守者#352@7->paladin_prot:1141, 黑暗符文保卫者#360@7->paladin_prot:1141, 黑暗符文保卫者#361@9->paladin_prot:1141, 黑暗符文保卫者#359@9->paladin_prot:1141
 1827 hp 12420/18524 gap  10.4 moved v 2.1 t 0.0 (gap +1.9) | near: Dark Matter Target#356@4->0, 铁魔像看守者#352@8->paladin_prot:1141, 黑暗符文保卫者#360@9->paladin_prot:1141 | tank did: tank assist
      1827.7 hit  13619 黑暗符文保卫者#361 Cleave SPLASH(on paladin_prot:1141)
   damage in window: SPLASH 黑暗符文保卫者 Cleave 13619 (64%); SPLASH Dark Matter Target Dark Matter 4842 (23%); SPLASH 铁魔像看守者 Ground Smash 2334 (11%); SPLASH 卡德拉克 Glare of the Tribunal 595 (3%)
   gap 12.9 yd at 1814 s -> 10.4 at death; closed by the victim -0.8 yd, by the tank -8.0 yd
```

### 2. h35/realm3 1789 s (29:49) mage_fire:1144

```
== mage_fire:1144 died at 1789.1 s; tank paladin_prot:1141; window 1774.1-1789.1 s
 1774 hp  9476/15593 gap  16.9 | near: Dark Matter Target#347@8->0 | tank did: cleanse magic on party
 1775 hp  9476/15593 gap  15.4 moved v 5.6 t 0.8 (gap -1.4)
 1776 hp 14435/15593 gap  15.4 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1777 hp 14435/15593 gap  15.4 moved v 0.0 t 0.0 (gap -0.0) | tank did: judgement of wisdom
 1778 hp 14435/15593 gap  15.4 moved v 0.0 t 0.0 (gap -0.0)
 1779 hp 15593/15593 gap  11.7 moved v 0.0 t 3.7 (gap -3.7) | near: 黑暗符文保卫者#352@7->paladin_prot:1141
 1780 hp 15593/15593 gap  10.5 moved v 3.2 t 5.5 (gap +0.2) | near: 灼热凝视#353@8->0
      1780.9 hit      0 卡德拉克#268 Glare of the Tribunal SPLASH(on 0)
 1781 hp 15593/15593 gap  13.8 moved v 3.5 t 0.3 (gap +3.3) | near: 灼热凝视#353@10->0
 1782 hp 15593/15593 gap  15.5 moved v 2.1 t 0.0 (gap +1.7)
 1783 hp 15593/15593 gap  14.0 moved v 0.0 t 4.9 (gap -1.5)
      1783.9 hit    964 黑暗符文唤雷者#341 Lightning Bolt TARGETED
 1784 hp 14629/15593 gap  19.6 moved v 0.0 t 7.4 (gap +5.5)
 1785 hp 14629/15593 gap  17.6 moved v 0.0 t 4.4 (gap -2.0)
 1786 hp 14629/15593 gap  21.9 moved v 0.0 t 4.3 (gap +4.3) | tank did: consecration
      1786.9 hit    608 卡德拉克#268 Glare of the Tribunal SPLASH(on 0)
 1787 hp  6288/15593 gap  19.5 moved v 0.0 t 2.4 (gap -2.4) | near: 黑暗符文保卫者#352@2->mage_fire:1144
      1787.2 hit   4106 黑暗符文唤雷者#321 Lightning Bolt TARGETED
      1787.4 hit   4823 黑暗符文保卫者#352 Charge TARGETED
      1787.6 hit      0 黑暗符文保卫者#352 melee TARGETED
 1788 hp  6288/15593 gap  13.9 moved v 0.0 t 5.6 (gap -5.6) | near: 黑暗符文保卫者#351@3->mage_fire:1144 | tank did: cleanse magic on party
      1788.4 hit      0 卡德拉克#268 Glare of the Tribunal SPLASH(on 0)
      1788.6 hit   1502 黑暗符文保卫者#351 Charge TARGETED
 1789 hp     0/13453 gap  10.1 moved v 0.0 t 4.1 (gap -3.9)
      1789.1 hit   5056 黑暗符文唤雷者#341 Lightning Bolt TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 10126 (59%); TARGETED 黑暗符文保卫者 Charge 6325 (37%); SPLASH 卡德拉克 Glare of the Tribunal 608 (4%); TARGETED 黑暗符文保卫者 melee 0 (0%)
   gap 21.9 yd at 1786 s -> 10.1 at death; closed by the victim +0.0 yd, by the tank +11.8 yd
```

### 3. h35/realm5 826 s (13:46) mage_fire:1144

```
== mage_fire:1144 died at 826.6 s; tank paladin_prot:1141; window 811.6-826.6 s
  811 hp 12656/16473 gap  24.6
  812 hp 12656/16473 gap  20.1 moved v 4.9 t 0.0 (gap -4.5)
      812.6 hit      0 克莱斯塔卢斯#92 Ground Spike CAST(on him; meleeing paladin_prot:1141)
  813 hp 15804/16473 gap  14.5 moved v 6.2 t 0.0 (gap -5.6) | tank did: holy shield
  814 hp 15804/16473 gap  14.0 moved v 6.4 t 0.0 (gap -0.5)
  815 hp 15804/16473 gap  14.7 moved v 4.4 t 0.0 (gap +0.7)
  816 hp 16473/16473 gap  18.5 moved v 6.2 t 2.6 (gap +4.3) | tank did: tank face
  817 hp 16473/16473 gap  20.7 moved v 3.0 t 0.0 (gap +2.2)
  818 hp 16473/16473 gap  12.4 moved v 0.0 t 8.8 (gap -8.4)
  819 hp 16473/16473 gap   7.5 moved v 0.0 t 5.5 (gap -4.8)
  820 hp 16473/16473 gap   7.5 moved v 0.0 t 0.0 (gap -0.0)
  821 hp 16473/16473 gap   7.6 moved v 0.9 t 0.0 (gap +0.1)
  822 hp 16473/16473 gap   5.3 moved v 3.3 t 0.0 (gap -2.3) | tank did: holy shield
  823 hp 16473/16473 gap   6.6 moved v 2.3 t 0.0 (gap +1.3)
  824 hp 16473/16473 gap   8.5 moved v 1.9 t 0.0 (gap +1.8)
  825 hp 16473/16473 gap   8.9 moved v 0.4 t 0.0 (gap +0.4)
  826 hp 16473/16473 gap   8.9 moved v 0.0 t 0.0 (gap -0.0)
      826.6 hit  16095 paladin_prot:1141#141 Shatter member
      826.6 hit   9648 rogue_assassination:1143#143 Shatter member
   damage in window: member paladin_prot:1141 Shatter 16095 (63%); member rogue_assassination:1143 Shatter 9648 (37%); CAST 克莱斯塔卢斯 Ground Spike 0 (0%)
   gap 24.6 yd at 811 s -> 8.9 at death; closed by the victim +4.4 yd, by the tank +10.8 yd
```

