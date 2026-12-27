# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/hfull1095

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | hfull1095/realm2 | 947 s (15:47) | priest_disc:1117 | boss 530 6xWrathbone Siegesmith, 1xForgemaster Garfrost (25 yd) | damage in window: SPLASH 熔炉之主加弗斯特 Permafrost 32582 (100%)<br>gap 32.3 yd at 938 s -> 7.3 at death; closed by the victim -24.3 yd, by the tank +35.8 yd | replay/hfull1095-realm2.html#t=944 ([截图](replay/hfull1095-realm2-944.png)) | 首领 925 秒跳到熔炉后，牧师带 11 层永冻站着不动，涨到 22 层：“躲到岩石后”只认离首领 35 码内的藏点，最近的藏点 40 码，每次都失败。真人会先走到最近的岩石后清层，再回来 | 第 110 轮 1bdb7cc7：35 码内没有岩石时，10 层以上或中了深度冻结的人走最近的一块。和第 109 轮改动无关（失败的是选点条件） |

## 逐次倒推

### 1. hfull1095/realm2 947 s (15:47) priest_disc:1117

```
== priest_disc:1117 died at 947.5 s; tank paladin_prot:1116; window 932.5-947.5 s
  932 hp 17050/17050 gap  29.3
  933 hp 17050/17050 gap  29.3 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
      933.5 hit   4469 熔炉之主加弗斯特#45 Permafrost SPLASH(on paladin_prot:1116)
  934 hp 16021/17050 gap  29.3 moved v 0.0 t 0.0 (gap -0.0)
  935 hp 16021/17050 gap  26.6 moved v 3.4 t 0.0 (gap -2.7)
      935.5 hit      0 熔炉之主加弗斯特#45 Permafrost SPLASH(on paladin_prot:1116)
  936 hp 16021/17050 gap  22.6 moved v 6.2 t 1.8 (gap -3.8)
  937 hp 17050/17050 gap  25.9 moved v 0.0 t 6.9 (gap +3.3)
      937.5 hit   3172 熔炉之主加弗斯特#45 Permafrost SPLASH(on paladin_prot:1116)
  938 hp 17050/17050 gap  32.3 moved v 0.0 t 6.6 (gap +6.4)
  939 hp 17050/17050 gap  32.3 moved v 0.0 t 0.0 (gap -0.0)
      939.5 hit   2147 熔炉之主加弗斯特#45 Permafrost SPLASH(on paladin_prot:1116)
  940 hp 17050/17050 gap  26.9 moved v 0.0 t 5.5 (gap -5.4) | tank did: shield of righteousness
  941 hp 17050/17050 gap  19.0 moved v 0.0 t 8.1 (gap -7.9)
      941.5 hit   5363 熔炉之主加弗斯特#45 Permafrost SPLASH(on paladin_prot:1116)
  942 hp 11687/17050 gap  12.7 moved v 1.8 t 8.1 (gap -6.2)
  943 hp 11687/17050 gap  11.2 moved v 7.6 t 8.1 (gap -0.5)
      943.5 hit   5587 熔炉之主加弗斯特#45 Permafrost SPLASH(on paladin_prot:1116)
  944 hp  6100/17050 gap   6.8 moved v 4.0 t 8.1 (gap -4.2)
  945 hp  6100/17050 gap   0.7 moved v 0.0 t 6.6 (gap -6.1) | near: 熔炉之主加弗斯特#45@1->paladin_prot:1116
      945.5 hit   5810 熔炉之主加弗斯特#45 Permafrost SPLASH(on paladin_prot:1116)
  946 hp  4346/17050 gap   0.0 moved v 6.0 t 5.8 (gap +10.4) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1116
  947 hp  5768/17050 gap   7.3 moved v 7.5 t 0.8 (gap +8.4) | near: 熔炉之主加弗斯特#45@4->paladin_prot:1116 | tank did: tank face
      947.5 hit   6034 熔炉之主加弗斯特#45 Permafrost SPLASH(on paladin_prot:1116)
   damage in window: SPLASH 熔炉之主加弗斯特 Permafrost 32582 (100%)
   gap 32.3 yd at 938 s -> 7.3 at death; closed by the victim -24.3 yd, by the tank +35.8 yd
```

