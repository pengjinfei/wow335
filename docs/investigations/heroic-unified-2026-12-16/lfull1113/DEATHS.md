# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/lfull1113

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | lfull1113/realm2 | 806 s (13:26) | rogue_assassination:1183 | boss 69 Falric: intro and waves 1-4 (2 yd) | damage in window: TARGETED 鬼魂法师 melee 12481 (52%); CAST 受尽折磨的火枪手 Ice Shot 11649 (48%)<br>gap 11.8 yd at 797 s -> 1.9 at death; closed by the victim +2.4 yd, by the tank +7.5 yd | replay/lfull1113-realm2.html#t=803 ([截图](replay/lfull1113-realm2-803.png)) | 盗贼两次抢走鬼魂法师：793.8 秒和 800.9 秒。第二次他的仇恨是坦克的 98%，控仇恨规则把毁伤的预计仇恨算成 0，放行后到 119%。之后被近战两下 12481，加两名火枪手寒冰射击 11649。牧师 805.3 秒驱散的是寒冰射击的昏迷，没有选错。 | 改（第 113 轮，H5-117）：预计仇恨算上武器技能和下一轮普攻；嫁祸期间放行。近 198 场盗贼抢怪 72 次，48 次前 2.5 秒内有武器技能。 |

## 逐次倒推

### 1. lfull1113/realm2 806 s (13:26) rogue_assassination:1183

```
== rogue_assassination:1183 died at 806.4 s; tank paladin_prot:1181; window 791.4-806.4 s
  791 hp 20581/21084 gap   8.1 | near: 鬼魂法师#30@3->paladin_prot:1181 | tank did: righteous defense
  792 hp 20581/21084 gap   8.1 moved v 0.0 t 0.0 (gap -0.0) | near: 鬼魂法师#30@3->paladin_prot:1181
  793 hp 20581/21084 gap   8.1 moved v 0.0 t 0.0 (gap -0.0) | near: 鬼魂法师#30@3->paladin_prot:1181, 幽灵祭司#23@9->paladin_prot:1181
  794 hp 20581/21084 gap   8.1 moved v 0.0 t 0.0 (gap -0.0) | near: 鬼魂法师#30@3->rogue_assassination:1183, 幽灵祭司#23@9->paladin_prot:1181
  795 hp 20581/21084 gap   8.1 moved v 0.0 t 0.0 (gap -0.0) | near: 鬼魂法师#30@3->rogue_assassination:1183, 幽灵祭司#23@9->paladin_prot:1181 | tank did: cleanse magic on party
  796 hp 20581/21084 gap   7.6 moved v 0.0 t 5.7 (gap -0.5) | near: 鬼魂法师#30@3->rogue_assassination:1183, 幽灵祭司#23@9->paladin_prot:1181
  797 hp 20581/21084 gap  11.8 moved v 0.0 t 7.3 (gap +4.3) | near: 鬼魂法师#30@3->rogue_assassination:1183, 鬼影雇佣兵#8@9->shaman_elemental:1185, 幽灵祭司#23@10->paladin_prot:1181
      797.9 hit   3797 鬼魂法师#30 melee TARGETED
  798 hp 16784/21084 gap   5.0 moved v 0.0 t 8.1 (gap -6.8) | near: 鬼魂法师#30@3->rogue_assassination:1183, 鬼影雇佣兵#8@8->shaman_elemental:1185, 幽灵祭司#23@9->paladin_prot:1181
  799 hp 16784/21084 gap   4.4 moved v 0.0 t 1.3 (gap -0.7) | near: 鬼魂法师#30@3->paladin_prot:1181, 幽灵祭司#23@5->paladin_prot:1181, 鬼影雇佣兵#8@8->paladin_prot:1181 | tank did: righteous defense on party
  800 hp 16784/21084 gap   1.9 moved v 6.1 t 0.0 (gap -2.4) | near: 幽灵祭司#23@1->paladin_prot:1181, 鬼影雇佣兵#8@2->paladin_prot:1181, 鬼魂法师#30@4->paladin_prot:1181 | tank did: consecration
  801 hp 16784/21084 gap   1.9 moved v 0.0 t 0.0 (gap -0.0) | near: 幽灵祭司#23@1->paladin_prot:1181, 鬼影雇佣兵#8@2->paladin_prot:1181, 鬼魂法师#30@4->paladin_prot:1181, 受尽折磨的火枪手#45@7->paladin_prot:1181
  802 hp 16784/21084 gap   1.9 moved v 0.0 t 0.0 (gap -0.0) | near: 幽灵祭司#23@1->paladin_prot:1181, 鬼影雇佣兵#8@2->paladin_prot:1181, 鬼魂法师#30@4->rogue_assassination:1183, 受尽折磨的火枪手#45@7->paladin_prot:1181, 受尽折磨的火枪手#46@9->paladin_prot:1181
  803 hp 18364/21084 gap   1.9 moved v 0.0 t 0.0 (gap -0.0) | near: 幽灵祭司#23@1->paladin_prot:1181, 鬼影雇佣兵#8@2->paladin_prot:1181, 鬼魂法师#30@4->rogue_assassination:1183, 受尽折磨的火枪手#46@5->paladin_prot:1181, 受尽折磨的火枪手#45@7->paladin_prot:1181
  804 hp 18364/21084 gap   1.9 moved v 0.0 t 0.0 (gap -0.0) | near: 幽灵祭司#23@1->paladin_prot:1181, 鬼影雇佣兵#8@2->paladin_prot:1181, 受尽折磨的火枪手#45@4->paladin_prot:1181, 鬼魂法师#30@4->rogue_assassination:1183, 受尽折磨的火枪手#46@5->paladin_prot:1181
      804.9 hit   6039 受尽折磨的火枪手#45 Ice Shot CAST(on him; meleeing paladin_prot:1181)
  805 hp 12325/21084 gap   1.9 moved v 0.0 t 0.0 (gap -0.0) | near: 幽灵祭司#23@1->paladin_prot:1181, 鬼影雇佣兵#8@2->paladin_prot:1181, 受尽折磨的火枪手#45@4->paladin_prot:1181, 鬼魂法师#30@4->rogue_assassination:1183, 受尽折磨的火枪手#46@5->paladin_prot:1181
      805.7 hit   5610 受尽折磨的火枪手#46 Ice Shot CAST(on him; meleeing paladin_prot:1181)
  806 hp  8295/21084 gap   1.9 moved v 0.0 t 0.0 (gap -0.0) | near: 幽灵祭司#23@1->paladin_prot:1181, 鬼影雇佣兵#8@2->paladin_prot:1181, 受尽折磨的火枪手#46@3->paladin_prot:1181, 受尽折磨的火枪手#45@4->paladin_prot:1181, 鬼魂法师#30@4->rogue_assassination:1183
      806.4 hit   8684 鬼魂法师#30 melee TARGETED
   damage in window: TARGETED 鬼魂法师 melee 12481 (52%); CAST 受尽折磨的火枪手 Ice Shot 11649 (48%)
   gap 11.8 yd at 797 s -> 1.9 at death; closed by the victim +2.4 yd, by the tank +7.5 yd
```

