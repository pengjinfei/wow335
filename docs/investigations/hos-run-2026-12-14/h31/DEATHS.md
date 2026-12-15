# 死亡表：docs/investigations/hos-run-2026-12-14/h31

8 场，3 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h31/realm3 | 909 s (15:09) | mage_fire:1144 | pack 504 1xDark Rune Controller, 3xCrystalline Shardling (19 yd) | damage in window: member priest_disc:1142 Shatter 14599 (71%); CAST 克莱斯塔卢斯 Ground Spike 6104 (29%); TARGETED 晶化碎片 melee 0 (0%)<br>gap 54.7 yd at 909 s -> 54.7 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/h31-realm3.html#t=906 ([截图](replay/h31-realm3-906.png)) | 法师 41% 血时触发"残血走回治疗"（第 h9 项，ReachCombatTo 牧师 20 码），下一次石化时离牧师 12.5 码，碎裂 14.6k + 地刺 6.1k（伤害=基础×(30−距离)/30，脚本 spell_krystallus_shatter_effect） | 第 34 项：走回治疗/治疗走近坦克只走到离对方 30 码且有视线的点（碎裂半径外） |
| 2 | h31/realm6 | 704 s (11:44) | rogue_assassination:1143 | boss 549 Krystallus (24 yd) | damage in window: member paladin_prot:1141 Shatter 8185 (32%); member mage_fire:1144 Shatter 7763 (30%); member priest_disc:1142 Shatter 6275 (25%); CAST 克莱斯塔卢斯 Boulder Toss 3293 (13%)<br>gap 18.0 yd at 701 s -> 17.7 at death; closed by the victim +0.3 yd, by the tank +0.0 yd | replay/h31-realm6.html#t=701 ([截图](replay/h31-realm6-701.png)) | 第一次石化时全员最近间距 17.7–21.2 码，盗贼同时挨坦克/法师/牧师三份碎裂 8.2k+7.8k+6.3k 加飞石 3.3k（最大血量 18.5k）；近战贴 boss、坦克也贴 boss，散开后仍在 30 码内 | 本批不修：散开受房间与 2.5 码步长限制（记忆 hos-krystallus-shatter：15 码步长、预散 25 码试过无效）；计数石化时 <20 码的成员对，h32 看第 34 项是否顺带下降 |
| 3 | h31/realm6 | 749 s (12:29) | mage_fire:1144 | boss 549 Krystallus (35 yd) | damage in window: member paladin_prot:1141 Shatter 10622 (69%); SPLASH 克莱斯塔卢斯 Stomp 4747 (31%)<br>gap 26.8 yd at 734 s -> 12.7 at death; closed by the victim +9.6 yd, by the tank +4.9 yd | replay/h31-realm6.html#t=746 ([截图](replay/h31-realm6-746.png)) | 盗贼死后第三次石化，法师离坦克 12.7 码：牧师已在 41 码外，法师往坦克方向走（追击/近身），碎裂 10.6k + 践踏 4.7k | 同第 2 行；第 34 项只管走向治疗/坦克的两条规则 |

## 逐次倒推

### 1. h31/realm3 909 s (15:09) mage_fire:1144

