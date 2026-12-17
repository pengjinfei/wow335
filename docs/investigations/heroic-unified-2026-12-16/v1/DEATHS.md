# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/../../wow335-data/investigations/heroic-unified-2026-12-16/v1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | v1/realm8 | 1805 s (30:05) | rogue_assassination:1143 | gossip 1660 Brann: start the Tribunal of Ages (12 yd) | damage in window: SPLASH 黑暗符文保卫者 Cleave 12864 (69%); TARGETED 黑暗符文保卫者 melee 5360 (29%); SPLASH 卡德拉克 Glare of the Tribunal 549 (3%)<br>gap 9.5 yd at 1801 s -> 7.2 at death; closed by the victim +0.8 yd, by the tank +1.4 yd | replay/v1-realm8.html#t=1802 ([截图](replay/v1-realm8-1802.png)) | 审判庭一波三只黑暗符文保卫者（追踪日志里的 366、367、368）。第一只 368 碰到盗贼的瞬间（死前 6.7 秒）坦克就把正义防御交了，只接走这一只；0.5 秒后制裁之手又用在上一波的怪 364 上。死前 4.6 秒 366 开始打盗贼，此时两个嘲讽都在冷却（正义防御还剩 5.9 秒、制裁之手 7.5 秒），坦克只能靠普攻抢仇恨，没抢回来。盗贼站在离坦克 5.8 码处 4 秒没动，正好在坦克身上那两只（367、368）的正面：吃了 366 两下近战 5360，加 367、368 各一记顺劈 6857、6007，18524 血打光。真人：坦克留一个嘲讽等整波到齐再用；近战绕到保卫者背后。回放 1802 秒截图已看：盗贼站在坦克西侧、靠保卫者下楼梯进场的那一边，是整波最先碰到的人；坦克面板上清算之手剩 6 秒、正义防御剩 5 秒，两个嘲讽都在冷却。 | 验收期间不改。与本轮六项改动无关。证据: TribunalTaunt 追踪日志，死前 6.7 秒那次正义防御的 `current=364`，不是保卫者，走的是改前就有的分支；修法 A 的新分支在死前 4.1 秒确实判了 366 可接（`guard=366 current=366 gate=eligible`），但正义防御在冷却，没有施放，结果与改前相同。遗留：审判庭“第一只保卫者一到就交正义防御”加“近战站在保卫者正面不躲顺劈”，岩石大厅自己的老风险，列入待修。 |

## 逐次倒推

### 1. v1/realm8 1805 s (30:05) rogue_assassination:1143

```
== rogue_assassination:1143 died at 1805.4 s; tank paladin_prot:1141; window 1790.4-1805.4 s
 1790 hp 18524/18524 gap   9.4
 1791 hp 18524/18524 gap   6.1 moved v 0.0 t 3.5 (gap -3.4) | tank did: tank assist
 1792 hp 18524/18524 gap   6.1 moved v 0.0 t 0.0 (gap -0.0)
 1793 hp 18524/18524 gap   6.1 moved v 0.0 t 0.0 (gap -0.0)
 1794 hp 18524/18524 gap   6.1 moved v 0.0 t 0.0 (gap -0.0)
      1794.8 hit      0 卡德拉克#277 Glare of the Tribunal SPLASH(on 0)
 1795 hp 18524/18524 gap   6.1 moved v 0.0 t 0.0 (gap -0.0)
 1796 hp 18524/18524 gap   6.1 moved v 0.0 t 0.0 (gap -0.0)
      1796.3 hit      0 卡德拉克#277 Glare of the Tribunal SPLASH(on 0)
 1797 hp 18524/18524 gap   3.0 moved v 0.0 t 3.5 (gap -3.1) | tank did: tribunal return to hold
 1798 hp 18524/18524 gap   4.0 moved v 5.2 t 2.9 (gap +2.9) | near: 黑暗符文保卫者#368@5->paladin_prot:1141, 黑暗符文保卫者#366@6->shaman_elemental:1145, 黑暗符文保卫者#367@6->shaman_elemental:1145
 1799 hp 18524/18524 gap   3.6 moved v 0.5 t 7.8 (gap +0.5) | near: 黑暗符文保卫者#367@1->shaman_elemental:1145, 黑暗符文保卫者#366@2->paladin_prot:1141 | tank did: tank assist
      1799.4 hit      0 卡德拉克#277 Glare of the Tribunal SPLASH(on 0)
 1800 hp 18524/18524 gap   6.7 moved v 4.0 t 4.7 (gap -0.7) | near: 黑暗符文保卫者#366@3->rogue_assassination:1143
      1800.8 hit      0 卡德拉克#277 Glare of the Tribunal SPLASH(on 0)
 1801 hp 16852/18524 gap   9.5 moved v 0.0 t 3.0 (gap +2.8) | near: 黑暗符文保卫者#366@3->rogue_assassination:1143, 黑暗符文保卫者#367@10->paladin_prot:1141 | tank did: set facing
      1801.4 hit   1672 黑暗符文保卫者#366 melee TARGETED
 1802 hp 16852/18524 gap   5.8 moved v 0.0 t 3.9 (gap -3.7) | near: 黑暗符文保卫者#366@3->rogue_assassination:1143, 黑暗符文保卫者#367@7->paladin_prot:1141, 黑暗符文保卫者#368@7->paladin_prot:1141, 铁魔像看守者#369@8->priest_disc:1142
 1803 hp  9995/18524 gap   5.8 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#366@3->rogue_assassination:1143, 黑暗符文保卫者#368@7->paladin_prot:1141, 铁魔像看守者#369@7->shaman_elemental:1145, 黑暗符文保卫者#367@7->mage_fire:1144
      1803.1 hit   6857 黑暗符文保卫者#367 Cleave SPLASH(on paladin_prot:1141)
      1803.9 hit    549 卡德拉克#277 Glare of the Tribunal SPLASH(on 0)
 1804 hp  9446/18524 gap   5.8 moved v 0.0 t 0.0 (gap -0.0) | near: 黑暗符文保卫者#366@3->rogue_assassination:1143, 黑暗符文保卫者#368@7->paladin_prot:1141
      1804.9 hit   6007 黑暗符文保卫者#368 Cleave SPLASH(on paladin_prot:1141)
 1805 hp     0/16384 gap   7.2 moved v 0.9 t 4.3 (gap +1.5) | near: 黑暗符文保卫者#366@3->paladin_prot:1141, 黑暗符文保卫者#368@6->paladin_prot:1141
      1805.4 hit   3688 黑暗符文保卫者#366 melee TARGETED
   damage in window: SPLASH 黑暗符文保卫者 Cleave 12864 (69%); TARGETED 黑暗符文保卫者 melee 5360 (29%); SPLASH 卡德拉克 Glare of the Tribunal 549 (3%)
   gap 9.5 yd at 1801 s -> 7.2 at death; closed by the victim +0.8 yd, by the tank +1.4 yd
```

