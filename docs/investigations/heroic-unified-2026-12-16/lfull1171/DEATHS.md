# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/lfull1171

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | lfull1171/realm3 | 1946 s (32:26) | mage_fire:1144 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (24 yd) | damage in window: SPLASH 黑暗符文保卫者 Cleave 15403 (67%); TARGETED 黑暗符文保卫者 melee 4599 (20%); SPLASH 卡德拉克 Glare of the Tribunal 2981 (13%)<br>gap 23.8 yd at 1931 s -> 9.6 at death; closed by the victim +5.3 yd, by the tank +8.9 yd | replay/lfull1171-realm3.html#t=1943 ([截图](replay/lfull1171-realm3-1943.png)) | 坦克的单体嘲讽还剩 5 秒冷却时，炎爆术把一只护卫者的仇恨拉到法师身上；坦克 1945.5 秒用正义防御接回，身后带着两只护卫者走到法师旁边 | 只记账（H5-72）。躲顺劈的规则正常：两只护卫者走近后法师下一次思考就触发了 `tribunal ranged cleave`，但两记顺劈在同一毫秒落下，合计 15403。证据: events.tsv 1946.2 秒两条 42724，Playerbots 日志死亡前一拍 `T:tribunal ranged cleave` |
| 2 | lfull1171/realm3 | 2038 s (33:58) | priest_disc:1142 | summoned 1665 Tribunal of Ages waves: met in the room, not at the doors they come from (as players do on heroic) (21 yd) | damage in window: TARGETED 黑暗符文保卫者 Charge 12276 (72%); CAST 黑暗符文唤雷者 Lightning Bolt 4285 (25%); SPLASH 卡德拉克 Glare of the Tribunal 575 (3%); TARGETED 黑暗符文唤雷者 Lightning Bolt 0 (0%)<br>gap 28.7 yd at 2037 s -> 27.2 at death; closed by the victim +0.0 yd, by the tank +1.5 yd | replay/lfull1171-realm3.html#t=2035 ([截图](replay/lfull1171-realm3-2035.png)) | 新一波三只护卫者在 26–28 码外锁定牧师，坦克单体嘲讽剩 3 秒冷却，群嘲要等怪跑到坦克身边或打到人才放，2037.4 秒放出 | 只记账（H5-60 的剩余部分）。坦克 2 秒内接走四只中的三只，牧师渐隐术在冷却，2.1 秒吃三次冲锋加一次闪电箭 16561。证据: events.tsv 2036.7–2038.8 秒，PaladinActions.cpp SelectMeleeAggroedPartyMember |

## 逐次倒推

### 1. lfull1171/realm3 1946 s (32:26) mage_fire:1144

```
== mage_fire:1144 died at 1946.2 s; tank paladin_prot:1141; window 1931.2-1946.2 s
 1931 hp 15882/16473 gap  23.8
 1932 hp 15313/16473 gap  20.4 moved v 3.9 t 0.0 (gap -3.4)
      1932.2 hit    569 卡德拉克#305 Glare of the Tribunal SPLASH(on 0)
 1933 hp 15313/16473 gap  18.6 moved v 2.2 t 0.0 (gap -1.8)
      1933.8 hit    585 卡德拉克#305 Glare of the Tribunal SPLASH(on 0)
 1934 hp 14728/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
 1935 hp 14135/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
      1935.2 hit    593 卡德拉克#305 Glare of the Tribunal SPLASH(on 0)
 1936 hp 14135/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
 1937 hp 14135/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
 1938 hp 14135/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
 1939 hp 14135/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
      1939.8 hit    608 卡德拉克#305 Glare of the Tribunal SPLASH(on 0)
 1940 hp 13527/16473 gap  18.6 moved v 0.0 t 0.0 (gap -0.0)
 1941 hp 13527/16473 gap  18.5 moved v 0.1 t 0.0 (gap -0.1) | tank did: consecration
 1942 hp 13527/16473 gap  20.2 moved v 0.0 t 2.0 (gap +1.7)
      1942.8 hit    626 卡德拉克#305 Glare of the Tribunal SPLASH(on 0)
 1943 hp 16049/16473 gap  19.0 moved v 0.0 t 1.5 (gap -1.2)
 1944 hp 16049/16473 gap  14.5 moved v 0.0 t 5.9 (gap -4.5) | near: 黑暗符文保卫者#349@9->mage_fire:1144
 1945 hp 11450/16473 gap   7.2 moved v 0.0 t 7.3 (gap -7.3) | near: 黑暗符文保卫者#349@5->paladin_prot:1141 | tank did: tank face
      1945.1 hit   4599 黑暗符文保卫者#349 melee TARGETED
 1946 hp     0/13453 gap   9.6 moved v 0.0 t 2.7 (gap +2.5) | near: 黑暗符文保卫者#351@10->paladin_prot:1141, 黑暗符文保卫者#350@10->paladin_prot:1141
      1946.2 hit   8397 黑暗符文保卫者#350 Cleave SPLASH(on paladin_prot:1141)
      1946.2 hit   7006 黑暗符文保卫者#351 Cleave SPLASH(on paladin_prot:1141)
   damage in window: SPLASH 黑暗符文保卫者 Cleave 15403 (67%); TARGETED 黑暗符文保卫者 melee 4599 (20%); SPLASH 卡德拉克 Glare of the Tribunal 2981 (13%)
   gap 23.8 yd at 1931 s -> 9.6 at death; closed by the victim +5.3 yd, by the tank +8.9 yd
```