```
== mage_fire:1144 died at 909.0 s; tank paladin_prot:1141; window 894.0-909.0 s
  894 hp 12852/16473 gap  39.3 | near: 晶化碎片#82@7->mage_fire:1144
      894.6 hit   6104 克莱斯塔卢斯#92 Ground Spike CAST(on him; meleeing paladin_prot:1141)
  895 hp  6748/16473 gap  39.3 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#82@7->mage_fire:1144
  896 hp  6748/16473 gap  39.3 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#82@7->mage_fire:1144
  897 hp  6748/16473 gap  39.3 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#82@3->mage_fire:1144, 晶化碎片#81@7->mage_fire:1144
  898 hp  6748/16473 gap  39.3 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#81@2->mage_fire:1144, 晶化碎片#82@2->mage_fire:1144
  899 hp  6748/16473 gap  39.3 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#81@2->mage_fire:1144, 晶化碎片#82@2->mage_fire:1144
  900 hp  6748/16473 gap  39.3 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#81@2->mage_fire:1144, 晶化碎片#82@2->mage_fire:1144
  901 hp  6748/16473 gap  39.3 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#81@2->mage_fire:1144, 晶化碎片#82@2->mage_fire:1144
  902 hp  6748/16473 gap  39.3 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#81@2->mage_fire:1144, 晶化碎片#82@2->mage_fire:1144
  903 hp  6748/16473 gap  39.3 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#81@2->mage_fire:1144, 晶化碎片#82@2->mage_fire:1144
  904 hp  6748/16473 gap  39.3 moved v 0.0 t 0.0 (gap -0.0) | near: 晶化碎片#81@2->mage_fire:1144, 晶化碎片#82@2->mage_fire:1144
  905 hp  6748/16473 gap  40.2 moved v 1.4 t 0.0 (gap +1.0) | near: 晶化碎片#81@2->mage_fire:1144, 晶化碎片#82@2->mage_fire:1144 | tank did: shield of righteousness
      905.2 hit      0 晶化碎片#82 melee TARGETED
      905.6 hit      0 晶化碎片#81 melee TARGETED
  906 hp  8542/16473 gap  43.9 moved v 7.2 t 0.0 (gap +3.7) | near: 晶化碎片#82@2->mage_fire:1144, 晶化碎片#81@2->mage_fire:1144
  907 hp  8542/16473 gap  47.5 moved v 7.4 t 0.0 (gap +3.6) | near: 晶化碎片#82@2->mage_fire:1144, 晶化碎片#81@2->mage_fire:1144
      907.2 hit      0 晶化碎片#82 melee TARGETED
      907.6 hit      0 晶化碎片#81 melee TARGETED
  908 hp  8542/16473 gap  51.9 moved v 7.5 t 0.0 (gap +4.4) | near: 晶化碎片#82@2->mage_fire:1144, 晶化碎片#81@2->mage_fire:1144
  909 hp     0/13453 gap  54.7 moved v 4.2 t 0.0 (gap +2.8) | near: 晶化碎片#81@1->priest_disc:1142, 晶化碎片#82@1->priest_disc:1142
      909.0 hit  14599 priest_disc:1142#142 Shatter member
   damage in window: member priest_disc:1142 Shatter 14599 (71%); CAST 克莱斯塔卢斯 Ground Spike 6104 (29%); TARGETED 晶化碎片 melee 0 (0%)
   gap 54.7 yd at 909 s -> 54.7 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 2. h31/realm6 704 s (11:44) rogue_assassination:1143

```
== rogue_assassination:1143 died at 704.6 s; tank paladin_prot:1141; window 689.6-704.6 s
  689 hp 18387/18524 gap   5.5 | near: 黑暗符文控制者#46@2->paladin_prot:1141, 被腐蚀的碎片#218@2->rogue_assassination:1143, 克莱斯塔卢斯#92@5->paladin_prot:1141
      689.9 hit   3293 克莱斯塔卢斯#92 Boulder Toss CAST(on him; meleeing paladin_prot:1141)
  690 hp 15094/18524 gap   5.5 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文控制者#46@2->paladin_prot:1141, 被腐蚀的碎片#218@4->paladin_prot:1141, 克莱斯塔卢斯#92@5->paladin_prot:1141 | tank did: holy shield
  691 hp 15094/18524 gap   5.5 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文控制者#46@2->paladin_prot:1141, 被腐蚀的碎片#218@4->paladin_prot:1141, 克莱斯塔卢斯#92@5->paladin_prot:1141
  692 hp 15094/18524 gap   4.3 moved v 1.2 t 0.0 (gap -1.2) | near: 被腐蚀的碎片#218@3->paladin_prot:1141, 克莱斯塔卢斯#92@5->paladin_prot:1141
  693 hp 15094/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0) | near: 被腐蚀的碎片#218@3->paladin_prot:1141, 克莱斯塔卢斯#92@5->paladin_prot:1141
  694 hp 15094/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0) | near: 被腐蚀的碎片#218@3->paladin_prot:1141, 克莱斯塔卢斯#92@5->paladin_prot:1141
  695 hp 15094/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0) | near: 克莱斯塔卢斯#92@5->paladin_prot:1141 | tank did: hammer of wrath
  696 hp 15094/18524 gap   9.5 moved v 9.0 t 8.9 (gap +13.1)
  697 hp 15094/18524 gap   8.5 moved v 2.2 t 1.1 (gap -0.8)
  698 hp 15094/18524 gap  12.1 moved v 4.6 t 0.0 (gap +3.5)
  699 hp 15094/18524 gap  12.3 moved v 2.6 t 0.0 (gap +0.2)
  700 hp 15094/18524 gap  15.1 moved v 2.9 t 0.0 (gap +2.8) | tank did: hand of freedom on party
  701 hp 16475/18524 gap  18.0 moved v 3.6 t 0.0 (gap +2.9)
  702 hp 16475/18524 gap  17.9 moved v 1.5 t 0.0 (gap -0.1)
  703 hp 16475/18524 gap  17.7 moved v 0.4 t 0.0 (gap -0.2)
  704 hp 17856/18524 gap  17.7 moved v 0.0 t 0.0 (gap -0.0)
      704.6 hit   8185 paladin_prot:1141#141 Shatter member
      704.6 hit   6275 priest_disc:1142#142 Shatter member
      704.6 hit   7763 mage_fire:1144#144 Shatter member
   damage in window: member paladin_prot:1141 Shatter 8185 (32%); member mage_fire:1144 Shatter 7763 (30%); member priest_disc:1142 Shatter 6275 (25%); CAST 克莱斯塔卢斯 Boulder Toss 3293 (13%)
   gap 18.0 yd at 701 s -> 17.7 at death; closed by the victim +0.3 yd, by the tank +0.0 yd
