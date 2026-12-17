# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/../../wow335-data/investigations/heroic-unified-2026-12-16/v8

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | v8/realm2 | 524 s (8:44) | shaman_elemental:1120 | pack 467 1xSpitting Cobra (32 yd) | damage in window: TARGETED 达卡莱魔像 melee 14383 (51%); TARGETED 活体魔精 melee 12090 (43%); TARGETED 达卡莱魔像 Thunderclap 1885 (7%)<br>gap 27.3 yd at 511 s -> 23.6 at death; closed by the victim +0.0 yd, by the tank +3.8 yd | replay/v8-realm2.html#t=521 ([截图](replay/v8-realm2-521.png)) | 达卡莱巨像房间门口的小怪。萨满和法师站在西侧平台口，坦克、盗贼、牧师在东边 23–27 码处打怪。500.6 一只达卡莱魔像（guid 92）接战，第一目标是盗贼（更正：先前误写成萨满）；502–504 萨满对它放烈焰震击、雷霆风暴后它转打萨满，之后 20 秒一直近战他；515.0 一只活体魔精也过来打他。坦克 508.4 对萨满放过一次正义防御、509.0 制裁之手给了另一只，魔像 6 秒后又回到萨满身上。514–524 这 10 秒里萨满吃了 9 下共 26473，牧师一直在加（约 14k），没顶住。萨满 24 秒坐标没变，一直站着读闪电箭，没有向坦克靠拢。回放 521 秒截图已看：坦克面板显示清算之手和正义防御**都已就绪**，但这 10 秒里一个都没用在萨满身上的怪上。真人：被怪打的远程往坦克身边跑；坦克嘲讽好了就接。 | 验收期间不改。与本轮六项改动无关：坦克当前目标不是打萨满的那两只，修法 A 的新分支不涉及；低血的只有萨满自己，F 不挡给他的盾。证据: 事件流 500.6 `creature_engage` 的 victim 是萨满；tauntgap 该事件 `tank_target=False rd_to=` 为空。后续调查（common/member-attacked-away-from-tank.md 2.5 节）：503.8–508.3 触发器每 tick 都亮但被拉怪乘数清零（日志 23 行）；516.4 起坦克躲圈挪到门洞墙后，离线视线被挡，触发器 8 秒没亮。坦克是先拉怪后退 27 码，萨满停在出手点开火。归入跨副本共性“非坦克被怪打时不靠拢、坦克不接”，与乌特加德城堡熔炉房、净化斯坦索姆市政厅同类。 |

## 逐次倒推

### 1. v8/realm2 524 s (8:44) shaman_elemental:1120

```
== shaman_elemental:1120 died at 524.4 s; tank paladin_prot:1116; window 509.4-524.4 s
  509 hp 13468/17239 gap  27.3 | near: 达卡莱魔像#92@3->paladin_prot:1116, 达卡莱魔像#93@4->paladin_prot:1116
  510 hp 17239/17239 gap  27.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱魔像#92@3->paladin_prot:1116 | tank did: drop target
  511 hp 17239/17239 gap  27.3 moved v 0.0 t 4.0 (gap +0.1) | near: 达卡莱魔像#92@3->paladin_prot:1116 | tank did: tank assist
      511.4 hit      0 达卡莱魔像#92 melee TARGETED
  512 hp 17239/17239 gap  27.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱魔像#92@3->shaman_elemental:1120
  513 hp 17239/17239 gap  27.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱魔像#92@3->shaman_elemental:1120
  514 hp 17239/17239 gap  27.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱魔像#92@3->shaman_elemental:1120
      514.4 hit   2789 达卡莱魔像#92 melee TARGETED
  515 hp 14450/17239 gap  27.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱魔像#92@3->shaman_elemental:1120
  516 hp 15831/17239 gap  27.3 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱魔像#92@3->shaman_elemental:1120, 活体魔精#90@10->priest_disc:1117
  517 hp 15831/17239 gap  25.4 moved v 0.0 t 2.0 (gap -1.9) | near: 活体魔精#90@2->priest_disc:1117, 达卡莱魔像#92@3->shaman_elemental:1120 | tank did: set facing
      517.4 hit   3742 达卡莱魔像#92 melee TARGETED
  518 hp 13052/17239 gap  23.6 moved v 0.0 t 3.1 (gap -1.9) | near: 活体魔精#90@3->shaman_elemental:1120, 达卡莱魔像#92@3->shaman_elemental:1120
      518.0 hit   3279 活体魔精#90 melee TARGETED
  519 hp 14433/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0) | near: 活体魔精#90@3->shaman_elemental:1120, 达卡莱魔像#92@3->shaman_elemental:1120
      519.9 hit   2767 达卡莱魔像#92 melee TARGETED
  520 hp  8989/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0) | near: 活体魔精#90@3->shaman_elemental:1120, 达卡莱魔像#92@3->shaman_elemental:1120
      520.0 hit   2677 活体魔精#90 melee TARGETED
  521 hp 10083/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱魔像#92@2->shaman_elemental:1120, 活体魔精#90@3->shaman_elemental:1120
      521.9 hit   2733 达卡莱魔像#92 melee TARGETED
  522 hp  5793/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱魔像#92@2->shaman_elemental:1120, 活体魔精#90@3->shaman_elemental:1120
      522.0 hit   2938 活体魔精#90 melee TARGETED
  523 hp  5793/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱魔像#92@2->shaman_elemental:1120, 活体魔精#90@3->shaman_elemental:1120
      523.9 hit   2352 达卡莱魔像#92 melee TARGETED
  524 hp  1339/17239 gap  23.6 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱魔像#92@2->shaman_elemental:1120, 活体魔精#90@3->shaman_elemental:1120
      524.1 hit   3196 活体魔精#90 melee TARGETED
      524.4 hit   1885 达卡莱魔像#92 Thunderclap TARGETED
   damage in window: TARGETED 达卡莱魔像 melee 14383 (51%); TARGETED 活体魔精 melee 12090 (43%); TARGETED 达卡莱魔像 Thunderclap 1885 (7%)
   gap 27.3 yd at 511 s -> 23.6 at death; closed by the victim +0.0 yd, by the tank +3.8 yd
```

