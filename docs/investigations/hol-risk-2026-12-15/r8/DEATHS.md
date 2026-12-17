# 死亡表：../wow335-data/investigations/hol-risk-2026-12-15/r8

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r8/realm1 | 468 s (7:48) | mage_fire:1074 | pack 345 1xStormforged Tactician (9 yd) | damage in window: TARGETED 坚钢狂暴者 melee 23325 (100%)<br>gap 36.6 yd at 453 s -> 5.2 at death; closed by the victim +15.1 yd, by the tank +16.4 yd | replay/r8-realm1.html#t=465 (截图（本机 `replay/r8-realm1-465.png`）) | 回放 465 秒，坦克仍在处理另一只怪。126886 在 464.222 秒对坦克仇恨仅 4455，法师冰霜新星和在途火球先后造成 771、6402，465.223 秒仇恨 7941 反超。 | 限制坦克尚未拉稳的狂战士目标输出。法师 466.167 秒先挨 5292，468.170–468.181 秒再挨 18033，超过满血 16473。优先在施法前留 10000 仇恨差，另查飞行中的叠加。 |
| 2 | r8/realm4 | 464 s (7:44) | mage_fire:1074 | pack 369 1xHardened Steel Reaver, 1xStormforged Mender (15 yd) | damage in window: TARGETED 坚钢狂暴者 melee 18798 (100%)<br>gap 25.4 yd at 458 s -> 25.4 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/r8-realm4.html#t=461 (截图（本机 `replay/r8-realm4-461.png`）) | 回放 461 秒，坦克在队伍南侧，狂战士已追法师。457.109 秒炎爆术出手，前一帧坦克仇恨 4317，457.800 秒暴击 8043，458.219 秒法师仇恨 6664 对坦克 4371。 | 先等坦克接稳再打爆发。464.852–464.862 秒连续 5227、6955、6616，满血也不够。对 28579 提高单体开火余量，保留自救、治疗和打断，复测先接与先打后的伤人率。 |

## 逐次倒推

### 1. r8/realm1 468 s (7:48) mage_fire:1074

```
== mage_fire:1074 died at 468.2 s; tank paladin_prot:1071; window 453.2-468.2 s
  453 hp 16473/16473 gap  36.6
  454 hp 16473/16473 gap  28.8 moved v 0.0 t 7.9 (gap -7.8)
  455 hp 16473/16473 gap  15.1 moved v 6.1 t 7.9 (gap -13.7)
  456 hp 16473/16473 gap  10.9 moved v 2.0 t 2.5 (gap -4.3)
  457 hp 16473/16473 gap  10.9 moved v 0.0 t 0.0 (gap -0.0)
  458 hp 16473/16473 gap   6.8 moved v 4.5 t 0.0 (gap -4.1)
  459 hp 16473/16473 gap   3.8 moved v 7.2 t 0.0 (gap -3.1)
  460 hp 16473/16473 gap   3.8 moved v 0.1 t 0.0 (gap +0.0)
  461 hp 16473/16473 gap   3.8 moved v 0.0 t 0.0 (gap -0.0)
  462 hp 16473/16473 gap   3.8 moved v 0.0 t 0.0 (gap -0.0)
  463 hp 16473/16473 gap   3.8 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
  464 hp 16473/16473 gap   3.7 moved v 0.0 t 3.2 (gap -0.1) | near: 雷铸医师#112@6->paladin_prot:1071, 坚钢狂暴者#91@9->paladin_prot:1071
  465 hp 16473/16473 gap   5.2 moved v 0.0 t 2.4 (gap +1.4) | near: 雷铸医师#112@6->paladin_prot:1071, 坚钢狂暴者#91@6->paladin_prot:1071
  466 hp 11181/16473 gap   5.2 moved v 0.0 t 0.0 (gap -0.0) | near: 坚钢狂暴者#91@2->mage_fire:1074, 雷铸医师#112@5->rogue_assassination:1073
      466.2 hit   5292 坚钢狂暴者#91 melee TARGETED
  467 hp 11181/16473 gap   5.2 moved v 0.0 t 0.0 (gap -0.0) | near: 坚钢狂暴者#91@2->mage_fire:1074, 雷铸医师#112@5->rogue_assassination:1073
  468 hp     0/13453 gap   5.2 moved v 0.0 t 0.0 (gap -0.0) | near: 坚钢狂暴者#91@3->paladin_prot:1071, 雷铸医师#112@5->rogue_assassination:1073
      468.2 hit   5732 坚钢狂暴者#91 melee TARGETED
      468.2 hit   6055 坚钢狂暴者#91 melee TARGETED
      468.2 hit   6246 坚钢狂暴者#91 melee TARGETED
   damage in window: TARGETED 坚钢狂暴者 melee 23325 (100%)
   gap 36.6 yd at 453 s -> 5.2 at death; closed by the victim +15.1 yd, by the tank +16.4 yd
```

