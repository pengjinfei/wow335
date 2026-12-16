# 死亡表：docs/investigations/pos-ambush-2026-12-15/e2b

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | e2b/realm5 | 1485 s (24:45) | mage_fire:1134 | boss 918 1xIck, 1xPlagueborn Horror (29 yd) | damage in window: TARGETED 天灾恶灵 melee 22512 (52%); DOT 天灾恶灵 Pustulant Flesh 14796 (34%); SPLASH 爆裂之珠 Explosive Barrage 5994 (14%)<br>gap 62.2 yd at 1485 s -> 62.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/e2b-realm5.html#t=1482 (数据目录截图 `replay/e2b-realm5-1482.png`) | 1450.554 坦克身体引 202156，回撤时未建仇恨，法师离坦约 48 码扛怪 | F 单列 917，坦克先远程拉 202156，队员在坦位等 |
| 2 | e2b/realm7 | 1567 s (26:07) | priest_disc:1132 | pack 842 1xPlagueborn Horror (24 yd) | damage in window: SPLASH 爆裂之珠 Explosive Barrage 16761 (91%); CAST 科瑞克 Shadow Bolt 1753 (9%)<br>gap 36.3 yd at 1553 s -> 16.2 at death; closed by the victim +17.1 yd, by the tank +4.0 yd | replay/e2b-realm7.html#t=1564 (数据目录截图 `replay/e2b-realm7-1564.png`) | 1564.66 躲开自己的球后追疗，走入队友留下的三颗球 | F 弹幕施法中限制非低血追疗，保留治疗和躲避 |

## 逐次倒推

### 1. e2b/realm5 1485 s (24:45) mage_fire:1134

