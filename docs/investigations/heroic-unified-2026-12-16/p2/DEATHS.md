# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/p2

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | p2/realm6 | 469 s (7:49) | shaman_elemental:1115 | pack 307 1xRisen Drakkari Warrior (21 yd) | damage in window: DOT 肮脏的喷毒者 Bile Vomit 3716 (24%); TARGETED 达克隆折磨者 melee 3454 (22%); TARGETED 复活的达卡莱灵魂法师 melee 3392 (22%); TARGETED 肮脏的喷毒者 melee 2888 (19%); DOT 复活的达卡莱灵魂法师 Shadow Void 2112 (14%)<br>gap 25.4 yd at 454 s -> 20.9 at death; closed by the victim +30.8 yd, by the tank -25.3 yd | replay/p2-realm6.html#t=466 ([截图](replay/p2-realm6-466.png)) | 达克萨隆 pack 307（大厅门口那组）。坦克开始拉怪时萨满从 25 码外的集合点走到坦克身边（门口），坦克打中后带着四只怪往回跑 25 码，萨满留在门口没动。7:47.8 萨满给坦克加了一口血（+3241），四只怪里三只在 4 码内转向他，同一下打掉 9734，再吃两个持续伤害死亡。回放 466 秒截图已看：四只怪从大厅出来，全队挤在门口，坦克目标是灵魂法师。真人：坦克去拉时其他人留在集合点；拉怪途中不给坦克加血，等怪到位、坦克建立仇恨后再出手。 | 不在本批改。两个环节都是共享层：队员跟着领队走到出手点（共性分析里已记的“回营途中队员留在旧位置”同一类）；拉怪禁火（fix3）只管攻击，不管输出职业给坦克加血。记入下一轮清单。和本轮五项的关系：没有证据有关，达克萨隆这组在 fix4 两场里没出过事，样本太小不能排除。 |
| 2 | p2/realm6 | 471 s (7:51) | shaman_elemental:1115 | pack 307 1xRisen Drakkari Warrior (21 yd) | damage in window: DOT 复活的达卡莱灵魂法师 Shadow Void 5129 (28%); DOT 肮脏的喷毒者 Bile Vomit 3716 (20%); TARGETED 达克隆折磨者 melee 3454 (19%); TARGETED 复活的达卡莱灵魂法师 melee 3392 (18%); TARGETED 肮脏的喷毒者 melee 2888 (16%)<br>gap 25.4 yd at 456 s -> 9.2 at death; closed by the victim +30.8 yd, by the tank -13.6 yd | replay/p2-realm6.html#t=468 ([截图](replay/p2-realm6-468.png)) | 同一次：萨满 469 秒死亡后 2 秒内的第二条死亡事件（最大生命值从 17239 变为 14149，位置和周围的怪不变），不是另一次事故。回放 468 秒截图已看。 | 同第 1 行。 |

## 逐次倒推

### 1. p2/realm6 469 s (7:49) shaman_elemental:1115

```
== shaman_elemental:1115 died at 469.4 s; tank paladin_prot:1111; window 454.4-469.4 s
  454 hp 14879/14879 gap  25.4
  455 hp 14879/14879 gap  25.4 moved v 0.0 t 0.0 (gap -0.0)
  456 hp 14879/17239 gap  25.4 moved v 0.0 t 0.0 (gap -0.0) | tank did: add all loot
  457 hp 14879/17239 gap  24.4 moved v 1.0 t 0.0 (gap -1.0) | tank did: drop target
  458 hp 14936/17239 gap  17.1 moved v 7.3 t 0.0 (gap -7.3) | tank did: pull start
  459 hp 14936/17239 gap   9.6 moved v 7.6 t 0.0 (gap -7.6)
  460 hp 14993/17239 gap   2.1 moved v 7.5 t 0.0 (gap -7.5)
  461 hp 14993/17239 gap   2.7 moved v 3.5 t 2.1 (gap +0.7) | tank did: reach pull
  462 hp 15050/17239 gap   9.2 moved v 0.0 t 6.8 (gap +6.5)
  463 hp 15050/17239 gap   9.2 moved v 0.0 t 0.0 (gap -0.0)
  464 hp 15107/17239 gap   9.2 moved v 0.0 t 0.0 (gap -0.0)
  465 hp 15107/17239 gap   7.0 moved v 0.0 t 8.1 (gap -2.3) | near: 要塞折磨者#151@9->paladin_prot:1111
  466 hp 15164/17239 gap  10.8 moved v 2.0 t 8.0 (gap +3.0) | near: 要塞折磨者#151@6->paladin_prot:1111, 复活的达卡莱灵魂法师#42@10->paladin_prot:1111
  467 hp 15164/17239 gap  17.9 moved v 1.5 t 8.1 (gap +6.9) | near: 复活的达卡莱灵魂法师#42@5->paladin_prot:1111, 达克隆折磨者#108@7->paladin_prot:1111, 肮脏的喷毒者#9@9->paladin_prot:1111
  468 hp  8879/17239 gap  25.4 moved v 0.0 t 7.5 (gap +7.5) | near: 肮脏的喷毒者#9@4->shaman_elemental:1115, 达克隆折磨者#108@4->shaman_elemental:1115, 复活的达卡莱灵魂法师#42@7->shaman_elemental:1115
      468.2 hit   3454 达克隆折磨者#108 melee TARGETED
      468.2 hit   2888 肮脏的喷毒者#9 melee TARGETED
      468.2 hit   3392 复活的达卡莱灵魂法师#42 melee TARGETED
  469 hp  3375/17239 gap  20.9 moved v 5.0 t 0.4 (gap -4.5) | near: 肮脏的喷毒者#9@3->shaman_elemental:1115, 达克隆折磨者#108@3->paladin_prot:1111, 复活的达卡莱灵魂法师#42@5->paladin_prot:1111
      469.1 hit   2112 复活的达卡莱灵魂法师#42 Shadow Void DOT
      469.4 hit   3716 肮脏的喷毒者#9 Bile Vomit DOT
   damage in window: DOT 肮脏的喷毒者 Bile Vomit 3716 (24%); TARGETED 达克隆折磨者 melee 3454 (22%); TARGETED 复活的达卡莱灵魂法师 melee 3392 (22%); TARGETED 肮脏的喷毒者 melee 2888 (19%); DOT 复活的达卡莱灵魂法师 Shadow Void 2112 (14%)
   gap 25.4 yd at 454 s -> 20.9 at death; closed by the victim +30.8 yd, by the tank -25.3 yd
```

