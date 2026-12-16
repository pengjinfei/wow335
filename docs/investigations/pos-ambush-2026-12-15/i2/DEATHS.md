# 死亡表：docs/investigations/pos-ambush-2026-12-15/i2

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | i2/realm5 | 384 s (6:24) | shaman_elemental:1135 | pack 194 6xSkeletal Slave, 1xDeathwhisper Necrolyte; the Necrolyte patrols (path 2022730) from (610.9,99.5) past the ghoul pack to (622.8,183.7): pulled first, at the south end, from node 193 (35 yd from the ghouls) (18 yd) | damage in window: CAST 亡语者暗影法师 Shadow Bolt 17983 (70%); TARGETED 饥饿的食尸鬼 melee 4835 (19%); TARGETED 亡语者拷问者 melee 2550 (10%); SPLASH 亡语者拷问者 Black Brand 148 (1%)<br>gap 16.1 yd at 371 s -> 4.0 at death; closed by the victim +0.0 yd, by the tank +12.2 yd | replay/i2-realm5.html#t=381 (数据目录截图 `replay/i2-realm5-381.png`) | 实际为 196。拉怪时解除集合，萨满跟出 16 码，坦回跑，379.208 萨满威胁已超过坦，第三箭锁定后嘲讽来不及 | PLAN J，队友留在 177，坦在 196 出手点接怪 |

## 逐次倒推

### 1. i2/realm5 384 s (6:24) shaman_elemental:1135

```
== shaman_elemental:1135 died at 384.2 s; tank paladin_prot:1131; window 369.2-384.2 s
  369 hp 17239/17239 gap   2.8
  370 hp 17239/17239 gap  10.8 moved v 0.0 t 8.0 (gap +8.0) | tank did: set facing
  371 hp 17239/17239 gap  16.1 moved v 0.0 t 5.3 (gap +5.3)
  372 hp 17239/17239 gap  16.1 moved v 0.0 t 0.0 (gap -0.0) | near: 饥饿的食尸鬼#168@6->paladin_prot:1131
  373 hp 17239/17239 gap  16.1 moved v 0.0 t 0.0 (gap -0.0) | near: 饥饿的食尸鬼#168@2->paladin_prot:1131, 亡语者拷问者#201@6->paladin_prot:1131, 饥饿的食尸鬼#204@9->paladin_prot:1131, 亡语者暗影法师#141@10->paladin_prot:1131
  374 hp 17239/17239 gap  16.1 moved v 0.0 t 0.0 (gap -0.0) | near: 亡语者拷问者#201@2->paladin_prot:1131, 饥饿的食尸鬼#204@6->paladin_prot:1131, 饥饿的食尸鬼#168@8->paladin_prot:1131, 亡语者暗影法师#141@10->paladin_prot:1131
      374.8 hit   3194 饥饿的食尸鬼#168 melee TARGETED
  375 hp 14045/17239 gap  16.1 moved v 0.0 t 0.0 (gap -0.0) | near: 亡语者拷问者#201@1->paladin_prot:1131, 饥饿的食尸鬼#204@3->paladin_prot:1131, 饥饿的食尸鬼#168@4->shaman_elemental:1135, 亡语者暗影法师#141@10->paladin_prot:1131 | tank did: tank assist
      375.3 hit   2550 亡语者拷问者#201 melee TARGETED
      375.3 hit   1641 饥饿的食尸鬼#204 melee TARGETED
  376 hp 14576/17239 gap  15.9 moved v 0.0 t 0.2 (gap -0.2) | near: 饥饿的食尸鬼#204@3->paladin_prot:1131, 饥饿的食尸鬼#168@4->paladin_prot:1131, 亡语者拷问者#201@4->paladin_prot:1131, 亡语者暗影法师#141@9->paladin_prot:1131 | tank did: tank assist
  377 hp 14576/17239 gap  11.4 moved v 0.0 t 4.5 (gap -4.5) | near: 饥饿的食尸鬼#204@3->paladin_prot:1131, 饥饿的食尸鬼#168@4->paladin_prot:1131, 亡语者暗影法师#141@6->paladin_prot:1131, 亡语者拷问者#201@8->paladin_prot:1131
      377.2 hit    148 亡语者拷问者#201 Black Brand SPLASH(on paladin_prot:1131)
  378 hp 17239/17239 gap  11.4 moved v 0.0 t 0.0 (gap -0.0) | near: 饥饿的食尸鬼#204@3->paladin_prot:1131, 饥饿的食尸鬼#168@4->paladin_prot:1131, 亡语者暗影法师#141@6->paladin_prot:1131, 亡语者拷问者#201@8->paladin_prot:1131 | tank did: judgement of wisdom
  379 hp 17239/17239 gap  11.4 moved v 0.0 t 0.0 (gap -0.0) | near: 饥饿的食尸鬼#204@3->paladin_prot:1131, 饥饿的食尸鬼#168@4->paladin_prot:1131, 亡语者暗影法师#141@6->paladin_prot:1131, 亡语者拷问者#201@8->paladin_prot:1131
  380 hp 17239/17239 gap   4.9 moved v 0.0 t 6.6 (gap -6.5) | near: 饥饿的食尸鬼#204@3->paladin_prot:1131, 饥饿的食尸鬼#168@4->paladin_prot:1131, 亡语者暗影法师#141@4->shaman_elemental:1135, 亡语者拷问者#201@8->paladin_prot:1131
  381 hp 17239/17239 gap   0.9 moved v 0.0 t 4.6 (gap -4.1) | near: 亡语者拷问者#201@2->paladin_prot:1131, 亡语者暗影法师#141@3->shaman_elemental:1135, 饥饿的食尸鬼#204@3->paladin_prot:1131, 饥饿的食尸鬼#168@4->paladin_prot:1131
  382 hp 17239/17239 gap   0.9 moved v 0.0 t 0.0 (gap -0.0) | near: 饥饿的食尸鬼#204@2->paladin_prot:1131, 亡语者拷问者#201@2->paladin_prot:1131, 饥饿的食尸鬼#168@3->paladin_prot:1131, 亡语者暗影法师#141@3->shaman_elemental:1135 | tank did: tank face
  383 hp 17239/17239 gap   4.0 moved v 0.0 t 3.8 (gap +3.1) | near: 亡语者拷问者#201@1->paladin_prot:1131, 饥饿的食尸鬼#168@1->paladin_prot:1131, 饥饿的食尸鬼#204@2->paladin_prot:1131, 亡语者暗影法师#141@3->paladin_prot:1131 | tank did: tank assist
  384 hp 17239/17239 gap   4.0 moved v 0.0 t 0.0 (gap +0.0) | near: 亡语者拷问者#201@1->paladin_prot:1131, 饥饿的食尸鬼#168@2->paladin_prot:1131, 饥饿的食尸鬼#204@3->paladin_prot:1131, 亡语者暗影法师#141@3->paladin_prot:1131
      384.2 hit  17983 亡语者暗影法师#141 Shadow Bolt CAST(on him; meleeing paladin_prot:1131)
   damage in window: CAST 亡语者暗影法师 Shadow Bolt 17983 (70%); TARGETED 饥饿的食尸鬼 melee 4835 (19%); TARGETED 亡语者拷问者 melee 2550 (10%); SPLASH 亡语者拷问者 Black Brand 148 (1%)
   gap 16.1 yd at 371 s -> 4.0 at death; closed by the victim +0.0 yd, by the tank +12.2 yd
```
