# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/../../wow335-data/investigations/heroic-unified-2026-12-16/v2

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | v2/realm3 | 75 s (1:15) | priest_disc:1112 | pack 118 2xDrakkari Guardian, 1xScourge Reanimator (14 yd) | damage in window: DOT 复活的达卡莱灵魂法师 Shadow Void 18322 (100%)<br>gap 12.0 yd at 71 s -> 12.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/v2-realm3.html#t=72 ([截图](replay/v2-realm3-72.png)) | 开场第一组（pack 118），坦克在 8.6 码外打怪，牧师和法师站在集合点 (-512,-592)。68.0 亡魂法师把暗影虚空 59014 放在法师脚下：Spell.dbc Effect 27 持续性地面光环，10 秒，每秒一跳 2255–2537，不可驱散。两人各吃满 8 跳（18322、17846）在 75–76 秒同时死亡。牧师的动作日志里 `avoid aoe` 只有 4 次：两次 OK、两次 FAILED，她从圈心走开 3.4 码停在离圈心 4.2 码处（事件里圈半径记为 4.0），仍然每秒挨一跳。她全程 `in_combat=false`，引擎在跑非战斗那套（`check mount state`、`follow`、`add gathering loot`），8 秒里没有任何治疗和上盾，8 秒只跑了约 5 个 tick。真人：脚下出圈立刻走出去，牧师边走边给自己套盾。回放 72 秒截图已看：两人贴在走廊拐角的墙边，红圈罩着法师，牧师面板显示正在执行 avoid aoe、身上暗影虚空还剩 6 秒，时间轴上两人这段都是“AI 空转”的灰色。 | 验收期间不改。与本轮六项改动无关：改动没有碰移动、躲圈和引擎切换。证据: 基线四场达克萨隆同一技能共 28 次站圈，最长 4 跳（9336），站满 8 跳是第一次，但“躲圈失败”和“治疗停在非战斗引擎”基线就有（FINDINGS“还没有修法的近危”第 1 项）。待查：`avoid aoe` 为什么判定 4.2 码已安全（实际伤害半径含目标体型）以及法师 OK 后为什么没动。列入共享层待修。 |
| 2 | v2/realm3 | 75 s (1:15) | mage_fire:1114 | pack 118 2xDrakkari Guardian, 1xScourge Reanimator (13 yd) | damage in window: DOT 复活的达卡莱灵魂法师 Shadow Void 17846 (100%)<br>gap 7.8 yd at 60 s -> 7.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/v2-realm3.html#t=72 ([截图](replay/v2-realm3-72.png)) | 开场第一组（pack 118），坦克在 8.6 码外打怪，牧师和法师站在集合点 (-512,-592)。68.0 亡魂法师把暗影虚空 59014 放在法师脚下：Spell.dbc Effect 27 持续性地面光环，10 秒，每秒一跳 2255–2537，不可驱散。两人各吃满 8 跳（18322、17846）在 75–76 秒同时死亡。法师全程站在圈心 (-511.48,-592.29) 没有位移。动作日志里 `avoid aoe` 4 次：1 次 FAILED、1 次 OK、2 次 FAILED，OK 那次之后坐标也没变。牧师没进战斗引擎，没人给他加血。真人：立刻走出圈。 | 验收期间不改。与本轮六项改动无关：改动没有碰移动、躲圈和引擎切换。证据: 基线四场达克萨隆同一技能共 28 次站圈，最长 4 跳（9336），站满 8 跳是第一次，但“躲圈失败”和“治疗停在非战斗引擎”基线就有（FINDINGS“还没有修法的近危”第 1 项）。待查：`avoid aoe` 为什么判定 4.2 码已安全（实际伤害半径含目标体型）以及法师 OK 后为什么没动。列入共享层待修。 |

## 逐次倒推

### 1. v2/realm3 75 s (1:15) priest_disc:1112

