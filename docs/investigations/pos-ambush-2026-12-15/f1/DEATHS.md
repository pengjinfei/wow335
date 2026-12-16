# 死亡表：docs/investigations/pos-ambush-2026-12-15/f1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | f1/realm3 | 2395 s (39:55) | priest_disc:1132 | pack 1441 2xWrathbone Skeleton (hold/from: fought where they stand, a melee stepping north came within 16 yd of pack 1473's Fallen Warrior 22.6 yd off and pulled it, pos_nova r5, pos_nova2 r2, pos_open r2) (11 yd) | damage in window: TARGETED 阵亡的战士 melee 14251 (71%); SPLASH 塌落的冰锥 Ice Shards 5746 (29%)<br>gap 19.8 yd at 2394 s -> 14.7 at death; closed by the victim +0.0 yd, by the tank +5.1 yd | replay/f1-realm3.html#t=2392 (数据目录截图 `replay/f1-realm3-2392.png`) | 2391.836 牧师躲开后归位到冰锥范围，2392.242 被击退，提前引到 1473 两名战士 | G 移动 1473 集合点到坦克实测安全位置 |

## 逐次倒推

### 1. f1/realm3 2395 s (39:55) priest_disc:1132

```
== priest_disc:1132 died at 2395.1 s; tank paladin_prot:1131; window 2380.1-2395.1 s
 2380 hp 17050/17050 gap   6.7
 2381 hp 17050/17050 gap   6.7 moved v 0.0 t 0.0 (gap -0.0)
 2382 hp 17050/17050 gap   6.7 moved v 0.0 t 0.0 (gap -0.0)
 2383 hp 17050/17050 gap   6.7 moved v 0.0 t 0.0 (gap -0.0)
 2384 hp 17050/17050 gap   6.7 moved v 0.0 t 0.0 (gap -0.0)
 2385 hp 17050/17050 gap   6.7 moved v 0.0 t 0.0 (gap -0.0)
 2386 hp 17050/17050 gap   6.7 moved v 0.0 t 0.0 (gap -0.0)
 2387 hp 17050/17050 gap   6.7 moved v 0.0 t 0.0 (gap -0.0)
 2388 hp 17050/17050 gap   6.7 moved v 0.0 t 0.0 (gap -0.0) | near: 塌落的冰锥#877@6->0
 2389 hp 17050/17050 gap   2.9 moved v 4.5 t 0.0 (gap -3.8) | near: 塌落的冰锥#880@9->0
 2390 hp 17050/17050 gap   0.4 moved v 3.0 t 0.0 (gap -2.5)
 2391 hp 17050/17050 gap   4.0 moved v 3.9 t 0.0 (gap +3.6) | near: 塌落的冰锥#877@8->0
 2392 hp 14191/17050 gap   7.8 moved v10.0 t 0.0 (gap +3.8) | near: 塌落的冰锥#880@3->0
      2392.2 hit   5746 塌落的冰锥#877 Ice Shards SPLASH(on 0)
 2393 hp 14191/17050 gap  16.1 moved v 8.4 t 0.0 (gap +8.3) | near: 塌落的冰锥#880@8->0 | tank did: add all loot
 2394 hp  9402/17050 gap  19.8 moved v 3.6 t 0.0 (gap +3.6) | near: 阵亡的战士#28@3->priest_disc:1132, 阵亡的战士#217@7->priest_disc:1132 | tank did: drop target
      2394.2 hit   4789 阵亡的战士#28 melee TARGETED
 2395 hp     0/13890 gap  14.7 moved v 0.0 t 5.4 (gap -5.1) | near: 阵亡的战士#28@8->0
      2395.1 hit   9462 阵亡的战士#217 melee TARGETED
   damage in window: TARGETED 阵亡的战士 melee 14251 (71%); SPLASH 塌落的冰锥 Ice Shards 5746 (29%)
   gap 19.8 yd at 2394 s -> 14.7 at death; closed by the victim +0.0 yd, by the tank +5.1 yd
```
