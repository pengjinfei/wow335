# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/../../wow335-data/investigations/heroic-unified-2026-12-16/r6

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r6/realm3 | 788 s (13:08) | priest_disc:1177 | gossip 57 herald: the Grand Champions (6 yd) | damage in window: SPLASH 黑骑士 Death's Bite 25671 (100%)<br>gap 15.7 yd at 773 s -> 15.7 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/r6-realm3.html#t=785 ([截图](replay/r6-realm3-785.png)) | 黑骑士三阶段，死亡撕咬 67875 每 3.2 秒打全队并叠层（本场叠到 7 层，单跳涨到 4.5k）。782.7 牧师自己中死亡标记 67882，之后每跳吃 8.9k。她 12517/17050，痛苦压制在冷却（剩 124 秒）、身上有虚弱灵魂不能给自己上盾（`toc protect marked - IMPOSSIBLE`）。中标记后的两个公共冷却她给 62% 的法师（783.1）和 77% 的坦克（784.2）上了真言术：盾，785.9 又放了一个群体技能，直到 786.2 被打到 3621 才在 786.8 给自己读快速治疗（+3911），788.8 再吃 8966 死亡，差 1434 血。首领 5 秒后倒地。真人牧师被点名后会立刻连刷自己：783–786 秒两个快速治疗约 8k，就能撑过后两跳。回放 785 秒截图已看：五人都在场中，无走位问题。 | 基线期间不改。候选修法 F（共享层，戒律牧师）：给别人上盾的相关性不得高于治疗低有效血量的成员（含自己），与映像大厅 r4（坦克 28–46% 时连续 4 个公共冷却给 79–94% 的队员上盾）是同一处排序。冠军的试炼层另可补：被标记者是牧师自己且不能上盾时直接自疗。基线后经独立审查再定。 |

## 逐次倒推

### 1. r6/realm3 788 s (13:08) priest_disc:1177

```
== priest_disc:1177 died at 788.8 s; tank paladin_prot:1176; window 773.8-788.8 s
  773 hp 12572/17050 gap  15.7
  774 hp 12572/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
  775 hp 12572/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
      775.8 hit   3276 黑骑士#150 Death's Bite SPLASH(on paladin_prot:1176)
  776 hp  9296/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
  777 hp 10586/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
  778 hp 10586/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: shield of righteousness
  779 hp 17050/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
      779.5 hit      0 黑骑士#150 Death's Bite SPLASH(on paladin_prot:1176)
  780 hp 17050/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
  781 hp 17050/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
  782 hp 17050/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
  783 hp 12517/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0) | tank did: divine sacrifice
      783.0 hit   4533 黑骑士#150 Death's Bite SPLASH(on paladin_prot:1176)
  784 hp 12517/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
  785 hp 12517/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
  786 hp  3621/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
      786.2 hit   8896 黑骑士#150 Death's Bite SPLASH(on paladin_prot:1176)
  787 hp  7532/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
  788 hp  7532/17050 gap  15.7 moved v 0.0 t 0.0 (gap -0.0)
      788.8 hit   8966 黑骑士#150 Death's Bite SPLASH(on paladin_prot:1176)
   damage in window: SPLASH 黑骑士 Death's Bite 25671 (100%)
   gap 15.7 yd at 773 s -> 15.7 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

