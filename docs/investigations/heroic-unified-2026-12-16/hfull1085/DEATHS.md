# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/hfull1085

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | hfull1085/realm4 | 111 s (1:51) | rogue_assassination:1163 | summoned 60 waves, Meathook, Salramm (24 yd) | damage in window: TARGETED 狼吞虎咽的食尸鬼 melee 19207 (93%); TARGETED 复活的僵尸 melee 1396 (7%)<br>gap 33.7 yd at 107 s -> 23.7 at death; closed by the victim +13.6 yd, by the tank -3.6 yd | replay/hfull1085-realm4.html#t=108 ([截图](replay/hfull1085-realm4-108.png)) | 没进战斗的坦克和牧师 1 秒才思考一次，选目标、切引擎、出手各要一次，2.7 秒内都没出手 | 第 109 轮 playerbots 6a05efe8：队里有人正在挨打就按战斗频率思考（H5-113） |

## 逐次倒推

### 1. hfull1085/realm4 111 s (1:51) rogue_assassination:1163

```
== rogue_assassination:1163 died at 111.6 s; tank paladin_prot:1161; window 96.6-111.6 s
   96 hp 18524/18524 gap  22.8 | tank did: dungeon run advance
   97 hp 18524/18524 gap  25.9 moved v 0.0 t 3.1 (gap +3.1) | tank did: dungeon run advance
   98 hp 18524/18524 gap  33.2 moved v 0.0 t 7.3 (gap +7.3)
   99 hp 18524/18524 gap  33.3 moved v 7.8 t 7.9 (gap +0.1)
  100 hp 18524/18524 gap  33.2 moved v 8.0 t 7.8 (gap -0.1)
  101 hp 18524/18524 gap  33.2 moved v 8.0 t 7.9 (gap +0.0)
  102 hp 18524/18524 gap  33.2 moved v 7.9 t 8.1 (gap -0.0)
  103 hp 18524/18524 gap  33.0 moved v 8.0 t 7.9 (gap -0.3) | tank did: dungeon run advance
  104 hp 18524/18524 gap  33.0 moved v 8.0 t 7.9 (gap -0.1)
  105 hp 18524/18524 gap  33.5 moved v 7.9 t 8.1 (gap +0.4)
  106 hp 18524/18524 gap  33.5 moved v 8.0 t 8.0 (gap +0.0)
  107 hp 18524/18524 gap  33.7 moved v 8.0 t 8.1 (gap +0.2)
  108 hp 18524/18524 gap  29.5 moved v 7.9 t 3.6 (gap -4.2) | tank did: drop target
  109 hp 12800/18524 gap  25.7 moved v 3.9 t 0.0 (gap -3.8) | near: 复活的僵尸#361@5->rogue_assassination:1163, 复活的僵尸#211@6->rogue_assassination:1163, 狼吞虎咽的食尸鬼#364@6->rogue_assassination:1163, 复活的僵尸#201@9->rogue_assassination:1163 | tank did: tank assist
      109.1 hit    321 复活的僵尸#211 melee TARGETED
      109.1 hit   5057 狼吞虎咽的食尸鬼#364 melee TARGETED
      109.1 hit    346 复活的僵尸#361 melee TARGETED
      109.2 hit    371 复活的僵尸#201 melee TARGETED
      109.6 hit   4569 狼吞虎咽的食尸鬼#363 melee TARGETED
  110 hp  7860/18524 gap  23.7 moved v 3.9 t 0.0 (gap -1.9) | near: 复活的僵尸#201@2->rogue_assassination:1163, 狼吞虎咽的食尸鬼#364@2->rogue_assassination:1163, 狼吞虎咽的食尸鬼#363@3->rogue_assassination:1163, 复活的僵尸#361@5->rogue_assassination:1163 | tank did: drop target
  111 hp  2807/18524 gap  23.7 moved v 0.0 t 0.0 (gap -0.0) | near: 狼吞虎咽的食尸鬼#364@2->rogue_assassination:1163, 复活的僵尸#361@3->rogue_assassination:1163, 狼吞虎咽的食尸鬼#363@3->rogue_assassination:1163
      111.1 hit   4695 狼吞虎咽的食尸鬼#364 melee TARGETED
      111.1 hit    358 复活的僵尸#361 melee TARGETED
      111.6 hit   4886 狼吞虎咽的食尸鬼#363 melee TARGETED
   damage in window: TARGETED 狼吞虎咽的食尸鬼 melee 19207 (93%); TARGETED 复活的僵尸 melee 1396 (7%)
   gap 33.7 yd at 107 s -> 23.7 at death; closed by the victim +13.6 yd, by the tank -3.6 yd
```

