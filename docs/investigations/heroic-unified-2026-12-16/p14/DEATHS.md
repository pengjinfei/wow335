# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/p14

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | p14/realm3 | 797 s (13:17) | rogue_assassination:1158 | pack 606 2xYmirjar Savage (14 yd) | damage in window: TARGETED 伊米亚野蛮者 melee 22311 (100%)<br>gap 26.9 yd at 791 s -> 25.5 at death; closed by the victim +0.0 yd, by the tank +1.4 yd | replay/p14-realm3.html#t=794 ([截图](replay/p14-realm3-794.png)) | 坦克从 (238,−369) 走坡道上二层去打 pack 602，没有先清坡道口旁一层的 pack 606（两只野蛮者，(265,−379)）；盗贼跟随时抄近路，离野蛮者 18.4 码被发现（坦克走的线离它们 22 码以上），两只都打盗贼，坦克在二层打 602、相距 27 码没有下来，牧师先上坡再折返，12 秒内没有治疗。真人：先把坡道口的 606 拉过来清掉再上坡。 | 与本轮改动无关（伊米隆之外没有改动；797 秒）。同形态（602 与 606 在 8 秒内被不同的人开怪）170 场里 16 场，这是第一次死人。不在本轮修；下一轮候选：路线里把 606 排到 602 之前由坦克先拉（待用户确认）。 |

## 逐次倒推

### 1. p14/realm3 797 s (13:17) rogue_assassination:1158

```
== rogue_assassination:1158 died at 797.3 s; tank paladin_prot:1156; window 782.3-797.3 s
  782 hp 18524/18524 gap  14.9
  783 hp 18524/18524 gap  19.3 moved v 3.6 t 8.1 (gap +4.4)
  784 hp 18524/18524 gap  17.7 moved v 8.0 t 6.8 (gap -1.6)
  785 hp 18524/18524 gap  13.1 moved v 6.6 t 2.8 (gap -4.6) | tank did: dungeon run advance
  786 hp 18524/18524 gap  17.3 moved v 4.4 t 6.7 (gap +5.5) | near: 伊米亚野蛮者#24@9->rogue_assassination:1158
      786.4 hit   4337 伊米亚野蛮者#24 melee TARGETED
  787 hp 14187/18524 gap  20.1 moved v 2.5 t 6.7 (gap +3.6) | near: 伊米亚野蛮者#24@3->rogue_assassination:1158, 伊米亚野蛮者#26@5->rogue_assassination:1158
  788 hp 14187/18524 gap  23.7 moved v 0.0 t 7.3 (gap +3.6) | near: 伊米亚野蛮者#24@3->rogue_assassination:1158, 伊米亚野蛮者#26@3->rogue_assassination:1158
      788.4 hit   4828 伊米亚野蛮者#24 melee TARGETED
  789 hp  4703/18524 gap  25.4 moved v 0.0 t 3.9 (gap +1.7) | near: 伊米亚野蛮者#24@3->rogue_assassination:1158, 伊米亚野蛮者#26@3->rogue_assassination:1158 | tank did: consecration
      789.3 hit   4656 伊米亚野蛮者#26 melee TARGETED
  790 hp  4703/18524 gap  26.2 moved v 0.0 t 2.0 (gap +0.7) | near: 伊米亚野蛮者#24@3->rogue_assassination:1158, 伊米亚野蛮者#26@3->rogue_assassination:1158
  791 hp  4703/18524 gap  26.9 moved v 0.0 t 1.8 (gap +0.7) | near: 伊米亚野蛮者#24@3->rogue_assassination:1158, 伊米亚野蛮者#26@3->rogue_assassination:1158
  792 hp  4703/18524 gap  26.9 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚野蛮者#24@3->rogue_assassination:1158, 伊米亚野蛮者#26@3->rogue_assassination:1158 | tank did: avenger's shield
  793 hp  4703/18524 gap  26.9 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚野蛮者#24@3->rogue_assassination:1158, 伊米亚野蛮者#26@3->rogue_assassination:1158
  794 hp  4703/18524 gap  26.9 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚野蛮者#24@3->rogue_assassination:1158, 伊米亚野蛮者#26@3->rogue_assassination:1158
      794.4 hit   4338 伊米亚野蛮者#24 melee TARGETED
  795 hp   365/18524 gap  26.9 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚野蛮者#24@3->rogue_assassination:1158, 伊米亚野蛮者#26@3->rogue_assassination:1158 | tank did: shield of righteousness
  796 hp   365/18524 gap  26.9 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米亚野蛮者#24@3->rogue_assassination:1158, 伊米亚野蛮者#26@3->rogue_assassination:1158 | tank did: tank assist
  797 hp     0/16384 gap  25.5 moved v 0.0 t 3.8 (gap -1.4) | near: 伊米亚野蛮者#24@3->0, 伊米亚野蛮者#26@3->0
      797.3 hit   4152 伊米亚野蛮者#26 melee TARGETED
   damage in window: TARGETED 伊米亚野蛮者 melee 22311 (100%)
   gap 26.9 yd at 791 s -> 25.5 at death; closed by the victim +0.0 yd, by the tank +1.4 yd
```