### 2. r8/realm4 464 s (7:44) mage_fire:1074

```
== mage_fire:1074 died at 464.9 s; tank paladin_prot:1071; window 449.9-464.9 s
  449 hp 16473/16473 gap  22.0 | tank did: dungeon run advance
  450 hp 16473/16473 gap  22.0 moved v 0.0 t 0.0 (gap -0.0)
  451 hp 16473/16473 gap  21.4 moved v 0.6 t 0.0 (gap -0.6) | tank did: dungeon run advance
  452 hp 16473/16473 gap  14.1 moved v 7.4 t 0.0 (gap -7.4) | tank did: drop target
  453 hp 16473/16473 gap   6.8 moved v 7.4 t 0.0 (gap -7.3) | tank did: pull start
  454 hp 16473/16473 gap   1.7 moved v 2.1 t 6.4 (gap -8.4)
  455 hp 16473/16473 gap   9.5 moved v 0.0 t 7.9 (gap +7.8)
  456 hp 16473/16473 gap  17.4 moved v 0.0 t 7.9 (gap +7.9)
  457 hp 16473/16473 gap  25.3 moved v 0.0 t 7.9 (gap +7.9)
  458 hp 16473/16473 gap  25.4 moved v 0.0 t 0.1 (gap +0.1)
  459 hp 16473/16473 gap  25.4 moved v 0.0 t 0.0 (gap -0.0) | near: 雷铸医师#112@8->paladin_prot:1071
  460 hp 16473/16473 gap  25.4 moved v 0.0 t 0.0 (gap -0.0) | near: 雷铸医师#112@4->paladin_prot:1071, 坚钢狂暴者#91@9->mage_fire:1074
  461 hp 16473/16473 gap  25.4 moved v 0.0 t 0.0 (gap -0.0) | near: 雷铸医师#112@1->paladin_prot:1071, 坚钢狂暴者#91@9->mage_fire:1074
  462 hp 16473/16473 gap  25.4 moved v 0.0 t 0.0 (gap -0.0) | near: 雷铸医师#112@3->paladin_prot:1071, 坚钢狂暴者#91@9->mage_fire:1074
  463 hp 16473/16473 gap  25.4 moved v 0.0 t 0.0 (gap -0.0) | near: 雷铸医师#112@6->paladin_prot:1071, 坚钢唤天者#96@8->paladin_prot:1071, 坚钢狂暴者#91@9->mage_fire:1074
  464 hp 16473/16473 gap  25.4 moved v 0.0 t 0.0 (gap -0.0) | near: 坚钢唤天者#96@7->paladin_prot:1071, 坚钢狂暴者#91@8->mage_fire:1074
      464.9 hit   5227 坚钢狂暴者#91 melee TARGETED
      464.9 hit   6955 坚钢狂暴者#91 melee TARGETED
      464.9 hit   6616 坚钢狂暴者#91 melee TARGETED
   damage in window: TARGETED 坚钢狂暴者 melee 18798 (100%)
   gap 25.4 yd at 458 s -> 25.4 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```
