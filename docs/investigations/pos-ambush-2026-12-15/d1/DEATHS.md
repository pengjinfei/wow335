# 死亡表：docs/investigations/pos-ambush-2026-12-15/d1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | d1/realm2 | 957 s (15:57) | shaman_elemental:1135 | boss 530 6xWrathbone Siegesmith, 1xForgemaster Garfrost (14 yd) | damage in window: CAST 熔炉之主加弗斯特 Deep Freeze 17460 (78%); SPLASH 熔炉之主加弗斯特 Throw Saronite 2589 (12%); SPLASH 熔炉之主加弗斯特 Permafrost 2249 (10%)<br>gap 14.4 yd at 942 s -> 0.1 at death; closed by the victim -4.5 yd, by the tank +6.7 yd | replay/d1-realm2.html#t=954 (数据目录截图 `replay/d1-realm2-954.png`) | 951.663 牧师才从 17 码外接近，旧盾已破，萨满满血清层但无减伤，957.187 吃 17460 | E 提前找视线，末 6 秒虚弱灵魂挡盾时允许压制 |

## 逐次倒推

### 1. d1/realm2 957 s (15:57) shaman_elemental:1135

```
== shaman_elemental:1135 died at 957.2 s; tank paladin_prot:1131; window 942.2-957.2 s
  942 hp 13874/17239 gap  14.4
  943 hp 13874/17239 gap   6.7 moved v 0.0 t 8.1 (gap -7.7)
  944 hp 11625/17239 gap   2.1 moved v 2.1 t 8.0 (gap -1.6)
      944.0 hit   2249 熔炉之主加弗斯特#45 Permafrost SPLASH(on paladin_prot:1131)
  945 hp 11625/17239 gap   1.1 moved v 3.7 t 4.4 (gap +4.3) | near: 熔炉之主加弗斯特#45@8->paladin_prot:1131
  946 hp 11625/17239 gap   0.1 moved v 2.9 t 2.1 (gap +2.9) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131 | tank did: tank assist
  947 hp 11625/17239 gap   0.1 moved v 0.0 t 0.0 (gap -0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131
  948 hp 11625/17239 gap   0.1 moved v 0.0 t 0.0 (gap -0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131
  949 hp 14944/17239 gap   0.1 moved v 0.0 t 0.0 (gap -0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131
  950 hp 14944/17239 gap   0.1 moved v 0.0 t 0.0 (gap -0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131
  951 hp 14944/17239 gap   0.1 moved v 0.0 t 0.0 (gap -0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131 | tank did: shield of righteousness
  952 hp 17239/17239 gap   0.1 moved v 0.0 t 0.0 (gap -0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131
      952.7 hit   2589 熔炉之主加弗斯特#45 Throw Saronite SPLASH(on paladin_prot:1131)
  953 hp 17239/17239 gap   0.1 moved v 0.1 t 0.0 (gap +0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131
  954 hp 17239/17239 gap   0.1 moved v 0.0 t 0.0 (gap -0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131
  955 hp 17239/17239 gap   0.1 moved v 0.0 t 0.0 (gap -0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131
  956 hp 17239/17239 gap   0.1 moved v 0.0 t 0.0 (gap -0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131
  957 hp     0/14149 gap   0.1 moved v 0.0 t 0.0 (gap -0.0) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1131
      957.2 hit  17460 熔炉之主加弗斯特#45 Deep Freeze CAST(on him; meleeing paladin_prot:1131)
   damage in window: CAST 熔炉之主加弗斯特 Deep Freeze 17460 (78%); SPLASH 熔炉之主加弗斯特 Throw Saronite 2589 (12%); SPLASH 熔炉之主加弗斯特 Permafrost 2249 (10%)
   gap 14.4 yd at 942 s -> 0.1 at death; closed by the victim -4.5 yd, by the tank +6.7 yd
```
