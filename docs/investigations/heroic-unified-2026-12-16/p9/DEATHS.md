# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/p9

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | p9/realm3 | 437 s (7:17) | rogue_assassination:1158 | boss 455 Svala (8 yd) | damage in window: ? 0 melee 27542 (70%); DOT 仪祭引导者 Shadows in the Dark 11970 (30%)<br>gap 7.9 yd at 423 s -> 7.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/p9-realm3.html#t=434 ([截图](replay/p9-realm3-434.png)) | 斯瓦拉的献祭仪式，和本轮改动无关。坦克被传上祭坛麻痹，盗贼贴着一只仪祭引导者打（回放 434 秒截图已看：盗贼在祭坛边，身上黑暗之影 32 层；牧师、法师、萨满在 28 码外的台阶上，位置和基线相同）。黑暗之影的跳伤 425 秒 4410、428 秒 7560；之后 431/434/437 秒三下 5205、9765、12572（事件流里来源没有记名，是仪式的打击还是黑暗之影随层数涨的伤害没分清），最后一下时只有 10111 血。牧师一直在加，赶不上。基线同样的形状：p8 q11 x11 共 22 场里 6 场盗贼在仪式中挨了 2–6 下（单下最高 10127，累计最高 3.9 万），没死。真人：所有输出立刻集火三只引导者，13000 血几秒打掉；不会一个人对着一只慢慢磨。 | 本轮不修，列为下一轮候选（之巅副本层）：现有规则只拦“新开打”（UPMultipliers.cpp 对没有治疗掩护或会叠第二层的目标不让新出手），拦不住已经在打的盗贼继续叠层。要用户确认方案后再改。 |

## 逐次倒推

### 1. p9/realm3 437 s (7:17) rogue_assassination:1158

```
== rogue_assassination:1158 died at 437.1 s; tank paladin_prot:1156; window 422.1-437.1 s
  422 hp 18524/18524 gap   5.4 | near: 仪祭引导者#268@4->0, Ritual Target#111@5->0, Ritual Target#269@5->0, 席瓦拉#65@5->paladin_prot:1156, 仪祭引导者#266@10->0
  423 hp 18524/18524 gap   7.9 moved v 3.4 t 0.0 (gap +2.5) | near: 仪祭引导者#268@2->0, Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
  424 hp 18524/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 仪祭引导者#268@2->0, Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
  425 hp 14114/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 仪祭引导者#268@2->0, Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
      425.1 hit   4410 仪祭引导者#268 Shadows in the Dark DOT
  426 hp 14114/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 仪祭引导者#268@2->0, Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
  427 hp 14114/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 仪祭引导者#268@2->0, Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
  428 hp  9441/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 仪祭引导者#268@2->0, Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
      428.1 hit   7560 仪祭引导者#268 Shadows in the Dark DOT
  429 hp 11235/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 仪祭引导者#268@2->0, Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
  430 hp 15366/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 仪祭引导者#268@2->0, Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
  431 hp 13125/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: 仪祭引导者#268@2->0, Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
      431.1 hit   5205 0#0 melee ?
  432 hp 17826/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
  433 hp 18524/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
  434 hp  8759/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
      434.1 hit   9765 0#0 melee ?
  435 hp  8759/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
  436 hp 10111/18524 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
  437 hp     0/16384 gap   7.9 moved v 0.0 t 0.0 (gap -0.0) | near: Ritual Target#111@8->0, Ritual Target#269@8->0, 席瓦拉#65@8->paladin_prot:1156, 仪祭引导者#266@8->0
      437.1 hit  12572 0#0 melee ?
   damage in window: ? 0 melee 27542 (70%); DOT 仪祭引导者 Shadows in the Dark 11970 (30%)
   gap 7.9 yd at 423 s -> 7.9 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

