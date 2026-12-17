# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/f5

8 场，2 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | f5/realm8 | 1269 s (21:09) | shaman_elemental:1130 | boss 1377 1xDevourer of Souls (46 yd) | damage in window: SPLASH 噬魂者 Wailing Souls 17618 (75%); SPLASH 灵魂之井 Well of Souls 5796 (25%)<br>gap 30.7 yd at 1266 s -> 13.0 at death; closed by the victim +21.1 yd, by the tank -3.4 yd | replay/f5-realm8.html#t=1266 ([截图](replay/f5-realm8-1266.png)) | 噬魂者 1265 秒开始引导哀嚎之魂。萨满原本和法师站在 25 码外的西北角，脚边有一口灵魂之井。1266 秒起副本专用动作 `devourer of souls` 让他朝首领走（去首领身后），三秒走了 21 码，一路穿过光束：1268.5、1269.0、1269.5 三跳哀嚎之魂 5962、5448、6208，加灵魂之井 2649、3147，1269.5 死亡。同一时刻法师向西侧横移躲开，没挨打。回放 1266、1269 两张截图已看：1269 时萨满贴在首领身前，首领正在读哀嚎之魂。真人：光束扫过来时横向让开，或早已站在首领身后；不会迎着光束穿过去。 | 不在本轮改。没有找到经过本轮改动代码的环节。证据: 把他带进光束的是灵魂洪炉专用动作，本场萨满执行 39 次，此前三场 35、40、38 次（`grep 'A:devourer of souls - OK'`）；灵魂洪炉在验收批里非坦克跌破 40% 18 次，是 16 本里最多的。属于副本层：躲光束的落点选择不看路径是否穿过光束。记入下一轮副本层清单。 |
| 2 | f5/realm8 | 1272 s (21:12) | shaman_elemental:1130 | boss 1377 1xDevourer of Souls (47 yd) | damage in window: SPLASH 噬魂者 Wailing Souls 36358 (86%); SPLASH 灵魂之井 Well of Souls 5796 (14%)<br>gap 30.7 yd at 1266 s -> 14.0 at death; closed by the victim +17.7 yd, by the tank -1.1 yd | replay/f5-realm8.html#t=1269 ([截图](replay/f5-realm8-1269.png)) | 同一次事件：萨满 1269.5 死后转生复活，人还在首领身前的光束里，1270–1272 再吃哀嚎之魂 36358，1272 第二次死亡。截图（1269）已看，同上。 | 同第 1 行，不单独处理。 |

## 逐次倒推

### 1. f5/realm8 1269 s (21:09) shaman_elemental:1130

```
== shaman_elemental:1130 died at 1269.5 s; tank paladin_prot:1126; window 1254.5-1269.5 s
 1254 hp 17239/17239 gap  25.3 | near: 灵魂之井#223@7->0
 1255 hp 17239/17239 gap  25.3 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0 | tank did: consecration
 1256 hp 17239/17239 gap  25.3 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1257 hp 17239/17239 gap  25.3 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1258 hp 17239/17239 gap  25.3 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1259 hp 17239/17239 gap  25.3 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1260 hp 17239/17239 gap  23.7 moved v 0.0 t 6.5 (gap -1.5) | near: 灵魂之井#223@7->0
 1261 hp 17239/17239 gap  26.7 moved v 0.0 t 3.0 (gap +3.0) | near: 灵魂之井#223@7->0 | tank did: devourer of souls
 1262 hp 17239/17239 gap  26.7 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1263 hp 17239/17239 gap  26.7 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1264 hp 17239/17239 gap  26.7 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1265 hp 17239/17239 gap  28.1 moved v 0.0 t 1.6 (gap +1.4) | near: 灵魂之井#223@7->0 | tank did: devourer of souls
 1266 hp 17239/17239 gap  30.7 moved v 2.1 t 7.4 (gap +2.7) | near: 灵魂之井#223@5->0
 1267 hp 14590/17239 gap  26.6 moved v 7.6 t 4.1 (gap -4.1) | near: 灵魂之井#223@3->0
      1267.1 hit   2649 灵魂之井#223 Well of Souls SPLASH(on 0)
 1268 hp 14590/17239 gap  19.0 moved v 7.6 t 0.0 (gap -7.6) | near: 噬魂者#104@8->0, 灵魂之井#228@8->0, 灵魂之井#223@10->0
      1268.5 hit   5962 噬魂者#104 Wailing Souls SPLASH(on 0)
 1269 hp  6067/17239 gap  13.0 moved v 6.0 t 0.0 (gap -6.0) | near: 噬魂者#104@2->0, 灵魂之井#228@2->0, 灵魂之井#227@8->0
      1269.0 hit   5448 噬魂者#104 Wailing Souls SPLASH(on 0)
      1269.5 hit   3147 灵魂之井#228 Well of Souls SPLASH(on 0)
      1269.5 hit   6208 噬魂者#104 Wailing Souls SPLASH(on 0)
   damage in window: SPLASH 噬魂者 Wailing Souls 17618 (75%); SPLASH 灵魂之井 Well of Souls 5796 (25%)
   gap 30.7 yd at 1266 s -> 13.0 at death; closed by the victim +21.1 yd, by the tank -3.4 yd
```

