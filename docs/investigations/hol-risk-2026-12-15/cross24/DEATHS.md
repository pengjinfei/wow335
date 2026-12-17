# 死亡表：../wow335-data/investigations/hol-risk-2026-12-15/cross24

3 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | cross24/realm2 | 1020 s (17:00) | priest_disc:1092 | pack 760 1xFrostbringer (9 yd) | damage in window: DOT 塔达拉姆王子 Embrace of the Vampyr 19200 (100%)<br>gap 51.8 yd at 1005 s -> 51.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/cross24-realm2.html#t=1017 (截图（本机 `replay/cross24-realm2-1017.png`）) | 1017 秒回放中牧师单独留在下层，四人在平台。970 至 990 秒坦牧三维距离从 11.1 增至 48.4 码。998 秒时水平 51.8、高差 15.5。王子 1004.314 秒闪现到牧师身边，主队没有跟到。 | 59513 八跳各 2400，共 19200。英雄 boss_prince_taldaram.cpp 第 56、293–302 行要求引导中受伤 40000 才强制中断，计至死亡日志正伤仅 16238。按 AK 平台集合和闪现后转火另案复查。该路无共享同步返程或重计，未改 AK。 |

## 逐次倒推

### 1. cross24/realm2 1020 s (17:00) priest_disc:1092

```
== priest_disc:1092 died at 1020.3 s; tank paladin_prot:1091; window 1005.3-1020.3 s
 1005 hp 17050/17050 gap  51.8 | near: 塔达拉姆王子#29@5->0
 1006 hp 14650/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->0
      1006.3 hit   2400 塔达拉姆王子#29 Embrace of the Vampyr DOT
 1007 hp 14650/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->0
 1008 hp 12250/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->0
      1008.3 hit   2400 塔达拉姆王子#29 Embrace of the Vampyr DOT
 1009 hp 12250/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->0
 1010 hp  9850/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->0
      1010.3 hit   2400 塔达拉姆王子#29 Embrace of the Vampyr DOT
 1011 hp  9850/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->0
 1012 hp  7450/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->paladin_prot:1091
      1012.3 hit   2400 塔达拉姆王子#29 Embrace of the Vampyr DOT
 1013 hp  7450/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->paladin_prot:1091 | tank did: add all loot
 1014 hp  5050/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->paladin_prot:1091
      1014.3 hit   2400 塔达拉姆王子#29 Embrace of the Vampyr DOT
 1015 hp  5050/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->paladin_prot:1091
 1016 hp  2650/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->paladin_prot:1091
      1016.3 hit   2400 塔达拉姆王子#29 Embrace of the Vampyr DOT
 1017 hp  2650/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->paladin_prot:1091
 1018 hp   250/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->paladin_prot:1091
      1018.3 hit   2400 塔达拉姆王子#29 Embrace of the Vampyr DOT
 1019 hp   250/17050 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->paladin_prot:1091
 1020 hp     0/13890 gap  51.8 moved v 0.0 t 0.0 (gap -0.0) | near: 塔达拉姆王子#29@5->paladin_prot:1091
      1020.3 hit   2400 塔达拉姆王子#29 Embrace of the Vampyr DOT
   damage in window: DOT 塔达拉姆王子 Embrace of the Vampyr 19200 (100%)
   gap 51.8 yd at 1005 s -> 51.8 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```
