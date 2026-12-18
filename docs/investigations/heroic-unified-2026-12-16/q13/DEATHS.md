# 死亡表：/Users/pengjinfei/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/q13

8 场，7 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | q13/realm3 | 1886 s (31:26) | priest_disc:1052 | boss 1933 1xIngvar the Plunderer (56 yd) | damage in window: SPLASH 劫掠者因格瓦尔 Smash 19940 (74%); SPLASH 劫掠者因格瓦尔 Cleave 7118 (26%)<br>gap 36.9 yd at 1875 s -> 12.7 at death; closed by the victim +20.3 yd, by the tank -18.0 yd | replay/q13-realm3.html#t=1883 ([截图](replay/q13-realm3-1883.png)) | 因格瓦尔（最后一个首领）开怪。坦克 1877 秒停下出手，牧师一直跟在后面跑，1880 秒追到坦克脚下（间距 2.2→0），首领走到坦克面前时牧师和萨满就站在坦克身上（截图：两人和坦克叠在平台西侧，首领在 8 码）。1883.5 顺劈溅到牧师 7118，牧师往外挪到 12.7 码仍在首领正面，1886.9 重击 19940 打死。第一偏离：领队停下开首领时队员不在远处停步，跟到坦克脚下，站在首领正面。真人的治疗和远程开怪前就停在 20 码外、不站正面。 | 不是本轮改动造成：首领开怪不经过控制闸门（本轮只改 `CcGateOpen`）。同一形状是老问题：存档 56 场城堡里 21 场开怪 12 秒内顺劈（42724）溅到非坦克 4.5k–13k，这是第一次接上重击。列为下一轮候选（共享层：领队停下开怪时队员的停步距离，即 fix13/PLAN.md D 节“全队站在坦克打怪的点上”），要用户确认。 |
| 2 | q13/realm3 | 1960 s (32:40) | mage_fire:1054 | pack 1729 1xEnslaved Proto-Drake (72 yd) | damage in window: SPLASH 劫掠者因格瓦尔 Dreadful Roar 7965 (55%); SPLASH 劫掠者因格瓦尔 Dark Smash 6414 (45%)<br>gap 17.9 yd at 1952 s -> 12.5 at death; closed by the victim +0.0 yd, by the tank +5.4 yd | replay/q13-realm3.html#t=1957 ([截图](replay/q13-realm3-1957.png)) | 团灭的后续：牧师 1886.9 死后没有治疗，法师 1961 秒被黑暗重击和恐怖咆哮打死。截图没有单独看。 | 同第 1 行。 |
| 3 | q13/realm3 | 1963 s (32:43) | paladin_prot:1051 | boss 1933 1xIngvar the Plunderer (72 yd) | damage in window: TARGETED 劫掠者因格瓦尔 Woe Strike 11088 (61%); TARGETED 劫掠者因格瓦尔 Dreadful Roar 4499 (25%); TARGETED 劫掠者因格瓦尔 Dark Smash 2264 (12%); TARGETED 劫掠者因格瓦尔 melee 428 (2%)<br>gap 0.0 yd at 1948 s -> 0.0 at death; closed by the victim -9.5 yd, by the tank -9.5 yd | replay/q13-realm3.html#t=1960 ([截图](replay/q13-realm3-1960.png)) | 团灭的后续：坦克 1963 秒，没有治疗。截图没有单独看。 | 同第 1 行。 |
| 4 | q13/realm3 | 1971 s (32:51) | shaman_elemental:1055 | boss 1933 1xIngvar the Plunderer (52 yd) | damage in window: SPLASH Ingvar Throw Dummy Shadow Axe 10160 (37%); SPLASH 劫掠者因格瓦尔 Dreadful Roar 8229 (30%); TARGETED 劫掠者因格瓦尔 melee 3344 (12%); SPLASH 劫掠者因格瓦尔 Dark Smash 3014 (11%); TARGETED 劫掠者因格瓦尔 Dark Smash 2779 (10%)<br>gap 41.4 yd at 1968 s -> 41.4 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/q13-realm3.html#t=1968 ([截图](replay/q13-realm3-1968.png)) | 团灭的后续：萨满 1971 秒。截图没有单独看。 | 同第 1 行。 |
| 5 | q13/realm3 | 1973 s (32:53) | shaman_elemental:1055 | boss 1933 1xIngvar the Plunderer (52 yd) | damage in window: SPLASH Ingvar Throw Dummy Shadow Axe 14142 (45%); SPLASH 劫掠者因格瓦尔 Dreadful Roar 8229 (26%); TARGETED 劫掠者因格瓦尔 melee 3344 (11%); SPLASH 劫掠者因格瓦尔 Dark Smash 3014 (10%); TARGETED 劫掠者因格瓦尔 Dark Smash 2779 (9%)<br>gap 41.4 yd at 1968 s -> 41.4 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/q13-realm3.html#t=1970 ([截图](replay/q13-realm3-1970.png)) | 同一次：萨满转生复活后 2 秒内第二条死亡事件。 | 同第 1 行。 |
| 6 | q13/realm3 | 1980 s (33:00) | rogue_assassination:1053 | boss 1933 1xIngvar the Plunderer (55 yd) | damage in window: TARGETED 劫掠者因格瓦尔 melee 14108 (60%); TARGETED 劫掠者因格瓦尔 Dreadful Roar 3474 (15%); SPLASH 劫掠者因格瓦尔 Dark Smash 3394 (15%); SPLASH Ingvar Throw Dummy Shadow Axe 2366 (10%)<br>gap 29.4 yd at 1978 s -> 27.0 at death; closed by the victim +2.4 yd, by the tank +0.0 yd | replay/q13-realm3.html#t=1977 ([截图](replay/q13-realm3-1977.png)) | 团灭的后续：盗贼 1980 秒。截图没有单独看。 | 同第 1 行。 |
| 7 | q13/realm5 | 791 s (13:11) | mage_fire:1149 | pack 678 1xDrakkari Earthshaker (3 yd) | damage in window: TARGETED 达卡莱长枪手 melee 15646 (68%); TARGETED 达卡莱织火者 melee 5198 (23%); DOT 达卡莱织火者 Flame Shock 2177 (9%)<br>gap 36.1 yd at 778 s -> 2.1 at death; closed by the victim +38.8 yd, by the tank -4.7 yd | replay/q13-realm5.html#t=788 ([截图](replay/q13-realm5-788.png)) | 古达克路线第 24 组（两个长枪手、织火者、猎神者）。领队停在 20 码外做控制标记，全队贴在坦克身边（法师离坦克 2.1 码，截图）。785.6 法师的变形落在猎神者身上；786.2 坦克选中织火者、787 开始拉怪；787.5 法师对坦克选中的织火者打了灼烧，这时坦克的拉怪还没出手，织火者和两个长枪手 787.5–787.6 全部以法师为第一目标；坦克到 790.2 仍是脱战状态，法师 789.9–791.9 两秒内被近战打死，人就在坦克身边 2 码。第一偏离：变形出手后已在战斗里的法师，在坦克打中之前就打了坦克选中的目标。真人等坦克拉住再打。 | 和本轮改动的关系：这一次闸门正是走本轮新分支开的（日志 `cc gate open: cc_ready icons=1 held=1 waited=5897ms unreachable=1`，妖术够不着所以不等它）。开闸之后的顺序（坦克选目标、拉怪、输出跟打）和旧代码超时开闸后是同一段代码，本轮只让它早发生，所以判为不是本轮造成；但这个判断是按代码推的，没有对照批次。不在本轮改。列为下一轮候选（共享层：控制施法者进战斗后绕过了拉怪禁火；坦克接手慢），要用户确认；先数“坦克打中前输出先打了坦克目标”的次数。 |

