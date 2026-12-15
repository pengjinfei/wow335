# 死亡表：docs/investigations/hos-run-2026-12-14/h28

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | h28/realm8 | 1721 s (28:41) | rogue_assassination:1143 | gossip 1660 Brann: start the Tribunal of Ages (17 yd) | damage in window: SPLASH 黑暗符文保卫者 Cleave 18821 (78%); SPLASH 铁魔像看守者 Ground Smash 5195 (21%); TARGETED 黑暗符文唤雷者 melee 238 (1%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%); TARGETED 黑暗符文唤雷者 Lightning Bolt 0 (0%)<br>gap 16.6 yd at 1708 s -> 9.7 at death; closed by the victim +2.3 yd, by the tank +6.2 yd | replay/h28-realm8.html#t=1718 ([截图](replay/h28-realm8-1718.png)) | 盗贼目标仍是楼梯上的唤雷者 #348（h20 禁止近战走过去、第 28 项只给坦克换目标），1714–1721 s 站在 (932,360.6) 原地不动 7 s、离坦克 9.7 码；躲顺劈触发只在目标是护卫/守护者且在近战内时生效，于是没走，吃了 3 发顺劈连锁 18.8k + 地面重击 5.2k | 第 33 项（楼梯上的唤雷者也从近战 dps 的目标里排除，和第 28 项坦克同一处） |

## 逐次倒推

### 1. h28/realm8 1721 s (28:41) rogue_assassination:1143

```
== rogue_assassination:1143 died at 1721.4 s; tank paladin_prot:1141; window 1706.4-1721.4 s
 1706 hp 15989/18524 gap  14.0 | near: 黑暗符文唤雷者#348@4->mage_fire:1144, 黑暗符文唤雷者#328@7->mage_fire:1144
      1706.9 hit      0 卡德拉克#275 Glare of the Tribunal SPLASH(on 0)
 1707 hp 15989/18524 gap  14.0 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#348@4->priest_disc:1142
 1708 hp 15989/18524 gap  16.6 moved v 4.1 t 0.0 (gap +2.6) | near: 黑暗符文唤雷者#348@2->shaman_elemental:1145, 铁魔像看守者#350@7->priest_disc:1142, 黑暗符文唤雷者#349@9->priest_disc:1142 | tank did: tank assist
 1709 hp 15989/18524 gap  15.4 moved v 1.2 t 2.2 (gap -1.2) | near: 黑暗符文唤雷者#348@1->paladin_prot:1141, 铁魔像看守者#350@2->paladin_prot:1141, 黑暗符文唤雷者#349@9->priest_disc:1142 | tank did: reach melee
 1710 hp 13091/18524 gap  12.5 moved v 0.7 t 3.7 (gap -2.9) | near: 黑暗符文唤雷者#348@1->paladin_prot:1141, 黑暗符文唤雷者#349@8->priest_disc:1142, 铁魔像看守者#350@9->paladin_prot:1141
      1710.1 hit   2898 铁魔像看守者#350 Ground Smash SPLASH(on paladin_prot:1141)
 1711 hp 13091/18524 gap  12.5 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#348@1->paladin_prot:1141, 黑暗符文唤雷者#349@3->priest_disc:1142, 铁魔像看守者#350@10->paladin_prot:1141
 1712 hp 15740/18524 gap  12.5 moved v 1.9 t 0.0 (gap +0.1) | near: 黑暗符文唤雷者#348@1->rogue_assassination:1143, 黑暗符文唤雷者#349@4->priest_disc:1142 | tank did: holy shield
      1712.6 hit    238 黑暗符文唤雷者#348 melee TARGETED
 1713 hp 15740/18524 gap   9.2 moved v 7.2 t 2.0 (gap -4.5) | near: 黑暗符文唤雷者#349@5->priest_disc:1142, 铁魔像看守者#350@7->paladin_prot:1141, 黑暗符文唤雷者#348@8->rogue_assassination:1143 | tank did: reach melee
 1714 hp 15740/18524 gap  11.9 moved v 1.9 t 3.4 (gap +2.2) | near: 黑暗符文唤雷者#349@6->priest_disc:1142, 黑暗符文唤雷者#348@9->rogue_assassination:1143
 1715 hp 15740/18524 gap  10.7 moved v 0.0 t 3.8 (gap -1.2) | near: 黑暗符文唤雷者#349@6->priest_disc:1142, 黑暗符文唤雷者#348@9->rogue_assassination:1143 | tank did: reach melee
 1716 hp 15740/18524 gap   9.0 moved v 0.0 t 3.4 (gap -1.7) | near: 铁魔像看守者#350@6->shaman_elemental:1145, 黑暗符文唤雷者#349@6->priest_disc:1142, 黑暗符文唤雷者#348@9->rogue_assassination:1143 | tank did: reach melee
      1716.8 hit   5583 黑暗符文保卫者#359 Cleave SPLASH(on paladin_prot:1141)
 1717 hp 10157/18524 gap   9.7 moved v 0.0 t 2.1 (gap +0.7) | near: 黑暗符文唤雷者#349@6->priest_disc:1142, 铁魔像看守者#350@8->paladin_prot:1141, 黑暗符文唤雷者#348@9->rogue_assassination:1143 | tank did: tank face
 1718 hp 11402/18524 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#349@6->priest_disc:1142, 铁魔像看守者#350@8->paladin_prot:1141, 黑暗符文唤雷者#348@9->rogue_assassination:1143 | tank did: judgement of wisdom
      1718.4 hit      0 黑暗符文唤雷者#348 Lightning Bolt TARGETED
 1719 hp 11402/18524 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#349@6->paladin_prot:1141, 铁魔像看守者#350@8->paladin_prot:1141, 黑暗符文唤雷者#348@9->rogue_assassination:1143, 黑暗符文保卫者#357@10->paladin_prot:1141
      1719.7 hit   2297 铁魔像看守者#350 Ground Smash SPLASH(on paladin_prot:1141)
 1720 hp  9105/18524 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#349@6->paladin_prot:1141, 铁魔像看守者#350@8->paladin_prot:1141, 黑暗符文唤雷者#348@9->rogue_assassination:1143, 黑暗符文保卫者#357@10->paladin_prot:1141
      1720.9 hit   7447 黑暗符文保卫者#357 Cleave SPLASH(on paladin_prot:1141)
 1721 hp     0/16384 gap   9.7 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文唤雷者#349@6->paladin_prot:1141, 铁魔像看守者#350@8->paladin_prot:1141, 黑暗符文唤雷者#348@9->paladin_prot:1141, 黑暗符文保卫者#357@10->paladin_prot:1141
      1721.4 hit   5791 黑暗符文保卫者#358 Cleave SPLASH(on paladin_prot:1141)
   damage in window: SPLASH 黑暗符文保卫者 Cleave 18821 (78%); SPLASH 铁魔像看守者 Ground Smash 5195 (21%); TARGETED 黑暗符文唤雷者 melee 238 (1%); SPLASH 卡德拉克 Glare of the Tribunal 0 (0%); TARGETED 黑暗符文唤雷者 Lightning Bolt 0 (0%)
   gap 16.6 yd at 1708 s -> 9.7 at death; closed by the victim +2.3 yd, by the tank +6.2 yd
```

