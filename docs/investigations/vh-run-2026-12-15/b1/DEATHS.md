# 死亡表：../wow335-data/investigations/vh-run-2026-12-15/b1

6 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | b1/realm1 | 1011 s (16:51) | mage_fire:1139 | summoned 90 Portal Guardian / Keepers (54 yd) | damage in window: TARGETED 30963 melee 15694 (100%)<br>gap 17.2 yd at 997 s -> 7.1 at death; closed by the victim +0.0 yd, by the tank +10.1 yd | replay/b1-realm1.html#t=1008 | 萨满、法师在南门东 16 码，四怪先选萨满。坦克接回时法师群攻超过三只 30963 的坦克仇恨，1011.837–838 三击 15694 | P1 刷怪前退开，P2 坦克接住守门怪时单体集火 |

## 逐次倒推

### 1. b1/realm1 1011 s (16:51) mage_fire:1139

```
== mage_fire:1139 died at 1011.8 s; tank paladin_prot:1136; window 996.8-1011.8 s
  996 hp 14530/16473 gap  15.9
  997 hp 14530/16473 gap  17.2 moved v 0.0 t 1.9 (gap +1.3)
  998 hp 14530/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0)
  999 hp 14530/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0)
 1000 hp 14530/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0)
 1001 hp 14530/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0)
 1002 hp 14530/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0)
 1003 hp 14530/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0)
 1004 hp 14530/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0) | tank did: hammer of the righteous
 1005 hp 14530/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0) | near: 30963#236@6->shaman_elemental:1140, 30962#237@7->paladin_prot:1136, 30963#239@7->shaman_elemental:1140, 30963#238@7->shaman_elemental:1140 | tank did: tank assist
 1006 hp 14530/16473 gap  17.2 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
 1007 hp 14530/16473 gap  16.1 moved v 0.0 t 1.1 (gap -1.1) | tank did: tank assist
 1008 hp 14530/16473 gap  16.1 moved v 0.0 t 0.0 (gap -0.0)
 1009 hp 14530/16473 gap  15.1 moved v 0.0 t 1.1 (gap -1.1) | near: 30963#239@8->mage_fire:1139, 30963#236@8->mage_fire:1139, 30963#238@9->mage_fire:1139 | tank did: reach melee
 1010 hp 14530/16473 gap  11.3 moved v 0.0 t 3.8 (gap -3.8) | near: 30963#238@3->mage_fire:1139, 30963#239@3->mage_fire:1139, 30963#236@3->mage_fire:1139 | tank did: reach melee
 1011 hp     0/13453 gap   7.1 moved v 0.0 t 4.2 (gap -4.2) | near: 30963#239@3->paladin_prot:1136, 30963#238@3->paladin_prot:1136, 30963#236@4->paladin_prot:1136
      1011.8 hit   5186 30963#239 melee TARGETED
      1011.8 hit   5049 30963#238 melee TARGETED
      1011.8 hit   5459 30963#236 melee TARGETED
   damage in window: TARGETED 30963 melee 15694 (100%)
   gap 17.2 yd at 997 s -> 7.1 at death; closed by the victim +0.0 yd, by the tank +10.1 yd
```