## 逐次倒推

### 1. q13/realm3 1886 s (31:26) priest_disc:1052

```
== priest_disc:1052 died at 1886.9 s; tank paladin_prot:1051; window 1871.9-1886.9 s
 1871 hp 17050/17050 gap  33.4 | tank did: dungeon run advance
 1872 hp 17050/17050 gap  35.6 moved v 7.6 t 9.8 (gap +2.2)
 1873 hp 17050/17050 gap  35.2 moved v 7.6 t 7.1 (gap -0.5) | tank did: dungeon run advance
 1874 hp 17050/17050 gap  35.9 moved v 7.6 t 8.3 (gap +0.7)
 1875 hp 17050/17050 gap  36.9 moved v 7.6 t 8.6 (gap +1.0) | tank did: dungeon run advance
 1876 hp 17050/17050 gap  36.1 moved v 7.6 t 6.8 (gap -0.8) | tank did: drop target
 1877 hp 17050/17050 gap  33.8 moved v 7.6 t 5.2 (gap -2.4) | tank did: pull start
 1878 hp 17050/17050 gap  26.2 moved v 7.6 t 0.0 (gap -7.6) | tank did: pull action
 1879 hp 17050/17050 gap  17.5 moved v 7.6 t 1.1 (gap -8.6)
 1880 hp 17050/17050 gap   2.2 moved v 7.4 t 8.1 (gap -15.5)
 1881 hp 17050/17050 gap   1.5 moved v 7.6 t 8.1 (gap +11.3)
 1882 hp 17050/17050 gap   0.0 moved v 5.0 t 6.5 (gap +8.4)
 1883 hp 17050/17050 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@8->paladin_prot:1051 | tank did: tank face
      1883.5 hit   7118 劫掠者因格瓦尔#60 Cleave SPLASH(on paladin_prot:1051)
 1884 hp 11128/17050 gap   5.0 moved v 2.3 t 2.7 (gap +5.0) | near: 劫掠者因格瓦尔#60@7->paladin_prot:1051
 1885 hp 11128/17050 gap  12.7 moved v 2.7 t 5.1 (gap +7.7) | near: 劫掠者因格瓦尔#60@9->paladin_prot:1051
 1886 hp 11128/17050 gap  12.7 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@9->paladin_prot:1051
      1886.9 hit  19940 劫掠者因格瓦尔#60 Smash SPLASH(on paladin_prot:1051)
   damage in window: SPLASH 劫掠者因格瓦尔 Smash 19940 (74%); SPLASH 劫掠者因格瓦尔 Cleave 7118 (26%)
   gap 36.9 yd at 1875 s -> 12.7 at death; closed by the victim +20.3 yd, by the tank -18.0 yd
```

