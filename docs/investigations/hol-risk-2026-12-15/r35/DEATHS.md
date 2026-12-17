# 死亡表：../wow335-data/investigations/hol-risk-2026-12-15/r35

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r35/realm7 | 1858 s (30:58) | mage_fire:1074 | pack 1221 1xStormforged Sentinel; V5: pulled from 1058,-155 back to node 1168 like 1205 (.raidtest los from->Sentinel true, hold->from true), away from the 1230 patrol's pull spot. (16 yd) | damage in window: DOT 泰坦神铁先锋 Poison Tipped Spear 11516 (68%); TARGETED 雷铸斥候 melee 5407 (32%)<br>gap 31.5 yd at 1843 s -> 11.3 at death; closed by the victim +9.2 yd, by the tank +13.8 yd | replay/r35-realm7.html#t=1855 (截图（本机 `replay/r35-realm7-1855.png`）) | 前一战后队员往回走，1854.792 秒斥候 126920 先锁法师，1856.790 秒先锋 126934 同样锁法师。1857.057 秒近战 5407，1858.014 秒 59178 两段 5690+5826，合计 16923 超过满血 16473。 | 列入 1237 开怪前返程风险。复核 1230 脱战至下一次集合之间的跟随和拾取，优先让坦克靠近巡逻侧，队友先退至安全处。未改此段，单独追踪。 |

## 逐次倒推

### 1. r35/realm7 1858 s (30:58) mage_fire:1074

```
== mage_fire:1074 died at 1858.0 s; tank paladin_prot:1071; window 1843.0-1858.0 s
 1843 hp 16473/16473 gap  31.5
 1844 hp 16473/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: hammer of the righteous
 1845 hp 16473/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0)
 1846 hp 16473/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0)
 1847 hp 16473/16473 gap  31.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
 1848 hp 16473/16473 gap  25.3 moved v 3.0 t 3.1 (gap -6.1) | tank did: dungeon run advance
 1849 hp 16473/16473 gap  10.1 moved v 7.6 t 7.7 (gap -15.2) | tank did: loot
 1850 hp 16473/16473 gap   3.6 moved v 7.6 t 5.9 (gap -13.0)
 1851 hp 16473/16473 gap   9.5 moved v 7.4 t 1.7 (gap +6.2)
 1852 hp 16473/16473 gap  10.0 moved v 5.3 t 5.5 (gap +1.2) | tank did: dungeon run advance
 1853 hp 16473/16473 gap   1.7 moved v 7.2 t 4.3 (gap -9.6) | tank did: dungeon run advance
 1854 hp 16473/16473 gap   3.4 moved v 6.9 t 8.0 (gap +10.7)
 1855 hp 16473/16473 gap   3.4 moved v 0.0 t 0.1 (gap +0.1) | tank did: drop target
 1856 hp 16473/16473 gap   3.4 moved v 0.0 t 0.0 (gap -0.0) | near: 雷铸斥候#12@6->mage_fire:1074 | tank did: holy shield
 1857 hp 11066/16473 gap   2.8 moved v 3.4 t 2.8 (gap -5.7) | near: 雷铸斥候#12@6->paladin_prot:1071 | tank did: reach melee
      1857.1 hit   5407 雷铸斥候#12 melee TARGETED
 1858 hp     0/13453 gap  11.3 moved v 0.5 t 8.1 (gap +8.5) | near: 雷铸斥候#12@7->paladin_prot:1071
      1858.0 hit   5690 泰坦神铁先锋#15 Poison Tipped Spear DOT
      1858.0 hit   5826 泰坦神铁先锋#15 Poison Tipped Spear DOT
   damage in window: DOT 泰坦神铁先锋 Poison Tipped Spear 11516 (68%); TARGETED 雷铸斥候 melee 5407 (32%)
   gap 31.5 yd at 1843 s -> 11.3 at death; closed by the victim +9.2 yd, by the tank +13.8 yd
```
