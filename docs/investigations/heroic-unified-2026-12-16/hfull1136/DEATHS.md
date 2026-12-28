# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/hfull1136

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | hfull1136/realm5 | 143 s (2:23) | mage_fire:1159 | gossip 57 herald: the Grand Champions (4 yd) | damage in window: CAST 鲁诺克·蛮鬃 Charge 8500 (50%); CAST 碎颅者莫克拉 Charge 8500 (50%)<br>gap 19.2 yd at 135 s -> 16.1 at death; closed by the victim +3.1 yd, by the tank +0.0 yd | replay/hfull1136-realm5.html#t=140 ([截图](replay/hfull1136-realm5-140.png)) | 骑战：防护被冲锋打掉后坐骑阵亡，落马即被践踏昏迷 15 秒，7 秒后第二次冲锋 8500 | 不修，记账 H5-44：落马后昏迷中没有可用动作 |

## 逐次倒推

### 1. hfull1136/realm5 143 s (2:23) mage_fire:1159

```
== mage_fire:1159 died at 143.5 s; tank paladin_prot:1156; window 128.5-143.5 s
  128 hp 16163/16163 gap   9.3 | near: 鲁诺克·蛮鬃#103@7->13 | tank did: toc mounted
  129 hp 16163/16163 gap  15.0 moved v13.9 t 0.0 (gap +5.8) | near: 鲁诺克·蛮鬃#103@8->13, 碎颅者莫克拉#95@8->13 | tank did: toc mounted
  130 hp 16163/16163 gap  17.7 moved v 2.9 t 0.0 (gap +2.7) | near: 鲁诺克·蛮鬃#103@6->13 | tank did: toc mounted
  131 hp 16163/16163 gap   7.2 moved v11.3 t 0.0 (gap -10.5) | near: 鲁诺克·蛮鬃#103@3->19, 埃蕾希·晨歌#99@6->0, 碎颅者莫克拉#95@9->13 | tank did: toc mounted
  132 hp 16163/16163 gap   6.9 moved v14.1 t 0.0 (gap -0.4) | tank did: toc mounted
  133 hp 16163/16163 gap  11.5 moved v 5.9 t 0.0 (gap +4.7) | tank did: toc mounted
  134 hp 16163/16163 gap   9.5 moved v 2.1 t 0.0 (gap -2.1) | near: 碎颅者莫克拉#95@2->19, 鲁诺克·蛮鬃#103@6->13 | tank did: toc mounted
  135 hp 16163/16163 gap  19.2 moved v11.7 t 0.0 (gap +9.7) | near: 碎颅者莫克拉#95@4->19 | tank did: toc mounted
  136 hp 16163/16163 gap  17.3 moved v 4.0 t 0.0 (gap -1.9) | near: 碎颅者莫克拉#95@4->23, 鲁诺克·蛮鬃#103@5->13 | tank did: toc mounted
      136.1 hit   8500 鲁诺克·蛮鬃#103 Charge CAST(on him; meleeing 13)
  137 hp  7663/16163 gap  16.1 moved v 1.4 t 0.0 (gap -1.2) | near: 鲁诺克·蛮鬃#103@3->mage_fire:1159 | tank did: toc mounted
  138 hp  7663/16163 gap  16.1 moved v 0.0 t 0.0 (gap -0.0) | near: 鲁诺克·蛮鬃#103@4->23 | tank did: toc mounted
  139 hp  7663/16163 gap  16.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: toc mounted
  140 hp  7663/16163 gap  16.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: toc mounted
  141 hp  7663/16163 gap  16.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: toc mounted
  142 hp  7663/16163 gap  16.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: toc mounted
  143 hp  7663/16163 gap  16.1 moved v 0.0 t 0.0 (gap -0.0)
      143.5 hit   8500 碎颅者莫克拉#95 Charge CAST(on him; meleeing 22)
   damage in window: CAST 鲁诺克·蛮鬃 Charge 8500 (50%); CAST 碎颅者莫克拉 Charge 8500 (50%)
   gap 19.2 yd at 135 s -> 16.1 at death; closed by the victim +3.1 yd, by the tank +0.0 yd
```

