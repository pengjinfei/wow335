# 死亡表：../wow335-data/investigations/vh-run-2026-12-15/b8

6 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | b8/realm6 | 720 s (12:00) | priest_disc:1137 | summoned 90 Portal Guardian / Keepers (47 yd) | damage in window: TARGETED 30663 melee 8557 (35%); TARGETED 30918 melee 7642 (31%); TARGETED 30961 melee 4200 (17%); SPLASH 30893 Arcane Volley 4115 (17%)<br>gap 25.0 yd at 717 s -> 8.1 at death; closed by the victim +17.3 yd, by the tank -0.4 yd | replay/b8-realm6.html#t=717 | 牧师已退到 25 码，全队最低血量约 71% 时又靠近队友治疗，增援四击 20399 | P13 暂缓增援前不紧急的治疗接近动作，保留直接施法与紧急接近 |

## 逐次倒推

### 1. b8/realm6 720 s (12:00) priest_disc:1137

```
== priest_disc:1137 died at 720.6 s; tank paladin_prot:1136; window 705.6-720.6 s
  705 hp 12488/17050 gap  13.6
  706 hp 12488/17050 gap  16.2 moved v 2.6 t 0.0 (gap +2.6)
  707 hp 12488/17050 gap  16.2 moved v 0.0 t 0.0 (gap -0.0)
  708 hp 13869/17050 gap  16.2 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
  709 hp 13869/17050 gap  16.2 moved v 0.0 t 0.0 (gap -0.0)
  710 hp 13869/17050 gap  16.2 moved v 0.0 t 0.0 (gap -0.0)
      710.6 hit   4115 30893#150 Arcane Volley SPLASH(on paladin_prot:1136)
  711 hp 14283/17050 gap  16.2 moved v 0.0 t 0.0 (gap -0.0)
  712 hp 14283/17050 gap  16.2 moved v 0.0 t 0.0 (gap -0.0)
  713 hp 14283/17050 gap  16.2 moved v 0.0 t 0.0 (gap -0.0) | tank did: hammer of the righteous
  714 hp 15664/17050 gap  16.2 moved v 0.0 t 0.0 (gap -0.0)
  715 hp 15664/17050 gap  16.2 moved v 0.0 t 0.0 (gap -0.0)
  716 hp 15664/17050 gap  21.9 moved v 5.8 t 0.0 (gap +5.8)
  717 hp 17045/17050 gap  25.0 moved v 3.1 t 0.0 (gap +3.1)
  718 hp 17045/17050 gap  18.1 moved v 7.5 t 0.4 (gap -6.9)
  719 hp 17045/17050 gap  10.9 moved v 7.6 t 0.0 (gap -7.2)
  720 hp 17050/17050 gap   8.1 moved v 6.4 t 0.0 (gap -2.8) | near: 30893#150@7->paladin_prot:1136
      720.6 hit   5600 30663#158 melee TARGETED
      720.6 hit   2957 30663#157 melee TARGETED
      720.6 hit   7642 30918#156 melee TARGETED
      720.6 hit   4200 30961#155 melee TARGETED
   damage in window: TARGETED 30663 melee 8557 (35%); TARGETED 30918 melee 7642 (31%); TARGETED 30961 melee 4200 (17%); SPLASH 30893 Arcane Volley 4115 (17%)
   gap 25.0 yd at 717 s -> 8.1 at death; closed by the victim +17.3 yd, by the tank -0.4 yd
```