### 2. f5/realm8 1272 s (21:12) shaman_elemental:1130

```
== shaman_elemental:1130 died at 1272.0 s; tank paladin_prot:1126; window 1257.0-1272.0 s
 1257 hp 17239/17239 gap  25.3 | near: 灵魂之井#223@7->0
 1258 hp 17239/17239 gap  25.3 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1259 hp 17239/17239 gap  25.3 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1260 hp 17239/17239 gap  23.7 moved v 0.0 t 6.5 (gap -1.5) | near: 灵魂之井#223@7->0
 1261 hp 17239/17239 gap  26.7 moved v 0.0 t 3.0 (gap +3.0) | near: 灵魂之井#223@7->0 | tank did: devourer of souls
 1262 hp 17239/17239 gap  26.7 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1263 hp 17239/17239 gap  26.7 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1264 hp 17239/17239 gap  26.7 moved v 0.0 t 0.0 (gap -0.0) | near: 灵魂之井#223@7->0
 1265 hp 17239/17239 gap  28.1 moved v 0.0 t 1.6 (gap +1.4) | near: 灵魂之井#223@7->0 | tank did: devourer of souls
 1266 hp 17239/17239 gap  30.7 moved v 2.1 t 7.4 (gap +2.7) | near: 灵魂之井#223@5->0
 1267 hp 14590/17239 gap  26.6 moved v 7.6 t 4.1 (gap -4.1) | near: 灵魂之井#223@3->0
      1267.1 hit   2649 灵魂之井#223 Well of Souls SPLASH(on 0)
 1268 hp 14590/17239 gap  19.0 moved v 7.6 t 0.0 (gap -7.6) | near: 噬魂者#104@8->0, 灵魂之井#228@8->0, 灵魂之井#223@10->0
      1268.5 hit   5962 噬魂者#104 Wailing Souls SPLASH(on 0)
 1269 hp  6067/17239 gap  13.0 moved v 6.0 t 0.0 (gap -6.0) | near: 噬魂者#104@2->0, 灵魂之井#228@2->0, 灵魂之井#227@8->0
      1269.0 hit   5448 噬魂者#104 Wailing Souls SPLASH(on 0)
      1269.5 hit   3147 灵魂之井#228 Well of Souls SPLASH(on 0)
      1269.5 hit   6208 噬魂者#104 Wailing Souls SPLASH(on 0)
 1270 hp     0/14149 gap  12.3 moved v 0.7 t 0.0 (gap -0.7) | near: 噬魂者#104@1->0, 灵魂之井#228@1->0, 灵魂之井#227@8->0
 1271 hp  8386/14149 gap  11.1 moved v 0.0 t 1.9 (gap -1.3) | near: 噬魂者#104@1->0, 灵魂之井#228@1->0, 灵魂之井#227@8->0
      1271.0 hit   6892 噬魂者#104 Wailing Souls SPLASH(on 0)
      1271.5 hit      0 灵魂之井#228 Well of Souls SPLASH(on 0)
      1271.5 hit   5152 噬魂者#104 Wailing Souls SPLASH(on 0)
 1272 hp     0/14149 gap  14.0 moved v 4.1 t 1.4 (gap +3.0) | near: 噬魂者#104@5->0, 灵魂之井#228@5->0
      1272.0 hit   6696 噬魂者#104 Wailing Souls SPLASH(on 0)
   damage in window: SPLASH 噬魂者 Wailing Souls 36358 (86%); SPLASH 灵魂之井 Well of Souls 5796 (14%)
   gap 30.7 yd at 1266 s -> 14.0 at death; closed by the victim +17.7 yd, by the tank -1.1 yd
```