```
== priest_disc:1112 died at 76.0 s; tank paladin_prot:1111; window 61.0-76.0 s
   60 hp 17050/17050 gap   8.7 | near: 复活的达卡莱灵魂法师#43@8->paladin_prot:1111
   61 hp 17050/17050 gap   8.7 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@8->paladin_prot:1111
   62 hp 17050/17050 gap   8.7 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@8->paladin_prot:1111
   63 hp 17050/17050 gap   8.7 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@8->paladin_prot:1111
   64 hp 17050/17050 gap   8.7 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@8->paladin_prot:1111
   65 hp 17050/17050 gap   8.7 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@8->paladin_prot:1111
   66 hp 17050/17050 gap   8.7 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@8->paladin_prot:1111
   67 hp 17050/17050 gap   8.7 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@8->paladin_prot:1111
   68 hp 17050/17050 gap   8.7 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@8->paladin_prot:1111 | tank did: shield of righteousness
      69.0 hit   2255 复活的达卡莱灵魂法师#43 Shadow Void DOT
   69 hp 14795/17050 gap   8.7 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@8->paladin_prot:1111
      70.0 hit   2255 复活的达卡莱灵魂法师#43 Shadow Void DOT
   70 hp 12632/17050 gap  11.8 moved v 3.2 t 0.0 (gap +3.1)
      71.0 hit   2255 复活的达卡莱灵魂法师#43 Shadow Void DOT
   71 hp 10377/17050 gap  12.0 moved v 0.2 t 0.0 (gap +0.2)
      72.0 hit   2255 复活的达卡莱灵魂法师#43 Shadow Void DOT
   72 hp  8214/17050 gap  12.0 moved v 0.0 t 0.0 (gap -0.0)
      73.0 hit   2255 复活的达卡莱灵魂法师#43 Shadow Void DOT
   73 hp  5959/17050 gap  12.0 moved v 0.0 t 0.0 (gap -0.0)
      74.0 hit   2537 复活的达卡莱灵魂法师#43 Shadow Void DOT
   74 hp  3514/17050 gap  12.0 moved v 0.0 t 0.0 (gap -0.0)
      75.0 hit   2255 复活的达卡莱灵魂法师#43 Shadow Void DOT
   75 hp  1259/17050 gap  12.0 moved v 0.0 t 0.0 (gap -0.0)
      76.0 hit   2255 复活的达卡莱灵魂法师#43 Shadow Void DOT
   damage in window: DOT 复活的达卡莱灵魂法师 Shadow Void 18322 (100%)
   gap 12.0 yd at 71 s -> 12.0 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 2. v2/realm3 75 s (1:15) mage_fire:1114

```
== mage_fire:1114 died at 76.0 s; tank paladin_prot:1111; window 61.0-76.0 s
   60 hp 16473/16473 gap   7.8 | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
   61 hp 16473/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
   62 hp 16473/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
   63 hp 16473/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
   64 hp 16473/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
   65 hp 16473/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
   66 hp 16473/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
   67 hp 16473/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
   68 hp 16473/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111 | tank did: shield of righteousness
      69.0 hit   1815 复活的达卡莱灵魂法师#43 Shadow Void DOT
   69 hp 14658/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
      70.0 hit   2420 复活的达卡莱灵魂法师#43 Shadow Void DOT
   70 hp 12238/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
      71.0 hit   2420 复活的达卡莱灵魂法师#43 Shadow Void DOT
   71 hp  9818/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
      72.0 hit   2420 复活的达卡莱灵魂法师#43 Shadow Void DOT
   72 hp  7398/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
      73.0 hit   2117 复活的达卡莱灵魂法师#43 Shadow Void DOT
   73 hp  5281/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
      74.0 hit   2117 复活的达卡莱灵魂法师#43 Shadow Void DOT
   74 hp  3164/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
      75.0 hit   2117 复活的达卡莱灵魂法师#43 Shadow Void DOT
   75 hp  1047/16473 gap   7.8 moved v 0.0 t 0.0 (gap -0.0) | near: 复活的达卡莱灵魂法师#43@7->paladin_prot:1111
      76.0 hit   2420 复活的达卡莱灵魂法师#43 Shadow Void DOT
   damage in window: DOT 复活的达卡莱灵魂法师 Shadow Void 17846 (100%)
   gap 7.8 yd at 60 s -> 7.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

