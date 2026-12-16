# 死亡表：docs/investigations/pos-ambush-2026-12-15/j1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | j1/realm5 | 1954 s (32:34) | rogue_assassination:1133 | summoned 1040 second ambush, upper (8 yd) | damage in window: TARGETED 怒骨冰骸 melee 18558 (100%)<br>gap 45.0 yd at 1943 s -> 43.8 at death; closed by the victim +0.0 yd, by the tank +1.2 yd | replay/j1-realm5.html#t=1951 (数据目录截图 `replay/j1-realm5-1951.png`) | 1937.243 牧师径向躲冰圈后距盗贼约 44 码，坦克因治疗距离拒追，盗贼吃三刀无治疗 | PLAN K，牧师优先侧向躲圈并覆盖远端冰骸，保留原退路 |

## 逐次倒推

### 1. j1/realm5 1954 s (32:34) rogue_assassination:1133

```
== rogue_assassination:1133 died at 1954.3 s; tank paladin_prot:1131; window 1939.3-1954.3 s
 1939 hp 18524/18524 gap  44.9 | near: 怒骨冰骸#433@3->shaman_elemental:1135 | tank did: tank assist
 1940 hp 18524/18524 gap  44.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->shaman_elemental:1135
 1941 hp 18524/18524 gap  44.9 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->paladin_prot:1131 | tank did: tank assist
 1942 hp 18524/18524 gap  44.9 moved v 0.0 t 0.1 (gap +0.0) | near: 怒骨冰骸#433@3->paladin_prot:1131 | tank did: tank assist
 1943 hp 18524/18524 gap  45.0 moved v 0.0 t 1.3 (gap +0.1) | near: 怒骨冰骸#433@3->paladin_prot:1131 | tank did: consecration
 1944 hp 13480/18524 gap  43.8 moved v 0.0 t 1.5 (gap -1.2) | near: 怒骨冰骸#433@3->rogue_assassination:1133
      1944.2 hit   5044 怒骨冰骸#433 melee TARGETED
 1945 hp 13480/18524 gap  43.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->rogue_assassination:1133
 1946 hp 13480/18524 gap  43.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->rogue_assassination:1133
 1947 hp 13480/18524 gap  43.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->rogue_assassination:1133
 1948 hp 13480/18524 gap  43.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->rogue_assassination:1133
 1949 hp 13480/18524 gap  43.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->rogue_assassination:1133
 1950 hp 13480/18524 gap  43.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->rogue_assassination:1133
 1951 hp 13480/18524 gap  43.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->rogue_assassination:1133
 1952 hp  8166/18524 gap  43.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->rogue_assassination:1133
      1952.3 hit   5314 怒骨冰骸#433 melee TARGETED
 1953 hp  8166/18524 gap  43.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@3->rogue_assassination:1133
 1954 hp     0/16384 gap  43.8 moved v 0.0 t 0.0 (gap -0.0) | near: 怒骨冰骸#433@5->paladin_prot:1131
      1954.3 hit   8200 怒骨冰骸#433 melee TARGETED
   damage in window: TARGETED 怒骨冰骸 melee 18558 (100%)
   gap 45.0 yd at 1943 s -> 43.8 at death; closed by the victim +0.0 yd, by the tank +1.2 yd
```