### 2. lfull1171/realm3 2038 s (33:58) priest_disc:1142

```
== priest_disc:1142 died at 2038.8 s; tank paladin_prot:1141; window 2023.8-2038.8 s
 2023 hp 14767/17050 gap  26.4 | near: Dark Matter#11@10->0
 2024 hp 14767/17050 gap  26.4 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 2025 hp 14767/17050 gap  26.4 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0 | tank did: tank assist
 2026 hp 14767/17050 gap  26.4 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 2027 hp 16057/17050 gap  26.4 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 2028 hp 16057/17050 gap  26.4 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 2029 hp 16057/17050 gap  26.4 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 2030 hp 16057/17050 gap  26.4 moved v 0.0 t 0.1 (gap -0.0) | near: Dark Matter#11@10->0 | tank did: tank assist
 2031 hp 16057/17050 gap  26.4 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
 2032 hp 16057/17050 gap  26.4 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
      2032.9 hit      0 卡德拉克#305 Glare of the Tribunal SPLASH(on 0)
 2033 hp 16057/17050 gap  26.2 moved v 0.0 t 0.8 (gap -0.2) | near: Dark Matter#11@10->0 | tank did: reach melee
 2034 hp 16057/17050 gap  26.2 moved v 0.0 t 0.0 (gap -0.0) | near: Dark Matter#11@10->0
      2034.4 hit      0 卡德拉克#305 Glare of the Tribunal SPLASH(on 0)
 2035 hp 16057/17050 gap  27.6 moved v 0.0 t 6.8 (gap +1.4) | near: Dark Matter#11@10->0 | tank did: reach melee
      2035.6 hit      0 黑暗符文唤雷者#392 Lightning Bolt TARGETED
 2036 hp 16057/17050 gap  25.3 moved v 0.0 t 4.1 (gap -2.3) | near: 黑暗符文保卫者#395@3->priest_disc:1142, Dark Matter#11@10->0, 黑暗符文保卫者#396@10->priest_disc:1142 | tank did: hammer of justice on enemy healer
      2036.7 hit   3975 黑暗符文保卫者#395 Charge TARGETED
      2037.0 hit   3957 黑暗符文保卫者#396 Charge TARGETED
 2037 hp  7550/17050 gap  28.7 moved v 0.0 t 5.5 (gap +3.4) | near: 黑暗符文保卫者#396@1->priest_disc:1142, 黑暗符文保卫者#395@6->paladin_prot:1141, Dark Matter Target#401@9->0, Dark Matter#11@10->0 | tank did: righteous defense on party
      2037.4 hit    575 卡德拉克#305 Glare of the Tribunal SPLASH(on 0)
 2038 hp  3206/17050 gap  27.2 moved v 0.0 t 1.6 (gap -1.5) | near: 黑暗符文保卫者#394@2->priest_disc:1142, 黑暗符文保卫者#396@6->paladin_prot:1141, Dark Matter Target#401@9->0, Dark Matter#11@10->0 | tank did: hand of reckoning
      2038.0 hit   4344 黑暗符文保卫者#394 Charge TARGETED
      2038.8 hit   4285 黑暗符文唤雷者#392 Lightning Bolt CAST(on him; meleeing paladin_prot:1141)
   damage in window: TARGETED 黑暗符文保卫者 Charge 12276 (72%); CAST 黑暗符文唤雷者 Lightning Bolt 4285 (25%); SPLASH 卡德拉克 Glare of the Tribunal 575 (3%); TARGETED 黑暗符文唤雷者 Lightning Bolt 0 (0%)
   gap 28.7 yd at 2037 s -> 27.2 at death; closed by the victim +0.0 yd, by the tank +1.5 yd
```

