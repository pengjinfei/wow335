# 死亡表：/home/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/x12

6 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | x12/realm2 | 1625 s (27:05) | rogue_assassination:1118 | pack 988 1xDrakkari Frenzy (9 yd) | damage in window: TARGETED 达卡莱掠夺者 melee 3587 (47%); TARGETED 达卡莱狂鱼 melee 2086 (28%); SPLASH 达卡莱犀牛 Deafening Roar 1054 (14%); TARGETED 达卡莱掠夺者 Cleave 828 (11%)<br>gap 3.3 yd at 1615 s -> 3.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/x12-realm2.html#t=1622 | 和本轮改动无关：过升起的石像平台时犀牛组在平台落点旁（每场都在 (1796.8,746.7) 接战，基线 p7/realm8 相同）扑上来，盗贼 1603–1606 秒从平台面 z 119.1 走到平台下的水面 z 108.8（fall_detect: spline_dest=1803.00,746.67,108.80，probe points_z=117.6,119），三只掠夺者加一条狂鱼在水里打它 20 秒。回放 1618 秒截图已看：全队站在平台上，盗贼 4967 血，牧师在用魔杖射击没有加血（盗贼在平台下看不见）。死后尸体在平台下，牧师和萨满的复活 268 次失败（floor-guard 拒绝走过去），领队等复活 300 秒无进展中止。真人：近战在平台上打，不会走到平台下面去；掉下去也会游上岸再回来。基线同样的形状：全部 27 场古达克里 13 场犀牛战有人到过平台下（含 64 场基线的 r4 r8 v4 v6 v8），其余 12 场十几到五十几秒后自己回来了，没死。 | 本轮不修，列为下一轮候选（古达克路线/副本层，要用户确认）：近战追怪的寻路不认平台这个游戏物件，走到了平台下。候选修法是把犀牛组放在过平台之前或之后的实地上打。与停步点外推无关的证据：外推之前的 6 场（r4 r8 v4 v6 v8 x5 等）已有同样的平台下采样。 |

## 逐次倒推

### 1. x12/realm2 1625 s (27:05) rogue_assassination:1118

```
== rogue_assassination:1118 died at 1625.4 s; tank paladin_prot:1116; window 1610.4-1625.4 s
 1610 hp  7373/18524 gap   0.7 | near: 达卡莱掠夺者#219@0->rogue_assassination:1118, 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱掠夺者#220@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
 1611 hp  7373/18524 gap   0.7 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#219@0->rogue_assassination:1118, 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱掠夺者#220@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116 | tank did: hammer of the righteous
 1612 hp  7373/18524 gap   0.7 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#219@0->rogue_assassination:1118, 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱掠夺者#220@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
 1613 hp  6795/18524 gap   0.7 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@1->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱掠夺者#220@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
      1613.4 hit    390 达卡莱掠夺者#219 melee TARGETED
      1613.4 hit    188 达卡莱掠夺者#219 melee TARGETED
 1614 hp  6469/18524 gap   0.7 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱掠夺者#220@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
      1614.2 hit    326 达卡莱狂鱼#104 melee TARGETED
 1615 hp  5924/18524 gap   3.3 moved v 0.0 t 2.8 (gap +2.6) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116 | tank did: tank face
      1615.4 hit    387 达卡莱掠夺者#219 Cleave TARGETED
      1615.4 hit    158 达卡莱掠夺者#219 melee TARGETED
 1616 hp  5580/18524 gap   3.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116 | tank did: shield of righteousness
      1616.2 hit    344 达卡莱狂鱼#104 melee TARGETED
 1617 hp  4967/18524 gap   3.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
      1617.4 hit    413 达卡莱掠夺者#219 melee TARGETED
      1617.4 hit    200 达卡莱掠夺者#219 melee TARGETED
 1618 hp  4606/18524 gap   3.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
      1618.2 hit    361 达卡莱狂鱼#104 melee TARGETED
 1619 hp  4118/18524 gap   3.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
      1619.4 hit    310 达卡莱掠夺者#219 melee TARGETED
      1619.4 hit    178 达卡莱掠夺者#219 melee TARGETED
 1620 hp  3721/18524 gap   3.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
      1620.2 hit    397 达卡莱狂鱼#104 melee TARGETED
 1621 hp  2136/18524 gap   3.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
      1621.2 hit   1054 达卡莱犀牛#218 Deafening Roar SPLASH(on paladin_prot:1116)
      1621.4 hit    350 达卡莱掠夺者#219 melee TARGETED
      1621.4 hit    181 达卡莱掠夺者#219 melee TARGETED
 1622 hp  1824/18524 gap   3.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
      1622.2 hit    312 达卡莱狂鱼#104 melee TARGETED
 1623 hp   605/18524 gap   3.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
      1623.4 hit    378 达卡莱掠夺者#221 melee TARGETED
      1623.4 hit    320 达卡莱掠夺者#219 melee TARGETED
      1623.4 hit    209 达卡莱掠夺者#221 melee TARGETED
      1623.4 hit    312 达卡莱掠夺者#219 melee TARGETED
 1624 hp   259/18524 gap   3.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@0->rogue_assassination:1118, 达卡莱掠夺者#219@2->rogue_assassination:1118, 达卡莱狂鱼#104@3->rogue_assassination:1118, 达卡莱犀牛#218@6->paladin_prot:1116
      1624.2 hit    346 达卡莱狂鱼#104 melee TARGETED
 1625 hp     0/16384 gap   3.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱掠夺者#221@3->0, 达卡莱掠夺者#219@3->0, 达卡莱狂鱼#104@5->0, 达卡莱犀牛#218@6->paladin_prot:1116
      1625.4 hit    441 达卡莱掠夺者#219 Cleave TARGETED
   damage in window: TARGETED 达卡莱掠夺者 melee 3587 (47%); TARGETED 达卡莱狂鱼 melee 2086 (28%); SPLASH 达卡莱犀牛 Deafening Roar 1054 (14%); TARGETED 达卡莱掠夺者 Cleave 828 (11%)
   gap 3.3 yd at 1615 s -> 3.3 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

