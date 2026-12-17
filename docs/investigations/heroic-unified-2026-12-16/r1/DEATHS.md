# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/r1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | r1/realm6 | 182 s (3:02) | mage_fire:1094 | pack 159 2xAhn'kahar Watcher (19 yd) | damage in window: TARGETED 深渊爬行者 melee 14199 (47%); SPLASH 深渊爬行者 Glutinous Poison 6992 (23%); DOT 深渊爬行者 Fatal Sting 5338 (18%); TARGETED 深渊爬行者 Glutinous Poison 3605 (12%)<br>gap 12.2 yd at 167 s -> 4.8 at death; closed by the victim -4.5 yd, by the tank +12.2 yd | replay/r1-realm6.html#t=179 ([截图](replay/r1-realm6-179.png)) | 三只深渊爬行者，全队叠在坦克 5 码内。法师 175.8–176.4 火球暴击 6448 + 炎爆 3713 + 活动炸弹打 #15，177.2 起 #15 转打法师。此时 #15 正是坦克当前目标：制裁之手 174.2 已用在 #16 上（冷却到 182.2），而“对队友正义防御”把坦克当前目标排除在外（PaladinActions.cpp:281 current_target），179.9 冷却好的正义防御给了满血的萨满（#16）。法师 5 秒无人嘲讽，182.0–182.2 近战 4384 + 粘性毒药 3605 + 致命毒刺 5338 同时落下，从 10937 直接死亡。真人坦克会用任何一个可用的嘲讽把打布衣的怪拉回来。 | 基线期间不改。修法候选 A（共享层，圣骑士）：制裁之手在冷却时，“对队友正义防御”不再排除坦克当前目标；同票时已按血量低者优先，本例会选中 66% 血的法师。基线 64 场跑完后用跨本计数核对出现次数，经独立审查再编译。 |

## 逐次倒推

### 1. r1/realm6 182 s (3:02) mage_fire:1094

```
== mage_fire:1094 died at 182.2 s; tank paladin_prot:1091; window 167.2-182.2 s
  167 hp 15402/16473 gap  12.2
  168 hp 15453/16473 gap  12.2 moved v 0.0 t 0.0 (gap -0.0)
  169 hp 15453/16473 gap  12.2 moved v 0.0 t 0.0 (gap -0.0) | near: 深渊爬行者#17@7->paladin_prot:1091 | tank did: pull end
  170 hp 15453/16473 gap  12.2 moved v 0.0 t 0.0 (gap -0.0) | near: 深渊爬行者#17@4->paladin_prot:1091, 深渊爬行者#15@9->paladin_prot:1091
      170.9 hit   3496 深渊爬行者#17 Glutinous Poison SPLASH(on paladin_prot:1091)
  171 hp 11957/16473 gap   6.1 moved v 0.0 t 6.4 (gap -6.1) | near: 深渊爬行者#17@2->paladin_prot:1091, 深渊爬行者#15@7->paladin_prot:1091, 深渊爬行者#16@10->paladin_prot:1091 | tank did: righteous defense
      171.1 hit   3496 深渊爬行者#16 Glutinous Poison SPLASH(on paladin_prot:1091)
  172 hp 11609/16473 gap   4.5 moved v 0.0 t 1.9 (gap -1.6) | near: 深渊爬行者#17@1->paladin_prot:1091, 深渊爬行者#15@7->paladin_prot:1091, 深渊爬行者#16@7->paladin_prot:1091
  173 hp 11609/16473 gap   4.5 moved v 0.0 t 0.0 (gap -0.0) | near: 深渊爬行者#17@2->paladin_prot:1091, 深渊爬行者#15@7->paladin_prot:1091, 深渊爬行者#16@7->paladin_prot:1091
  174 hp 11609/16473 gap   4.5 moved v 0.0 t 0.0 (gap -0.0) | near: 深渊爬行者#17@2->paladin_prot:1091, 深渊爬行者#15@7->paladin_prot:1091, 深渊爬行者#16@7->paladin_prot:1091
  175 hp 11609/16473 gap   1.6 moved v 0.0 t 3.8 (gap -2.9) | near: 深渊爬行者#17@2->paladin_prot:1091, 深渊爬行者#15@5->paladin_prot:1091, 深渊爬行者#16@7->paladin_prot:1091 | tank did: tank face
  176 hp 16224/16473 gap   8.4 moved v 1.6 t 6.8 (gap +6.6) | near: 深渊爬行者#17@6->paladin_prot:1091, 深渊爬行者#15@6->paladin_prot:1091, 深渊爬行者#16@8->paladin_prot:1091
  177 hp 16224/16473 gap  11.0 moved v 3.4 t 0.7 (gap +2.6) | near: 深渊爬行者#15@6->mage_fire:1094 | tank did: reach melee
      177.2 hit   4279 深渊爬行者#15 melee TARGETED
  178 hp 16473/16473 gap   5.8 moved v 0.0 t 5.2 (gap -5.2) | near: 深渊爬行者#15@3->mage_fire:1094, 深渊爬行者#17@7->paladin_prot:1091, 深渊爬行者#16@9->shaman_elemental:1095
  179 hp 16473/16473 gap   5.8 moved v 0.0 t 0.0 (gap -0.0) | near: 深渊爬行者#15@3->mage_fire:1094, 深渊爬行者#17@7->paladin_prot:1091, 深渊爬行者#16@9->shaman_elemental:1095
      179.6 hit   5536 深渊爬行者#15 melee TARGETED
  180 hp 10937/16473 gap   5.8 moved v 0.0 t 0.0 (gap -0.0) | near: 深渊爬行者#15@3->mage_fire:1094, 深渊爬行者#17@7->paladin_prot:1091, 深渊爬行者#16@8->paladin_prot:1091
  181 hp 10937/16473 gap   4.8 moved v 0.0 t 1.0 (gap -1.0) | near: 深渊爬行者#15@2->mage_fire:1094, 深渊爬行者#16@6->paladin_prot:1091, 深渊爬行者#17@7->paladin_prot:1091
  182 hp  6553/16473 gap   4.8 moved v 0.0 t 0.0 (gap -0.0) | near: 深渊爬行者#15@2->mage_fire:1094, 深渊爬行者#16@6->paladin_prot:1091, 深渊爬行者#17@7->paladin_prot:1091
      182.0 hit   4384 深渊爬行者#15 melee TARGETED
      182.2 hit   3605 深渊爬行者#15 Glutinous Poison TARGETED
      182.2 hit   5338 深渊爬行者#15 Fatal Sting DOT
   damage in window: TARGETED 深渊爬行者 melee 14199 (47%); SPLASH 深渊爬行者 Glutinous Poison 6992 (23%); DOT 深渊爬行者 Fatal Sting 5338 (18%); TARGETED 深渊爬行者 Glutinous Poison 3605 (12%)
   gap 12.2 yd at 167 s -> 4.8 at death; closed by the victim -4.5 yd, by the tank +12.2 yd
```

