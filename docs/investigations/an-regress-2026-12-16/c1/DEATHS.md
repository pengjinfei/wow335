# 死亡表：docs/investigations/an-regress-2026-12-16/c1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | c1/realm3 | 207 s (3:27) | shaman_elemental:1075 | pack 149 1xAnub'ar Warrior, 1xAnub'ar Webspinner (11 yd) | damage in window: TARGETED 看守者纳尔伊 melee 5772 (30%); TARGETED 阿努巴尔战士 Strike 5444 (28%); TARGETED 阿努巴尔暗影法师 Shadow Bolt 4637 (24%); TARGETED 阿努巴尔战士 melee 3472 (18%)<br>gap 4.9 yd at 192 s -> 1.5 at death; closed by the victim +0.0 yd, by the tank +3.4 yd | replay/c1-realm3.html#t=204 ([截图](replay/c1-realm3-204.png)) | 纳尔伊迷惑四人，唯一未受控的萨满承受 19325 点集火，开控前无团队减伤 | D 读条前开神圣牺牲，验覆盖和坦克血线 |

## 逐次倒推

### 1. c1/realm3 207 s (3:27) shaman_elemental:1075

```
== shaman_elemental:1075 died at 207.7 s; tank paladin_prot:1071; window 192.7-207.7 s
  192 hp 14977/17239 gap   4.9 | near: 看守者纳尔伊#16@3->paladin_prot:1071, 阿努巴尔暗影法师#19@3->paladin_prot:1071, 阿努巴尔战士#20@3->paladin_prot:1071 | tank did: hand of reckoning
  193 hp 14977/17239 gap   3.7 moved v 0.0 t 2.3 (gap -1.2) | near: 阿努巴尔战士#20@2->paladin_prot:1071, 看守者纳尔伊#16@3->paladin_prot:1071, 阿努巴尔暗影法师#19@3->paladin_prot:1071 | tank did: tank face
  194 hp 14977/17239 gap   3.7 moved v 0.0 t 0.4 (gap -0.0) | near: 阿努巴尔战士#20@2->paladin_prot:1071, 阿努巴尔暗影法师#19@3->paladin_prot:1071, 看守者纳尔伊#16@3->paladin_prot:1071
  195 hp 14977/17239 gap   3.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔战士#20@2->paladin_prot:1071, 看守者纳尔伊#16@3->paladin_prot:1071, 阿努巴尔暗影法师#19@3->shaman_elemental:1075
  196 hp 14977/17239 gap   3.7 moved v 0.0 t 0.0 (gap -0.0) | near: 看守者纳尔伊#16@2->paladin_prot:1071, 阿努巴尔战士#20@2->paladin_prot:1071, 阿努巴尔暗影法师#19@3->paladin_prot:1071
  197 hp 14977/17239 gap   3.7 moved v 0.0 t 0.0 (gap -0.0) | near: 看守者纳尔伊#16@2->paladin_prot:1071, 阿努巴尔暗影法师#19@2->paladin_prot:1071, 阿努巴尔战士#20@2->paladin_prot:1071 | tank did: tank assist
  198 hp 14977/17239 gap   3.7 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔暗影法师#19@2->paladin_prot:1071, 看守者纳尔伊#16@2->paladin_prot:1071, 阿努巴尔战士#20@2->paladin_prot:1071
  199 hp 14977/17239 gap   2.3 moved v 0.0 t 1.4 (gap -1.4) | near: 阿努巴尔暗影法师#19@2->paladin_prot:1071, 看守者纳尔伊#16@2->paladin_prot:1071, 阿努巴尔战士#20@2->paladin_prot:1071
  200 hp 14977/17239 gap   2.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔暗影法师#19@2->paladin_prot:1071, 看守者纳尔伊#16@2->paladin_prot:1071, 阿努巴尔战士#20@3->paladin_prot:1071
  201 hp 14977/17239 gap   2.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔暗影法师#19@2->paladin_prot:1071, 看守者纳尔伊#16@2->paladin_prot:1071, 阿努巴尔战士#20@4->paladin_prot:1071
  202 hp 14977/17239 gap   2.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔暗影法师#19@2->paladin_prot:1071, 看守者纳尔伊#16@2->paladin_prot:1071, 阿努巴尔战士#20@4->paladin_prot:1071
  203 hp 14977/17239 gap   2.3 moved v 0.0 t 0.0 (gap -0.0) | near: 阿努巴尔暗影法师#19@2->paladin_prot:1071, 看守者纳尔伊#16@2->paladin_prot:1071, 阿努巴尔战士#20@4->paladin_prot:1071 | tank did: tank assist
  204 hp 14977/17239 gap   3.0 moved v 0.0 t 0.8 (gap +0.7) | near: 阿努巴尔暗影法师#19@2->paladin_prot:1071, 看守者纳尔伊#16@2->shaman_elemental:1075, 阿努巴尔战士#20@2->shaman_elemental:1075
  205 hp 14977/17239 gap   1.8 moved v 0.0 t 1.4 (gap -1.2) | near: 阿努巴尔暗影法师#19@2->shaman_elemental:1075, 看守者纳尔伊#16@2->shaman_elemental:1075, 阿努巴尔战士#20@2->shaman_elemental:1075
      205.3 hit   5772 看守者纳尔伊#16 melee TARGETED
      205.3 hit   3472 阿努巴尔战士#20 melee TARGETED
  206 hp  5733/17239 gap   1.0 moved v 0.0 t 1.4 (gap -0.7) | near: 阿努巴尔暗影法师#19@2->shaman_elemental:1075, 看守者纳尔伊#16@2->shaman_elemental:1075, 阿努巴尔战士#20@2->shaman_elemental:1075
  207 hp  5733/17239 gap   1.5 moved v 0.0 t 0.6 (gap +0.5) | near: 阿努巴尔暗影法师#19@2->shaman_elemental:1075, 阿努巴尔战士#20@2->shaman_elemental:1075, 裹体之网#258@8->0
      207.7 hit   4637 阿努巴尔暗影法师#19 Shadow Bolt TARGETED
      207.7 hit   5444 阿努巴尔战士#20 Strike TARGETED
   damage in window: TARGETED 看守者纳尔伊 melee 5772 (30%); TARGETED 阿努巴尔战士 Strike 5444 (28%); TARGETED 阿努巴尔暗影法师 Shadow Bolt 4637 (24%); TARGETED 阿努巴尔战士 melee 3472 (18%)
   gap 4.9 yd at 192 s -> 1.5 at death; closed by the victim +0.0 yd, by the tank +3.4 yd
```