### 2. q13/realm3 1960 s (32:40) mage_fire:1054

```
== mage_fire:1054 died at 1961.0 s; tank paladin_prot:1051; window 1946.0-1961.0 s
 1945 hp  8900/16473 gap  16.4
 1946 hp  8900/16473 gap  16.0 moved v 0.0 t 1.7 (gap -0.4)
 1947 hp  8900/16473 gap  15.8 moved v 0.0 t 4.0 (gap -0.2)
 1948 hp  8900/16473 gap  15.8 moved v 0.0 t 0.0 (gap -0.0)
      1948.9 hit   4781 劫掠者因格瓦尔#60 Dark Smash SPLASH(on paladin_prot:1051)
 1949 hp  4119/16473 gap  15.8 moved v 0.0 t 0.0 (gap -0.0)
 1950 hp  4119/16473 gap  15.8 moved v 0.0 t 0.0 (gap -0.0)
 1951 hp  4119/16473 gap  15.8 moved v 0.0 t 0.0 (gap -0.0)
 1952 hp  4119/16473 gap  17.9 moved v 0.0 t 4.0 (gap +2.1)
 1953 hp  4119/16473 gap  17.9 moved v 0.0 t 0.0 (gap -0.0)
 1954 hp  4119/16473 gap  17.9 moved v 0.0 t 0.0 (gap -0.0)
 1955 hp  4119/16473 gap  17.9 moved v 0.0 t 0.0 (gap -0.0)
 1956 hp  4119/16473 gap  17.4 moved v 0.0 t 0.4 (gap -0.4)
 1957 hp  4119/16473 gap  12.5 moved v 0.0 t 5.1 (gap -5.0)
 1958 hp  4119/16473 gap  12.5 moved v 0.0 t 0.0 (gap -0.0)
      1959.0 hit   1633 劫掠者因格瓦尔#60 Dark Smash SPLASH(on paladin_prot:1051)
 1959 hp  2486/16473 gap  12.5 moved v 0.0 t 0.0 (gap -0.0)
 1960 hp  2486/16473 gap  12.5 moved v 0.0 t 0.0 (gap -0.0)
      1961.0 hit   7965 劫掠者因格瓦尔#60 Dreadful Roar SPLASH(on paladin_prot:1051)
   damage in window: SPLASH 劫掠者因格瓦尔 Dreadful Roar 7965 (55%); SPLASH 劫掠者因格瓦尔 Dark Smash 6414 (45%)
   gap 17.9 yd at 1952 s -> 12.5 at death; closed by the victim +0.0 yd, by the tank +5.4 yd
```

