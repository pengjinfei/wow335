# 死亡表：docs/investigations/hos-run-2026-12-14/h39b

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h39b/realm7 | 1919 s (31:59) | rogue_assassination:1143 | gossip 1660 Brann: start the Tribunal of Ages (10 yd) | damage in window: SPLASH 黑暗符文保卫者 Cleave 20038 (97%); SPLASH 卡德拉克 Glare of the Tribunal 568 (3%); SPLASH 铁魔像看守者 Ground Smash 0 (0%)<br>gap 10.4 yd at 1910 s -> 2.9 at death; closed by the victim +1.0 yd, by the tank +5.7 yd | replay/h39b-realm7.html#t=1916 ([截图](replay/h39b-realm7-1916.png)) | 盗贼打的是混在坦克身边护卫堆里的唤雷者（383），离三只打坦克的护卫 2–3 码；"近战离开顺劈"触发器只在目标是护卫/守护者时才查其他护卫的顺劈链，目标是唤雷者时整段不判，1915.8 与 1919.8 吃三发顺劈 20k | 第 38 项：目标是唤雷者时也查其他护卫的顺劈链（不查自身正面），走出顺劈 |

## 逐次倒推

### 1. h39b/realm7 1919 s (31:59) rogue_assassination:1143

```
== rogue_assassination:1143 died at 1919.8 s; tank paladin_prot:1141; window 1904.8-1919.8 s
 1904 hp 18524/18524 gap   4.0 | near: 黑暗符文唤雷者#367@3->paladin_prot:1141
 1905 hp 18524/18524 gap   4.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: hand of reckoning
 1906 hp 17956/18524 gap   4.0 moved v 0.0 t 0.0 (gap -0.0)
      1906.1 hit    568 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
 1907 hp 17956/18524 gap   4.0 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1908 hp 17956/18524 gap   4.0 moved v 0.0 t 0.0 (gap -0.0)
 1909 hp 17956/18524 gap   5.9 moved v 0.0 t 3.9 (gap +1.9) | near: 黑暗符文唤雷者#382@8->paladin_prot:1141, 黑暗符文唤雷者#383@8->paladin_prot:1141
 1910 hp 17956/18524 gap  10.4 moved v 0.0 t 5.3 (gap +4.5) | near: 黑暗符文唤雷者#382@6->paladin_prot:1141, 黑暗符文唤雷者#383@6->paladin_prot:1141 | tank did: drop target
 1911 hp 17956/18524 gap   9.5 moved v 0.0 t 1.0 (gap -0.9) | near: 黑暗符文唤雷者#383@5->paladin_prot:1141, 黑暗符文唤雷者#382@6->shaman_elemental:1145, 黑暗符文保卫者#384@10->paladin_prot:1141, 黑暗符文保卫者#385@10->paladin_prot:1141, 黑暗符文保卫者#386@10->paladin_prot:1141 | tank did: hammer of wrath
 1912 hp 17956/18524 gap   4.3 moved v 0.5 t 6.8 (gap -5.1) | near: 黑暗符文唤雷者#383@5->paladin_prot:1141, 黑暗符文保卫者#384@7->paladin_prot:1141, 黑暗符文保卫者#385@7->paladin_prot:1141, 黑暗符文保卫者#386@7->paladin_prot:1141 | tank did: drop target
 1913 hp 17956/18524 gap   2.4 moved v 3.4 t 0.5 (gap -1.5) | near: 黑暗符文唤雷者#383@2->paladin_prot:1141, 黑暗符文保卫者#384@3->paladin_prot:1141, 黑暗符文保卫者#385@3->paladin_prot:1141, 黑暗符文保卫者#386@3->paladin_prot:1141 | tank did: tribunal return to hold
 1914 hp 17956/18524 gap   2.0 moved v 1.6 t 1.8 (gap -1.6) | near: 黑暗符文保卫者#385@1->paladin_prot:1141, 黑暗符文唤雷者#383@2->mage_fire:1144, 黑暗符文保卫者#386@2->paladin_prot:1141, 黑暗符文保卫者#384@2->paladin_prot:1141
 1915 hp 17956/18524 gap   2.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#385@0->paladin_prot:1141, 黑暗符文保卫者#386@2->paladin_prot:1141, 黑暗符文唤雷者#383@2->mage_fire:1144, 黑暗符文保卫者#384@3->paladin_prot:1141, 铁魔像看守者#387@6->paladin_prot:1141
      1915.8 hit   6691 黑暗符文保卫者#386 Cleave SPLASH(on paladin_prot:1141)
 1916 hp 11265/18524 gap   2.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#385@0->paladin_prot:1141, 铁魔像看守者#387@1->paladin_prot:1141, 黑暗符文保卫者#386@2->paladin_prot:1141, 黑暗符文唤雷者#383@2->mage_fire:1144, 黑暗符文保卫者#384@3->paladin_prot:1141 | tank did: holy shield
 1917 hp 12461/18524 gap   2.4 moved v 2.1 t 1.7 (gap +1.7) | near: 铁魔像看守者#387@1->paladin_prot:1141, 黑暗符文保卫者#386@1->paladin_prot:1141, 黑暗符文保卫者#385@2->paladin_prot:1141, 黑暗符文保卫者#384@3->paladin_prot:1141 | tank did: tank face
 1918 hp 12461/18524 gap   2.9 moved v 1.4 t 0.9 (gap +0.8) | near: 铁魔像看守者#387@2->paladin_prot:1141, 黑暗符文保卫者#386@3->paladin_prot:1141, 黑暗符文保卫者#385@3->paladin_prot:1141, 黑暗符文保卫者#384@4->paladin_prot:1141 | tank did: tank assist
      1918.1 hit      0 铁魔像看守者#387 Ground Smash SPLASH(on paladin_prot:1141)
 1919 hp 12461/18524 gap   2.9 moved v 0.0 t 0.0 (gap -0.0) | near: 铁魔像看守者#387@2->paladin_prot:1141, 黑暗符文保卫者#386@3->paladin_prot:1141, 黑暗符文保卫者#385@3->paladin_prot:1141, 黑暗符文保卫者#384@5->paladin_prot:1141
      1919.6 hit      0 卡德拉克#294 Glare of the Tribunal SPLASH(on 0)
      1919.8 hit   6402 黑暗符文保卫者#385 Cleave SPLASH(on paladin_prot:1141)
      1919.8 hit   6945 黑暗符文保卫者#384 Cleave SPLASH(on paladin_prot:1141)
   damage in window: SPLASH 黑暗符文保卫者 Cleave 20038 (97%); SPLASH 卡德拉克 Glare of the Tribunal 568 (3%); SPLASH 铁魔像看守者 Ground Smash 0 (0%)
   gap 10.4 yd at 1910 s -> 2.9 at death; closed by the victim +1.0 yd, by the tank +5.7 yd
```