```
== mage_fire:1134 died at 1485.8 s; tank paladin_prot:1131; window 1470.8-1485.8 s
 1470 hp  7546/16473 gap  48.3 | near: 天灾恶灵#186@3->mage_fire:1134
 1471 hp 11683/16473 gap  48.3 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@3->mage_fire:1134 | tank did: consecration
      1471.6 hit   4074 天灾恶灵#186 melee TARGETED
 1472 hp 13528/16473 gap  48.3 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@3->mage_fire:1134
 1473 hp 16101/16473 gap  48.3 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@3->mage_fire:1134
      1473.1 hit   3854 天灾恶灵#186 melee TARGETED
 1474 hp 16101/16473 gap  48.3 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@3->mage_fire:1134 | tank did: hammer of the righteous
      1474.6 hit   1800 天灾恶灵#186 melee TARGETED
 1475 hp 14301/16473 gap  48.3 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@3->mage_fire:1134
      1475.7 hit   8802 天灾恶灵#186 Pustulant Flesh DOT
 1476 hp  5499/16473 gap  48.3 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@3->mage_fire:1134
 1477 hp  5439/16473 gap  48.3 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@3->mage_fire:1134
      1477.1 hit   3297 天灾恶灵#186 melee TARGETED
 1478 hp  6656/16473 gap  48.3 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@3->mage_fire:1134
      1478.6 hit      0 天灾恶灵#186 melee TARGETED
 1479 hp  9909/16473 gap  48.3 moved v 0.0 t 0.0 (gap -0.0) | near: 天灾恶灵#186@3->mage_fire:1134
 1480 hp 14470/16473 gap  47.4 moved v 3.4 t 3.7 (gap -1.1) | near: 天灾恶灵#186@2->mage_fire:1134, 爆裂之珠#383@3->0
      1480.1 hit    140 天灾恶灵#186 melee TARGETED
      1480.7 hit   2997 天灾恶灵#186 Pustulant Flesh DOT
 1481 hp 14735/16473 gap  48.7 moved v 3.3 t 3.3 (gap +1.4) | near: 天灾恶灵#186@2->mage_fire:1134, 爆裂之珠#383@5->0
      1481.6 hit   3089 天灾恶灵#186 melee TARGETED
 1482 hp 11646/16473 gap  54.5 moved v 1.7 t 5.2 (gap +5.9) | near: 爆裂之珠#388@0->0, 天灾恶灵#186@2->mage_fire:1134, 爆裂之珠#383@7->0
 1483 hp  8615/16473 gap  56.1 moved v 0.0 t 1.8 (gap +1.6) | near: 爆裂之珠#388@0->0, 天灾恶灵#186@2->mage_fire:1134, 爆裂之珠#383@7->0
      1483.1 hit   3031 天灾恶灵#186 melee TARGETED
 1484 hp  8615/16473 gap  60.3 moved v 0.0 t 4.9 (gap +4.2) | near: 爆裂之珠#393@0->0, 爆裂之珠#388@0->0, 天灾恶灵#186@2->mage_fire:1134, 爆裂之珠#383@7->0
      1484.6 hit   3227 天灾恶灵#186 melee TARGETED
 1485 hp  5388/16473 gap  62.2 moved v 0.0 t 2.1 (gap +1.9) | near: 爆裂之珠#393@0->0, 爆裂之珠#388@0->0, 天灾恶灵#186@2->mage_fire:1134, 爆裂之珠#383@7->0
      1485.7 hit   2997 天灾恶灵#186 Pustulant Flesh DOT
      1485.8 hit   5994 爆裂之珠#388 Explosive Barrage SPLASH(on 0)
   damage in window: TARGETED 天灾恶灵 melee 22512 (52%); DOT 天灾恶灵 Pustulant Flesh 14796 (34%); SPLASH 爆裂之珠 Explosive Barrage 5994 (14%)
   gap 62.2 yd at 1485 s -> 62.2 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 2. e2b/realm7 1567 s (26:07) priest_disc:1132

```
== priest_disc:1132 died at 1567.4 s; tank paladin_prot:1131; window 1552.4-1567.4 s
 1552 hp 15099/17050 gap  35.0
 1553 hp 15099/17050 gap  36.3 moved v 1.3 t 0.0 (gap +1.2)
 1554 hp 15099/17050 gap  35.2 moved v 1.1 t 0.0 (gap -1.1)
 1555 hp 15099/17050 gap  35.5 moved v 0.3 t 0.0 (gap +0.3)
 1556 hp 15099/17050 gap  34.3 moved v 1.8 t 0.0 (gap -1.2)
 1557 hp 13346/17050 gap  30.6 moved v 1.7 t 5.7 (gap -3.7)
      1557.3 hit   1753 科瑞克#154 Shadow Bolt CAST(on him; meleeing 0)
 1558 hp 13346/17050 gap  26.4 moved v 0.0 t 4.3 (gap -4.2) | tank did: set facing
 1559 hp 13346/17050 gap  25.7 moved v 0.0 t 0.8 (gap -0.7) | tank did: hammer of the righteous
 1560 hp 13346/17050 gap  25.7 moved v 0.0 t 0.0 (gap -0.0)
 1561 hp 14587/17050 gap  25.7 moved v 0.0 t 0.0 (gap -0.0)
 1562 hp 14587/17050 gap  25.7 moved v 0.0 t 0.0 (gap -0.0)
 1563 hp 14587/17050 gap  23.2 moved v 1.8 t 1.3 (gap -2.5) | near: 爆裂之珠#528@2->0 | tank did: ick and krick
 1564 hp 15828/17050 gap  15.5 moved v 5.2 t 5.7 (gap -8.4) | near: 爆裂之珠#528@7->0
 1565 hp 15828/17050 gap  11.7 moved v 4.9 t 1.0 (gap -3.9) | near: 爆裂之珠#533@2->0 | tank did: ick and krick
 1566 hp 15828/17050 gap  13.6 moved v 7.6 t 7.8 (gap +1.1) | near: 爆裂之珠#534@5->0, 爆裂之珠#529@9->0, 爆裂之珠#533@9->0, 爆裂之珠#525@10->0
 1567 hp     0/13890 gap  16.2 moved v 5.8 t 5.0 (gap +3.1) | near: 爆裂之珠#538@0->0, 爆裂之珠#529@3->0, 爆裂之珠#525@4->0, 科瑞克#154@5->0, 伊克#153@5->paladin_prot:1131, 爆裂之珠#527@5->0 ...
      1567.4 hit   5587 爆裂之珠#529 Explosive Barrage SPLASH(on 0)
      1567.4 hit   5587 爆裂之珠#527 Explosive Barrage SPLASH(on 0)
      1567.4 hit   5587 爆裂之珠#525 Explosive Barrage SPLASH(on 0)
   damage in window: SPLASH 爆裂之珠 Explosive Barrage 16761 (91%); CAST 科瑞克 Shadow Bolt 1753 (9%)
   gap 36.3 yd at 1553 s -> 16.2 at death; closed by the victim +17.1 yd, by the tank +4.0 yd
```