### 3. q13/realm3 1963 s (32:43) paladin_prot:1051

```
== paladin_prot:1051 died at 1963.4 s; tank paladin_prot:1051; window 1948.4-1963.4 s
 1948 hp   830/28894 gap   0.0 | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
      1948.9 hit      0 劫掠者因格瓦尔#60 Dark Smash TARGETED
 1949 hp 10018/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
 1950 hp 10018/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
 1951 hp 10018/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
 1952 hp 10018/28894 gap   0.0 moved v 4.0 t 4.0 (gap +8.0) | near: 劫掠者因格瓦尔#60@2->paladin_prot:1051
 1953 hp 10018/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@2->paladin_prot:1051
      1953.7 hit   4083 劫掠者因格瓦尔#60 Woe Strike TARGETED
 1954 hp  5935/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@2->paladin_prot:1051
 1955 hp  5935/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@2->paladin_prot:1051
      1955.3 hit    428 劫掠者因格瓦尔#60 melee TARGETED
      1955.3 hit   1476 劫掠者因格瓦尔#60 Woe Strike TARGETED
      1955.6 hit    993 劫掠者因格瓦尔#60 Woe Strike TARGETED
      1955.6 hit   1136 劫掠者因格瓦尔#60 Woe Strike TARGETED
 1956 hp  1902/28894 gap   0.0 moved v 0.4 t 0.4 (gap +0.9) | near: 劫掠者因格瓦尔#60@2->paladin_prot:1051
 1957 hp  8625/28894 gap   0.0 moved v 5.1 t 5.1 (gap +10.1) | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
 1958 hp  8625/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
      1959.0 hit   2264 劫掠者因格瓦尔#60 Dark Smash TARGETED
 1959 hp  6361/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
 1960 hp  6361/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
      1961.0 hit   4499 劫掠者因格瓦尔#60 Dreadful Roar TARGETED
 1961 hp  1862/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
 1962 hp  1862/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
 1963 hp  1862/28894 gap   0.0 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->paladin_prot:1051
      1963.4 hit   3400 劫掠者因格瓦尔#60 Woe Strike TARGETED
   damage in window: TARGETED 劫掠者因格瓦尔 Woe Strike 11088 (61%); TARGETED 劫掠者因格瓦尔 Dreadful Roar 4499 (25%); TARGETED 劫掠者因格瓦尔 Dark Smash 2264 (12%); TARGETED 劫掠者因格瓦尔 melee 428 (2%)
   gap 0.0 yd at 1948 s -> 0.0 at death; closed by the victim -9.5 yd, by the tank -9.5 yd
```

### 4. q13/realm3 1971 s (32:51) shaman_elemental:1055