```

### 3. h31/realm6 749 s (12:29) mage_fire:1144

```
== mage_fire:1144 died at 749.6 s; tank paladin_prot:1141; window 734.6-749.6 s
  734 hp 11777/16473 gap  26.8
  735 hp 11777/16473 gap  26.8 moved v 0.0 t 0.0 (gap -0.0)
  736 hp 11777/16473 gap  24.0 moved v 0.0 t 2.8 (gap -2.8) | tank did: tank face
      736.8 hit   4747 克莱斯塔卢斯#92 Stomp SPLASH(on paladin_prot:1141)
  737 hp  7030/16473 gap  17.4 moved v 3.6 t 3.1 (gap -6.7) | tank did: hammer of the righteous
  738 hp  7030/16473 gap  10.8 moved v 7.1 t 0.0 (gap -6.6)
  739 hp  7030/16473 gap  10.6 moved v 1.0 t 0.0 (gap -0.1)
  740 hp  7030/16473 gap  10.3 moved v 0.9 t 0.0 (gap -0.3)
  741 hp  7030/16473 gap  12.7 moved v 1.4 t 7.2 (gap +2.0)
  742 hp  7030/16473 gap  12.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: judgement of wisdom
  743 hp  7030/16473 gap  12.7 moved v 0.0 t 0.0 (gap -0.0)
  744 hp  7030/16473 gap  12.7 moved v 0.0 t 0.0 (gap -0.0)
  745 hp  7030/16473 gap  12.7 moved v 0.0 t 0.0 (gap -0.0)
  746 hp  7030/16473 gap  12.7 moved v 0.0 t 0.0 (gap -0.0)
  747 hp  7030/16473 gap  12.7 moved v 0.0 t 0.0 (gap -0.0)
  748 hp  7030/16473 gap  12.7 moved v 0.0 t 0.0 (gap -0.0)
  749 hp  7030/16473 gap  12.7 moved v 0.0 t 0.0 (gap -0.0)
      749.6 hit  10622 paladin_prot:1141#141 Shatter member
   damage in window: member paladin_prot:1141 Shatter 10622 (69%); SPLASH 克莱斯塔卢斯 Stomp 4747 (31%)
   gap 26.8 yd at 734 s -> 12.7 at death; closed by the victim +9.6 yd, by the tank +4.9 yd
```