### 2. p2/realm6 471 s (7:51) shaman_elemental:1115

```
== shaman_elemental:1115 died at 471.1 s; tank paladin_prot:1111; window 456.1-471.1 s
  456 hp 14879/17239 gap  25.4 | tank did: add all loot
  457 hp 14879/17239 gap  24.4 moved v 1.0 t 0.0 (gap -1.0) | tank did: drop target
  458 hp 14936/17239 gap  17.1 moved v 7.3 t 0.0 (gap -7.3) | tank did: pull start
  459 hp 14936/17239 gap   9.6 moved v 7.6 t 0.0 (gap -7.6)
  460 hp 14993/17239 gap   2.1 moved v 7.5 t 0.0 (gap -7.5)
  461 hp 14993/17239 gap   2.7 moved v 3.5 t 2.1 (gap +0.7) | tank did: reach pull
  462 hp 15050/17239 gap   9.2 moved v 0.0 t 6.8 (gap +6.5)
  463 hp 15050/17239 gap   9.2 moved v 0.0 t 0.0 (gap -0.0)
  464 hp 15107/17239 gap   9.2 moved v 0.0 t 0.0 (gap -0.0)
  465 hp 15107/17239 gap   7.0 moved v 0.0 t 8.1 (gap -2.3) | near: 要塞折磨者#151@9->paladin_prot:1111
  466 hp 15164/17239 gap  10.8 moved v 2.0 t 8.0 (gap +3.0) | near: 要塞折磨者#151@6->paladin_prot:1111, 复活的达卡莱灵魂法师#42@10->paladin_prot:1111
  467 hp 15164/17239 gap  17.9 moved v 1.5 t 8.1 (gap +6.9) | near: 复活的达卡莱灵魂法师#42@5->paladin_prot:1111, 达克隆折磨者#108@7->paladin_prot:1111, 肮脏的喷毒者#9@9->paladin_prot:1111
  468 hp  8879/17239 gap  25.4 moved v 0.0 t 7.5 (gap +7.5) | near: 肮脏的喷毒者#9@4->shaman_elemental:1115, 达克隆折磨者#108@4->shaman_elemental:1115, 复活的达卡莱灵魂法师#42@7->shaman_elemental:1115
      468.2 hit   3454 达克隆折磨者#108 melee TARGETED
      468.2 hit   2888 肮脏的喷毒者#9 melee TARGETED
      468.2 hit   3392 复活的达卡莱灵魂法师#42 melee TARGETED
  469 hp  3375/17239 gap  20.9 moved v 5.0 t 0.4 (gap -4.5) | near: 肮脏的喷毒者#9@3->shaman_elemental:1115, 达克隆折磨者#108@3->paladin_prot:1111, 复活的达卡莱灵魂法师#42@5->paladin_prot:1111
      469.1 hit   2112 复活的达卡莱灵魂法师#42 Shadow Void DOT
      469.4 hit   3716 肮脏的喷毒者#9 Bile Vomit DOT
  470 hp     0/14149 gap  15.4 moved v 0.0 t 5.5 (gap -5.4) | near: 达克隆折磨者#108@4->paladin_prot:1111, 肮脏的喷毒者#9@4->paladin_prot:1111, 复活的达卡莱灵魂法师#42@6->paladin_prot:1111 | tank did: reach melee
  471 hp     0/14149 gap   9.2 moved v 0.0 t 6.2 (gap -6.2) | near: 复活的达卡莱灵魂法师#42@6->paladin_prot:1111, 达克隆折磨者#108@8->paladin_prot:1111, 肮脏的喷毒者#9@10->paladin_prot:1111 | tank did: tank assist
      471.1 hit   3017 复活的达卡莱灵魂法师#42 Shadow Void DOT
   damage in window: DOT 复活的达卡莱灵魂法师 Shadow Void 5129 (28%); DOT 肮脏的喷毒者 Bile Vomit 3716 (20%); TARGETED 达克隆折磨者 melee 3454 (19%); TARGETED 复活的达卡莱灵魂法师 melee 3392 (18%); TARGETED 肮脏的喷毒者 melee 2888 (16%)
   gap 25.4 yd at 456 s -> 9.2 at death; closed by the victim +30.8 yd, by the tank -13.6 yd
```