```
== shaman_elemental:1055 died at 1971.8 s; tank paladin_prot:1051; window 1956.8-1971.8 s
 1956 hp 17239/17239 gap  31.2
 1957 hp 17239/17239 gap  32.1 moved v 0.0 t 5.1 (gap +0.9)
 1958 hp 17239/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
      1959.0 hit   3014 劫掠者因格瓦尔#60 Dark Smash SPLASH(on paladin_prot:1051)
 1959 hp 14225/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1960 hp 14225/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
      1961.0 hit   8229 劫掠者因格瓦尔#60 Dreadful Roar SPLASH(on paladin_prot:1051)
 1961 hp  5996/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1962 hp  5996/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1963 hp  5996/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1964 hp  5996/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1965 hp  5996/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1966 hp  2652/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->shaman_elemental:1055
      1966.1 hit   3344 劫掠者因格瓦尔#60 melee TARGETED
 1967 hp  9243/17239 gap  34.4 moved v 2.3 t 0.0 (gap +2.3) | near: 劫掠者因格瓦尔#60@6->shaman_elemental:1055
 1968 hp  9243/17239 gap  41.4 moved v 7.1 t 0.0 (gap +7.1)
 1969 hp  9243/17239 gap  41.4 moved v 0.0 t 0.0 (gap -0.0)
      1969.8 hit   2779 劫掠者因格瓦尔#60 Dark Smash TARGETED
 1970 hp  6464/17239 gap  41.4 moved v 0.0 t 0.0 (gap -0.0) | near: Ingvar Throw Dummy#397@0->0
      1970.8 hit   4992 Ingvar Throw Dummy#397 Shadow Axe SPLASH(on 0)
 1971 hp  1472/17239 gap  41.4 moved v 0.0 t 0.0 (gap -0.0) | near: Ingvar Throw Dummy#397@0->0, 劫掠者因格瓦尔#60@6->shaman_elemental:1055
      1971.8 hit   5168 Ingvar Throw Dummy#397 Shadow Axe SPLASH(on 0)
   damage in window: SPLASH Ingvar Throw Dummy Shadow Axe 10160 (37%); SPLASH 劫掠者因格瓦尔 Dreadful Roar 8229 (30%); TARGETED 劫掠者因格瓦尔 melee 3344 (12%); SPLASH 劫掠者因格瓦尔 Dark Smash 3014 (11%); TARGETED 劫掠者因格瓦尔 Dark Smash 2779 (10%)
   gap 41.4 yd at 1968 s -> 41.4 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 5. q13/realm3 1973 s (32:53) shaman_elemental:1055

```
== shaman_elemental:1055 died at 1973.8 s; tank paladin_prot:1051; window 1958.8-1973.8 s
 1958 hp 17239/17239 gap  32.1
      1959.0 hit   3014 劫掠者因格瓦尔#60 Dark Smash SPLASH(on paladin_prot:1051)
 1959 hp 14225/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1960 hp 14225/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
      1961.0 hit   8229 劫掠者因格瓦尔#60 Dreadful Roar SPLASH(on paladin_prot:1051)
 1961 hp  5996/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1962 hp  5996/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1963 hp  5996/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1964 hp  5996/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1965 hp  5996/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0)
 1966 hp  2652/17239 gap  32.1 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->shaman_elemental:1055
      1966.1 hit   3344 劫掠者因格瓦尔#60 melee TARGETED
 1967 hp  9243/17239 gap  34.4 moved v 2.3 t 0.0 (gap +2.3) | near: 劫掠者因格瓦尔#60@6->shaman_elemental:1055
 1968 hp  9243/17239 gap  41.4 moved v 7.1 t 0.0 (gap +7.1)
 1969 hp  9243/17239 gap  41.4 moved v 0.0 t 0.0 (gap -0.0)
      1969.8 hit   2779 劫掠者因格瓦尔#60 Dark Smash TARGETED
 1970 hp  6464/17239 gap  41.4 moved v 0.0 t 0.0 (gap -0.0) | near: Ingvar Throw Dummy#397@0->0
      1970.8 hit   4992 Ingvar Throw Dummy#397 Shadow Axe SPLASH(on 0)
 1971 hp  1472/17239 gap  41.4 moved v 0.0 t 0.0 (gap -0.0) | near: Ingvar Throw Dummy#397@0->0, 劫掠者因格瓦尔#60@6->shaman_elemental:1055
      1971.8 hit   5168 Ingvar Throw Dummy#397 Shadow Axe SPLASH(on 0)
 1972 hp     0/14149 gap  41.4 moved v 0.0 t 0.0 (gap -0.0) | near: Ingvar Throw Dummy#397@0->0, 劫掠者因格瓦尔#60@7->rogue_assassination:1053
 1973 hp  2829/14149 gap  41.4 moved v 0.0 t 0.0 (gap -0.0) | near: Ingvar Throw Dummy#397@0->0
      1973.8 hit   3982 Ingvar Throw Dummy#397 Shadow Axe SPLASH(on 0)
   damage in window: SPLASH Ingvar Throw Dummy Shadow Axe 14142 (45%); SPLASH 劫掠者因格瓦尔 Dreadful Roar 8229 (26%); TARGETED 劫掠者因格瓦尔 melee 3344 (11%); SPLASH 劫掠者因格瓦尔 Dark Smash 3014 (10%); TARGETED 劫掠者因格瓦尔 Dark Smash 2779 (9%)
   gap 41.4 yd at 1968 s -> 41.4 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

