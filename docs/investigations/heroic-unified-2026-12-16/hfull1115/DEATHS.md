# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/hfull1115

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | hfull1115/realm1 | 1807 s (30:07) | rogue_assassination:1073 | boss 1346 1xKing Ymiron (8 yd) | damage in window: SPLASH 伊米隆国王 Bane 15254 (79%); SPLASH 伊米隆国王 Spirit Burst 4082 (21%)<br>gap 8.6 yd at 1806 s -> 7.9 at death; closed by the victim +0.7 yd, by the tank +0.0 yd | replay/hfull1115-realm1.html#t=1804 ([截图](replay/hfull1115-realm1-1804.png)) | 伊米隆从魂船跑回坦克时读灾祸，盗贼一直等在坦克身后的墙边（离坦克 4.3 码）。他 1806.8 秒退到离首领 10.5 码，首领继续跑近，退路五个方向里四个走不通、一个被上一次移动占着，1807.7 秒又只剩 8.4 码（要 11 码外）。这时法师先前挂的活动炸弹爆炸和点燃跳伤在 0.15 秒内触发三次反射，共 1.5 万。 | 改（第 113 轮，H5-115）：灾祸期间在反射范围内走不开时，盗贼开暗影斗篷（对法术 90% 不中）。近 33 场 58 次灾祸里，非坦克单次灾祸挨 8 千以上只有 2 次，致死 1 次。 |

## 逐次倒推

### 1. hfull1115/realm1 1807 s (30:07) rogue_assassination:1073

```
== rogue_assassination:1073 died at 1807.7 s; tank paladin_prot:1071; window 1792.7-1807.7 s
 1792 hp 18524/18524 gap   4.3
 1793 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
 1794 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
 1795 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
 1796 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
 1797 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
 1798 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
 1799 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
 1800 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
 1801 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
 1802 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
 1803 hp 18524/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0) | tank did: ymiron bane stop attack
 1804 hp 14442/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
      1804.4 hit   4082 伊米隆国王#119 Spirit Burst SPLASH(on paladin_prot:1071)
 1805 hp 14442/18524 gap   4.3 moved v 0.0 t 0.0 (gap -0.0)
 1806 hp 14442/18524 gap   8.6 moved v 5.8 t 0.0 (gap +4.3)
 1807 hp     0/16384 gap   7.9 moved v 4.8 t 0.0 (gap -0.7) | near: 伊米隆国王#119@8->paladin_prot:1071
      1807.5 hit   5202 伊米隆国王#119 Bane SPLASH(on paladin_prot:1071)
      1807.7 hit   4880 伊米隆国王#119 Bane SPLASH(on paladin_prot:1071)
      1807.7 hit   5172 伊米隆国王#119 Bane SPLASH(on paladin_prot:1071)
   damage in window: SPLASH 伊米隆国王 Bane 15254 (79%); SPLASH 伊米隆国王 Spirit Burst 4082 (21%)
   gap 8.6 yd at 1806 s -> 7.9 at death; closed by the victim +0.7 yd, by the tank +0.0 yd
```

