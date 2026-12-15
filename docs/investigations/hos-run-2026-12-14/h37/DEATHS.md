# 死亡表：docs/investigations/hos-run-2026-12-14/h37

8 场，3 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h37/realm3 | 1637 s (27:17) | mage_fire:1144 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (25 yd) | damage in window: TARGETED 黑暗符文保卫者 Charge 10708 (53%); CAST 黑暗符文唤雷者 Lightning Bolt 9448 (47%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%)<br>gap 23.2 yd at 1630 s -> 18.1 at death; closed by the victim +1.7 yd, by the tank +3.3 yd | replay/h37-realm3.html#t=1634 ([截图](replay/h37-realm3-1634.png)) | 护卫冲锋 5.1k 后 1 s 内两只唤雷者停在楼梯脚（离集合点 31 码，(940–947,369–373)）读条，坦克按第 20/26 项把离集合点 20 码外的唤雷者排除出目标、不走过去，远程点在 38 码外打不到也打断不到（风剪 25 码），两发闪电箭 9.4k | 第 37 项：坦克的"楼梯上"界线 20→35 码（h30–h37 非坦克吃的闪电箭 80% 来自 20–35 码的唤雷者，h18 的楼梯死亡在 32–44 码）；近战仍用 20 码 |
| 2 | h37/realm3 | 1707 s (28:27) | shaman_elemental:1145 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (21 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 30110 (62%); CAST 黑暗符文唤雷者 Lightning Bolt 15730 (33%); SPLASH 卡德拉克 Glare of the Tribunal 2348 (5%)<br>gap 30.9 yd at 1707 s -> 30.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/h37-realm3.html#t=1704 ([截图](replay/h37-realm3-1704.png)) | 四只唤雷者停在楼梯脚（离集合点 31 码，(940–947,369–373)）读条，坦克按第 20/26 项把离集合点 20 码外的唤雷者排除出目标、不走过去，远程点在 38 码外打不到也打断不到（风剪 25 码），1690–1707 连续对萨满放箭 15 s 无人碰（hp 不变） | 第 37 项（同上） |
| 3 | h37/realm3 | 1719 s (28:39) | priest_disc:1142 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (20 yd) | damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 26584 (100%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%)<br>gap 32.6 yd at 1707 s -> 25.5 at death; closed by the victim +0.0 yd, by the tank +7.1 yd | replay/h37-realm3.html#t=1716 ([截图](replay/h37-realm3-1716.png)) | 同一批停在楼梯脚的唤雷者转打牧师，26.6k 闪电箭；萨满死后全队无人能打到它们 | 第 37 项（同上） |

## 逐次倒推

### 1. h37/realm3 1637 s (27:17) mage_fire:1144

```
== mage_fire:1144 died at 1637.5 s; tank paladin_prot:1141; window 1622.5-1637.5 s
 1622 hp 12712/16473 gap  12.6 | near: 卡德拉克#286@9->0
 1623 hp 12712/16473 gap  12.3 moved v 4.8 t 8.1 (gap -0.5) | tank did: cleanse magic on party
 1624 hp 12712/16473 gap  12.7 moved v 7.6 t 8.1 (gap -0.4)
 1625 hp 13953/16473 gap  19.0 moved v 2.4 t 8.1 (gap +6.2)
 1626 hp 13953/16473 gap  19.4 moved v 0.0 t 0.3 (gap +0.3)
 1627 hp 13953/16473 gap  19.4 moved v 0.0 t 0.0 (gap -0.0)
 1628 hp 15194/16473 gap  19.4 moved v 0.0 t 0.0 (gap -0.0)
 1629 hp 15194/16473 gap  20.4 moved v 0.0 t 5.8 (gap +1.1)
 1630 hp 15194/16473 gap  23.2 moved v 0.0 t 6.2 (gap +2.7)
 1631 hp 16473/16473 gap  21.0 moved v 0.0 t 4.6 (gap -2.2)
      1631.3 hit      0 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
 1632 hp 16473/16473 gap  23.2 moved v 0.0 t 4.6 (gap +2.2)
 1633 hp 16473/16473 gap  18.9 moved v 1.8 t 5.5 (gap -4.2) | tank did: hand of reckoning
 1634 hp 16473/16473 gap  21.5 moved v 0.0 t 4.2 (gap +2.6) | tank did: set facing
 1635 hp 16473/16473 gap  20.1 moved v 0.0 t 2.5 (gap -1.4) | near: 黑暗符文保卫者#345@9->mage_fire:1144 | tank did: tribunal flee searing gaze
 1636 hp  7025/16473 gap  22.2 moved v 0.0 t 3.8 (gap +2.1) | near: 黑暗符文保卫者#345@6->paladin_prot:1141 | tank did: set facing
      1636.0 hit   5111 黑暗符文保卫者#345 Charge TARGETED
      1636.5 hit   4337 黑暗符文唤雷者#339 Lightning Bolt CAST(on him; meleeing shaman_elemental:1145)
      1636.9 hit   5111 黑暗符文唤雷者#338 Lightning Bolt CAST(on him; meleeing shaman_elemental:1145)
 1637 hp     0/13453 gap  18.1 moved v 0.0 t 4.1 (gap -4.1) | near: 黑暗符文保卫者#344@2->paladin_prot:1141
      1637.5 hit   5597 黑暗符文保卫者#344 Charge TARGETED
   damage in window: TARGETED 黑暗符文保卫者 Charge 10708 (53%); CAST 黑暗符文唤雷者 Lightning Bolt 9448 (47%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%)
   gap 23.2 yd at 1630 s -> 18.1 at death; closed by the victim +1.7 yd, by the tank +3.3 yd
```

### 2. h37/realm3 1707 s (28:27) shaman_elemental:1145

```
== shaman_elemental:1145 died at 1707.1 s; tank paladin_prot:1141; window 1692.1-1707.1 s
 1692 hp 14873/17239 gap  25.5
 1693 hp 15134/17239 gap  25.5 moved v 0.0 t 0.0 (gap -0.0)
      1693.6 hit   2105 黑暗符文唤雷者#339 Lightning Bolt CAST(on him; meleeing priest_disc:1142)
 1694 hp 17239/17239 gap  25.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: shield of righteousness
      1694.3 hit    576 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
      1694.9 hit   4330 黑暗符文唤雷者#359 Lightning Bolt CAST(on him; meleeing priest_disc:1142)
 1695 hp 13716/17239 gap  25.5 moved v 0.0 t 0.0 (gap -0.0)
      1695.8 hit    597 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
      1695.9 hit   4058 黑暗符文唤雷者#360 Lightning Bolt TARGETED
 1696 hp  9658/17239 gap  25.5 moved v 0.0 t 0.0 (gap -0.0)
 1697 hp  9658/17239 gap  25.5 moved v 0.0 t 0.0 (gap -0.0)
 1698 hp 15396/17239 gap  24.4 moved v 0.0 t 3.7 (gap -1.1)
      1698.8 hit    565 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
 1699 hp 15396/17239 gap  23.9 moved v 0.0 t 8.0 (gap -0.5)
      1700.0 hit   4763 黑暗符文唤雷者#360 Lightning Bolt TARGETED
 1700 hp 10633/17239 gap  24.1 moved v 0.0 t 1.3 (gap +0.2)
      1701.0 hit   3862 黑暗符文唤雷者#375 Lightning Bolt TARGETED
 1701 hp  8059/17239 gap  24.1 moved v 0.0 t 0.0 (gap -0.0)
 1702 hp 12705/17239 gap  24.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: lay on hands on party
      1702.2 hit   5009 黑暗符文唤雷者#339 Lightning Bolt TARGETED
      1702.4 hit   4534 黑暗符文唤雷者#359 Lightning Bolt TARGETED
 1703 hp 13291/17239 gap  24.1 moved v 0.0 t 0.0 (gap -0.0)
      1703.3 hit    610 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
 1704 hp 10179/17239 gap  23.1 moved v 1.8 t 6.3 (gap -1.0) | tank did: set facing
      1704.3 hit      0 黑暗符文唤雷者#376 Lightning Bolt CAST(on him; meleeing paladin_prot:1141)
      1704.4 hit   3112 黑暗符文唤雷者#375 Lightning Bolt TARGETED
 1705 hp 10179/17239 gap  25.3 moved v 0.0 t 4.8 (gap +2.2) | tank did: set facing
      1705.9 hit   4772 黑暗符文唤雷者#360 Lightning Bolt TARGETED
      1705.9 hit   4951 黑暗符文唤雷者#339 Lightning Bolt CAST(on him; meleeing priest_disc:1142)
 1706 hp   456/17239 gap  25.3 moved v 0.0 t 0.0 (gap -0.0)
 1707 hp     0/14149 gap  30.9 moved v 0.0 t 5.7 (gap +5.6)
      1707.1 hit   4344 黑暗符文唤雷者#359 Lightning Bolt CAST(on him; meleeing priest_disc:1142)
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 30110 (62%); CAST 黑暗符文唤雷者 Lightning Bolt 15730 (33%); SPLASH 卡德拉克 Glare of the Tribunal 2348 (5%)
   gap 30.9 yd at 1707 s -> 30.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 3. h37/realm3 1719 s (28:39) priest_disc:1142

```
== priest_disc:1142 died at 1719.6 s; tank paladin_prot:1141; window 1704.6-1719.6 s
 1704 hp 17050/17050 gap  24.8 | tank did: set facing
 1705 hp 17050/17050 gap  27.0 moved v 0.0 t 4.8 (gap +2.2) | tank did: set facing
 1706 hp 17050/17050 gap  27.0 moved v 0.0 t 0.0 (gap -0.0)
 1707 hp 17050/17050 gap  32.6 moved v 0.0 t 5.7 (gap +5.6)
      1707.8 hit      0 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
 1708 hp 17050/17050 gap  29.8 moved v 0.0 t 4.2 (gap -2.8)
 1709 hp 17050/17050 gap  28.7 moved v 0.0 t 1.7 (gap -1.1) | tank did: tribunal flee searing gaze
 1710 hp 17050/17050 gap  28.6 moved v 0.0 t 0.2 (gap -0.1) | tank did: tribunal return to hold
      1710.8 hit      0 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
 1711 hp 17050/17050 gap  23.2 moved v 0.0 t 5.4 (gap -5.4) | tank did: cleanse
      1711.3 hit      0 黑暗符文唤雷者#359 Lightning Bolt TARGETED
 1712 hp 17050/17050 gap  23.2 moved v 0.0 t 0.5 (gap +0.0) | tank did: tank assist
      1712.3 hit      0 卡德拉克#286 Glare of the Tribunal SPLASH(on 0)
 1713 hp 17050/17050 gap  23.2 moved v 0.0 t 0.2 (gap -0.0) | tank did: tribunal flee searing gaze
      1713.9 hit   2319 黑暗符文唤雷者#376 Lightning Bolt TARGETED
 1714 hp 10128/17050 gap  23.2 moved v 0.0 t 1.6 (gap -0.0) | tank did: hand of reckoning
      1714.6 hit   4603 黑暗符文唤雷者#360 Lightning Bolt TARGETED
      1714.9 hit   4108 黑暗符文唤雷者#359 Lightning Bolt TARGETED
      1715.0 hit   4350 黑暗符文唤雷者#339 Lightning Bolt TARGETED
 1715 hp  3605/17050 gap  23.2 moved v 0.0 t 0.0 (gap -0.0) | tank did: tribunal flee dark matter
 1716 hp  3605/17050 gap  25.5 moved v 0.0 t 2.4 (gap +2.3) | tank did: set facing
      1716.8 hit      0 黑暗符文唤雷者#375 Lightning Bolt TARGETED
 1717 hp  1546/17050 gap  25.5 moved v 0.0 t 0.0 (gap -0.0)
      1717.2 hit   2059 黑暗符文唤雷者#376 Lightning Bolt TARGETED
 1718 hp  1546/17050 gap  25.5 moved v 0.0 t 0.0 (gap -0.0)
 1719 hp     0/13890 gap  25.5 moved v 0.0 t 0.0 (gap -0.0)
      1719.3 hit   4389 黑暗符文唤雷者#360 Lightning Bolt TARGETED
      1719.6 hit   4756 黑暗符文唤雷者#339 Lightning Bolt TARGETED
   damage in window: TARGETED 黑暗符文唤雷者 Lightning Bolt 26584 (100%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%)
   gap 32.6 yd at 1707 s -> 25.5 at death; closed by the victim +0.0 yd, by the tank +7.1 yd
```