### 6. q13/realm3 1980 s (33:00) rogue_assassination:1053

```
== rogue_assassination:1053 died at 1981.0 s; tank paladin_prot:1051; window 1966.0-1981.0 s
 1965 hp 18524/18524 gap  12.0 | near: 劫掠者因格瓦尔#60@7->shaman_elemental:1055
 1966 hp 18524/18524 gap  19.5 moved v 7.8 t 0.0 (gap +7.5) | near: 劫掠者因格瓦尔#60@9->shaman_elemental:1055
 1967 hp 18524/18524 gap  24.7 moved v 5.3 t 0.0 (gap +5.2) | near: 劫掠者因格瓦尔#60@4->shaman_elemental:1055
 1968 hp 18524/18524 gap  24.7 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->shaman_elemental:1055
 1969 hp 18524/18524 gap  24.7 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->shaman_elemental:1055
      1969.8 hit   3394 劫掠者因格瓦尔#60 Dark Smash SPLASH(on shaman_elemental:1055)
 1970 hp 15130/18524 gap  24.7 moved v 0.0 t 0.0 (gap -0.0) | near: 劫掠者因格瓦尔#60@4->shaman_elemental:1055
 1971 hp 15130/18524 gap  24.7 moved v 0.0 t 0.0 (gap -0.0)
 1972 hp 15130/18524 gap  28.7 moved v 4.1 t 0.0 (gap +4.0) | near: 劫掠者因格瓦尔#60@5->rogue_assassination:1053
 1973 hp 15130/18524 gap  26.5 moved v 2.2 t 0.0 (gap -2.2) | near: 劫掠者因格瓦尔#60@1->rogue_assassination:1053
 1974 hp 15130/18524 gap  27.8 moved v 1.3 t 0.0 (gap +1.3) | near: 劫掠者因格瓦尔#60@2->rogue_assassination:1053
      1974.6 hit   4435 劫掠者因格瓦尔#60 melee TARGETED
 1975 hp 10695/18524 gap  29.2 moved v 1.3 t 0.0 (gap +1.3) | near: 劫掠者因格瓦尔#60@1->rogue_assassination:1053
 1976 hp 10695/18524 gap  29.3 moved v 0.1 t 0.0 (gap +0.1) | near: 劫掠者因格瓦尔#60@1->rogue_assassination:1053
      1977.0 hit   4736 劫掠者因格瓦尔#60 melee TARGETED
 1977 hp  5959/18524 gap  29.3 moved v 0.1 t 0.0 (gap +0.1) | near: 劫掠者因格瓦尔#60@1->rogue_assassination:1053
 1978 hp  5959/18524 gap  29.4 moved v 0.1 t 0.0 (gap +0.1) | near: 劫掠者因格瓦尔#60@1->rogue_assassination:1053
      1979.0 hit   3474 劫掠者因格瓦尔#60 Dreadful Roar TARGETED
 1979 hp  2485/18524 gap  28.2 moved v 1.2 t 0.0 (gap -1.2) | near: 劫掠者因格瓦尔#60@0->rogue_assassination:1053
 1980 hp  2485/18524 gap  27.0 moved v 1.2 t 0.0 (gap -1.2) | near: Ingvar Throw Dummy#397@1->0, 劫掠者因格瓦尔#60@1->rogue_assassination:1053
      1980.8 hit   2366 Ingvar Throw Dummy#397 Shadow Axe SPLASH(on 0)
      1981.0 hit   4937 劫掠者因格瓦尔#60 melee TARGETED
   damage in window: TARGETED 劫掠者因格瓦尔 melee 14108 (60%); TARGETED 劫掠者因格瓦尔 Dreadful Roar 3474 (15%); SPLASH 劫掠者因格瓦尔 Dark Smash 3394 (15%); SPLASH Ingvar Throw Dummy Shadow Axe 2366 (10%)
   gap 29.4 yd at 1978 s -> 27.0 at death; closed by the victim +2.4 yd, by the tank +0.0 yd
```

