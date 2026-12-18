# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/x9

6 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | x9/realm5 | 538 s (8:58) | rogue_assassination:1158 | pack 650 1xYmirjar Savage, 1xYmirjar Flesh Hunter, 2xBloodthirsty Tundra Wolf (11 yd) | damage in window: TARGETED 伊米亚猎血者 melee 9350 (49%); TARGETED 伊米亚野蛮者 melee 5072 (27%); TARGETED 伊米亚猎血者 Shoot 4625 (24%)<br>gap 15.7 yd at 524 s -> 10.2 at death; closed by the victim +63.1 yd, by the tank -45.8 yd | replay/x9-realm5.html#t=535 ([截图](replay/x9-realm5-535.png)) | 乌特加德之巅下层，pack 561（野蛮者、猎血者、狼，在 (228,-400,75)）。最近路线条目写的 pack 650 是正上方 30 码的另一组，不相干。领队走到离猎血者正好 20.0 码的停步点 (235.5,-378.2) 站住，盗贼跟随到他身边后又往前挪了 3.5 码（没有潜行、没有闷棍指派，只是跟随队形换位），进到 17.9 码时猎血者、狼、野蛮者先后发现他，2.5 秒 19047 死亡。回放 535 秒截图已看：全队脱战，坦克和盗贼并排站在平台东沿，三只怪在东南 20 码。真人：坦克在仇恨范围外停下，队员留在他身后。 | 不在本批改，和本轮无关：这是共性分析 first-contact-on-non-tank 的机制一（停步点离怪正好 20 码，81 级怪的仇恨半径是 21 码，队员在领队身边换位先越线）。本批 22 场非坦克先接战 171 次，上一批 176 次，没有变化。修法是把停步点外推，fix4 试过，因为之巅 pack 650、城堡 pack 701 被放弃而撤回；本轮查出被放弃的原因是停步点按空中直线计算、落到下层（fix9/FINDINGS.md），先修它再重做外推。 |

## 逐次倒推

### 1. x9/realm5 538 s (8:58) rogue_assassination:1158

```
== rogue_assassination:1158 died at 538.9 s; tank paladin_prot:1156; window 523.9-538.9 s
  523 hp 18524/18524 gap  10.2
  524 hp 18524/18524 gap  15.7 moved v 0.0 t 5.9 (gap +5.5)
  525 hp 18524/18524 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
  526 hp 18524/18524 gap   5.8 moved v10.3 t 0.0 (gap -9.9) | tank did: dungeon run advance
  527 hp 18524/18524 gap   5.5 moved v 7.8 t 3.8 (gap -7.1)
  528 hp 18524/18524 gap   6.8 moved v 6.7 t 6.3 (gap -4.0)
  529 hp 18524/18524 gap  10.6 moved v 5.3 t 8.1 (gap +2.1)
  530 hp 18524/18524 gap  11.4 moved v 6.8 t 7.2 (gap +0.9) | tank did: dungeon run advance
  531 hp 18524/18524 gap  12.2 moved v 6.7 t 7.5 (gap +0.9)
  532 hp 18524/18524 gap   7.6 moved v10.7 t 6.6 (gap -5.1)
  533 hp 18524/18524 gap   6.8 moved v 9.0 t 6.9 (gap +0.5)
  534 hp 18524/18524 gap   8.8 moved v 6.0 t 8.0 (gap +3.0) | tank did: dungeon run advance
  535 hp 18524/18524 gap   9.2 moved v 7.6 t 8.1 (gap +0.4) | tank did: dungeon run advance
  536 hp 18524/18524 gap   1.7 moved v 8.0 t 0.1 (gap -7.5) | tank did: drop target
  537 hp 18524/18524 gap   2.3 moved v 3.6 t 0.0 (gap +0.6) | tank did: holy shield
      537.3 hit   4625 伊米亚猎血者#29 Shoot TARGETED
  538 hp 13899/18524 gap  10.2 moved v 8.1 t 0.0 (gap +7.8) | near: 伊米亚猎血者#29@5->rogue_assassination:1158, 伊米亚野蛮者#28@6->0, 嗜血的苔原狼#38@9->0, 伊米亚野蛮者#25@9->rogue_assassination:1158
      538.2 hit   5072 伊米亚野蛮者#25 melee TARGETED
      538.9 hit   9350 伊米亚猎血者#29 melee TARGETED
   damage in window: TARGETED 伊米亚猎血者 melee 9350 (49%); TARGETED 伊米亚野蛮者 melee 5072 (27%); TARGETED 伊米亚猎血者 Shoot 4625 (24%)
   gap 15.7 yd at 524 s -> 10.2 at death; closed by the victim +63.1 yd, by the tank -45.8 yd
```

