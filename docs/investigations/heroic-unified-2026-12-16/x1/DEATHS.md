# 死亡表：/home/pengjinfei/IdeaProjects/github/wow335/../wow335-data/investigations/heroic-unified-2026-12-16/x1

6 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | x1/realm2 | 1645 s (27:25) | mage_fire:1054 | pack 1515 1xDragonflayer Bonecrusher, 1xDragonflayer Runecaster (19 yd) | damage in window: TARGETED 掠龙裂心者 melee 8415 (41%); TARGETED 掠龙裂心者 Throw 5049 (24%); TARGETED 掠龙裂心者 Piercing Jab 4962 (24%); TARGETED 掠龙裂心者 Wing Clip 2267 (11%)<br>gap 3.5 yd at 1630 s -> 3.5 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/x1-realm2.html#t=1642 | 乌特加德城堡 pack 1515（掠龙裂心者一只在外）。全队站在一起（法师离坦克 3.5 码），领队在做控制标记和路线推进。1642.7 秒裂心者远程投掷第一下打法师 5049，冲上来近战加断筋、穿刺，3 秒 20.7k，1645.6 死亡。坦克就在她身边，这 3 秒里做的是给队友读圣光术，没有嘲讽。这一场在 WSL 上跑，死亡表不带截图，没有看回放。真人：怪先打了身边的法师，坦克立刻嘲讽。 | 不在本批改。属于“怪的第一目标是非坦克”，加上坦克接手慢（共性分析里中位 4.7 秒）。领队停步距离那项管不到会远程出手的怪。证据: 事件流 1642.7 第一下是 `Throw`，目标法师；坦克日志该秒是 `holy light on party`。没查清：坦克为什么读圣光术而不是嘲讽（正义防御当时是否就绪）。 |

## 逐次倒推

### 1. x1/realm2 1645 s (27:25) mage_fire:1054

```
== mage_fire:1054 died at 1645.6 s; tank paladin_prot:1051; window 1630.6-1645.6 s
 1630 hp 16382/16473 gap   3.5
 1631 hp 16433/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
 1632 hp 16433/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
 1633 hp 16473/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
 1634 hp 16473/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
 1635 hp 16473/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
 1636 hp 16473/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: trash cc mark
 1637 hp 16473/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
 1638 hp 16473/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: drop target
 1639 hp 16473/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: pull end
 1640 hp 16473/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
 1641 hp 16473/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: cast blessing
 1642 hp 11424/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | near: 掠龙裂心者#79@10->mage_fire:1054
      1642.7 hit   5049 掠龙裂心者#79 Throw TARGETED
 1643 hp  5180/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | near: 掠龙裂心者#79@3->mage_fire:1054 | tank did: holy light on party
      1643.6 hit   3977 掠龙裂心者#79 melee TARGETED
      1643.6 hit   2267 掠龙裂心者#79 Wing Clip TARGETED
 1644 hp  8293/16473 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | near: 掠龙裂心者#79@3->mage_fire:1054
 1645 hp     0/13453 gap   3.5 moved v 0.0 t 0.0 (gap -0.0) | near: 掠龙裂心者#79@1->shaman_elemental:1055
      1645.6 hit   4962 掠龙裂心者#79 Piercing Jab TARGETED
      1645.6 hit   4438 掠龙裂心者#79 melee TARGETED
   damage in window: TARGETED 掠龙裂心者 melee 8415 (41%); TARGETED 掠龙裂心者 Throw 5049 (24%); TARGETED 掠龙裂心者 Piercing Jab 4962 (24%); TARGETED 掠龙裂心者 Wing Clip 2267 (11%)
   gap 3.5 yd at 1630 s -> 3.5 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