### 7. q13/realm5 791 s (13:11) mage_fire:1149

```
== mage_fire:1149 died at 791.9 s; tank paladin_prot:1146; window 776.9-791.9 s
  776 hp 16473/16473 gap  35.1 | tank did: dungeon run advance
  777 hp 16473/16473 gap  35.5 moved v 7.6 t 8.0 (gap +0.3)
  778 hp 16473/16473 gap  36.1 moved v 7.6 t 8.0 (gap +0.5)
  779 hp 16473/16473 gap  33.6 moved v 7.6 t 5.0 (gap -2.5) | tank did: dungeon run advance
  780 hp 16473/16473 gap  26.4 moved v 7.3 t 0.1 (gap -7.3) | tank did: dungeon run advance
  781 hp 16473/16473 gap  19.0 moved v 7.5 t 0.0 (gap -7.4) | tank did: trash cc mark
  782 hp 16473/16473 gap  11.5 moved v 7.6 t 0.0 (gap -7.5)
  783 hp 16473/16473 gap   4.2 moved v 7.4 t 0.0 (gap -7.3) | tank did: dungeon run advance
  784 hp 16473/16473 gap   2.1 moved v 6.0 t 0.0 (gap -2.1)
  785 hp 16473/16473 gap   2.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: dungeon run advance
  786 hp 16473/16473 gap   2.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: drop target
  787 hp 16473/16473 gap   2.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: pull start
  788 hp 16473/16473 gap   2.1 moved v 0.0 t 0.0 (gap -0.0)
  789 hp 16473/16473 gap   2.1 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱长枪手#5@9->mage_fire:1149 | tank did: pull end
      789.9 hit   5163 达卡莱长枪手#5 melee TARGETED
  790 hp 11310/16473 gap   2.1 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱长枪手#5@3->mage_fire:1149, 达卡莱织火者#9@6->mage_fire:1149 | tank did: dungeon run advance
  791 hp  7637/16473 gap   2.1 moved v 0.0 t 0.0 (gap -0.0) | near: 达卡莱织火者#9@3->mage_fire:1149, 达卡莱长枪手#5@3->mage_fire:1149, 达卡莱长枪手#4@3->mage_fire:1149 | tank did: drop target
      791.0 hit   2177 达卡莱织火者#9 Flame Shock DOT
      791.2 hit   4644 达卡莱长枪手#4 melee TARGETED
      791.9 hit   5198 达卡莱织火者#9 melee TARGETED
      791.9 hit   5839 达卡莱长枪手#5 melee TARGETED
   damage in window: TARGETED 达卡莱长枪手 melee 15646 (68%); TARGETED 达卡莱织火者 melee 5198 (23%); DOT 达卡莱织火者 Flame Shock 2177 (9%)
   gap 36.1 yd at 778 s -> 2.1 at death; closed by the victim +38.8 yd, by the tank -4.7 yd
```

