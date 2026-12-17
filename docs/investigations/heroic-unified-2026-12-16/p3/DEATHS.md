# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/p3

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | p3/realm3 | 552 s (9:12) | priest_disc:1157 | pack 606 2xYmirjar Savage (23 yd) | damage in window: TARGETED 嗜血的苔原狼 melee 14814 (74%); SPLASH 伊米亚猎血者 Multi-Shot 5183 (26%)<br>gap 9.2 yd at 539 s -> 6.0 at death; closed by the victim -3.6 yd, by the tank +6.9 yd | replay/p3-realm3.html#t=549 ([截图](replay/p3-realm3-549.png)) | 乌特加德之巅坡道上的猎血者加两只苔原狼（回放里第 13 组）。535.7 秒三只怪同时进战斗，第一目标是盗贼，最近的队员离怪 2–7 码：全队贴在怪旁边，不是坦克先拉到的。坦克 540 秒用正义防御接走两只，543 秒一只狼转向牧师；之后坦克又交了清算之手（543 秒）和正义防御（548 秒），狼仍然咬着牧师 9 秒共 14814，牧师带着“凝视”减益读苦修时死亡。回放 549 秒截图已看：五人挤在坡道上，坦克目标是那只狼、正在执行正义防御，牧师 12880/17050 身上有凝视。真人：坦克先手拉住三只；被狼凝视的人往坦克身边靠，其他人集火那只狼。 | 不在本批改。这是台账里已有的乌特加德之巅遗留项“狼锁定”（凝视期间嘲讽接不走），加上“怪先找上非坦克”。和本轮的关系：撤回停步点外推后领队停在 20 码，这组怪第一目标落在盗贼身上；fix4/fix5 的 10 场乌特加德之巅里没有死亡，这是 11 场里 1 次，样本不足以归因。记入下一轮清单。 |

## 逐次倒推

### 1. p3/realm3 552 s (9:12) priest_disc:1157

```
== priest_disc:1157 died at 552.2 s; tank paladin_prot:1156; window 537.2-552.2 s
  537 hp 17050/17050 gap   7.5 | near: 伊米亚猎血者#32@0->rogue_assassination:1158, 嗜血的苔原狼#36@1->rogue_assassination:1158, 嗜血的苔原狼#37@4->rogue_assassination:1158 | tank did: pull end
  538 hp 17050/17050 gap   9.1 moved v 2.1 t 0.0 (gap +1.5) | near: 伊米亚猎血者#32@2->rogue_assassination:1158, 嗜血的苔原狼#36@3->rogue_assassination:1158, 嗜血的苔原狼#37@3->rogue_assassination:1158 | tank did: dungeon run advance
  539 hp 17050/17050 gap   9.2 moved v 4.2 t 5.5 (gap -0.4) | near: 伊米亚猎血者#32@3->shaman_elemental:1160, 嗜血的苔原狼#36@3->shaman_elemental:1160, 嗜血的苔原狼#37@4->shaman_elemental:1160 | tank did: add all loot
  540 hp 17050/17050 gap   8.6 moved v 3.6 t 4.3 (gap -0.7) | near: 伊米亚猎血者#32@5->paladin_prot:1156, 嗜血的苔原狼#36@5->paladin_prot:1156, 嗜血的苔原狼#37@6->rogue_assassination:1158 | tank did: righteous defense on party
  541 hp 17050/17050 gap   8.6 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@6->paladin_prot:1156, 嗜血的苔原狼#37@6->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156
  542 hp 17050/17050 gap   8.6 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@6->paladin_prot:1156, 嗜血的苔原狼#37@6->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156 | tank did: holy shield
  543 hp 17050/17050 gap   8.6 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@4->priest_disc:1157, 嗜血的苔原狼#37@6->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156 | tank did: hand of reckoning
  544 hp 12232/17050 gap   6.0 moved v 0.0 t 2.6 (gap -2.6) | near: 嗜血的苔原狼#36@3->priest_disc:1157, 嗜血的苔原狼#37@6->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156 | tank did: reach melee
      544.1 hit   4818 嗜血的苔原狼#36 melee TARGETED
  545 hp 12232/17050 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@3->priest_disc:1157, 嗜血的苔原狼#37@6->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156 | tank did: judgement of wisdom
      546.0 hit      0 嗜血的苔原狼#36 melee TARGETED
  546 hp 14167/17050 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@3->priest_disc:1157, 嗜血的苔原狼#37@6->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156
  547 hp 14167/17050 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@3->priest_disc:1157, 嗜血的苔原狼#37@6->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156
      548.0 hit   1287 嗜血的苔原狼#36 melee TARGETED
  548 hp 12880/17050 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@3->priest_disc:1157, 嗜血的苔原狼#37@7->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156 | tank did: righteous defense on party
  549 hp 12880/17050 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@3->priest_disc:1157, 嗜血的苔原狼#37@7->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156
      550.0 hit   4506 嗜血的苔原狼#36 melee TARGETED
  550 hp  8374/17050 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@3->priest_disc:1157, 嗜血的苔原狼#37@7->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156
  551 hp  8374/17050 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@3->priest_disc:1157, 嗜血的苔原狼#37@7->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156
      552.0 hit   4203 嗜血的苔原狼#36 melee TARGETED
  552 hp     0/13890 gap   6.0 moved v 0.0 t 0.0 (gap -0.0) | near: 嗜血的苔原狼#36@3->paladin_prot:1156, 嗜血的苔原狼#37@7->paladin_prot:1156, 伊米亚猎血者#32@7->paladin_prot:1156
      552.2 hit   5183 伊米亚猎血者#32 Multi-Shot SPLASH(on paladin_prot:1156)
   damage in window: TARGETED 嗜血的苔原狼 melee 14814 (74%); SPLASH 伊米亚猎血者 Multi-Shot 5183 (26%)
   gap 9.2 yd at 539 s -> 6.0 at death; closed by the victim -3.6 yd, by the tank +6.9 yd
```

