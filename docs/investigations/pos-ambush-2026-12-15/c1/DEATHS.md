# 死亡表：docs/investigations/pos-ambush-2026-12-15/c1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | c1/realm5 | 2207 s (36:47) | mage_fire:1134 | pack 1330 2xFallen Warrior (hold: the tank walked up to 9 yd and held one; the other took the ranged following it - mage pos_wait r2, shaman pos_lane2 r6 died under the icicles) (17 yd) | damage in window: TARGETED 阵亡的战士 melee 9472 (56%); TARGETED 阵亡的战士 Arcing Slice 7334 (44%)<br>gap 32.0 yd at 2205 s -> 30.1 at death; closed by the victim +1.9 yd, by the tank +0.0 yd | replay/c1-realm5.html#t=2204 (数据目录截图 `replay/c1-realm5-2204.png`) | 1330 发起拉怪就解除集合，2188.099 法师跟过坦克，坦克回退约 30 码后 #40 转萨满再转法师 | D 只给 1330 加 stay=1，开怪前队友留在坡下 |

## 逐次倒推

### 1. c1/realm5 2207 s (36:47) mage_fire:1134

```
== mage_fire:1134 died at 2207.9 s; tank paladin_prot:1131; window 2192.9-2207.9 s
 2192 hp 16409/16473 gap  29.4 | near: 阵亡的战士#40@9->paladin_prot:1131
 2193 hp 16409/16473 gap  31.4 moved v 0.0 t 2.0 (gap +2.0) | near: 阵亡的战士#40@7->paladin_prot:1131
 2194 hp 16460/16473 gap  31.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#40@7->paladin_prot:1131 | tank did: divine plea
 2195 hp 16460/16473 gap  31.4 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#40@7->paladin_prot:1131
 2196 hp 16460/16473 gap  29.8 moved v 0.0 t 5.3 (gap -1.6) | near: 阵亡的战士#40@7->paladin_prot:1131
 2197 hp 16460/16473 gap  29.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#40@7->paladin_prot:1131
 2198 hp 16460/16473 gap  29.8 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#40@8->paladin_prot:1131
 2199 hp 16460/16473 gap  29.9 moved v 0.0 t 1.4 (gap +0.1) | tank did: tank face
 2200 hp 16460/16473 gap  26.7 moved v 5.0 t 1.0 (gap -3.3)
 2201 hp 16460/16473 gap  26.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#40@9->shaman_elemental:1135
 2202 hp 16460/16473 gap  26.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#40@3->shaman_elemental:1135
 2203 hp 16460/16473 gap  28.3 moved v 1.5 t 0.0 (gap +1.5) | near: 阵亡的战士#40@5->shaman_elemental:1135
      2203.9 hit   4479 阵亡的战士#40 melee TARGETED
 2204 hp 11981/16473 gap  31.7 moved v 3.5 t 0.0 (gap +3.5) | near: 阵亡的战士#40@3->mage_fire:1134
 2205 hp 11981/16473 gap  32.0 moved v 0.0 t 1.2 (gap +0.3) | near: 阵亡的战士#40@3->mage_fire:1134 | tank did: tank face
 2206 hp 11981/16473 gap  32.0 moved v 0.0 t 0.0 (gap -0.0) | near: 阵亡的战士#40@3->mage_fire:1134
 2207 hp 11981/16473 gap  30.1 moved v 1.9 t 0.0 (gap -1.9) | near: 阵亡的战士#40@1->mage_fire:1134, 塌落的冰锥#573@10->0
      2207.8 hit   7334 阵亡的战士#40 Arcing Slice TARGETED
      2207.9 hit   4993 阵亡的战士#40 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 9472 (56%); TARGETED 阵亡的战士 Arcing Slice 7334 (44%)
   gap 32.0 yd at 2205 s -> 30.1 at death; closed by the victim +1.9 yd, by the tank +0.0 yd
```
