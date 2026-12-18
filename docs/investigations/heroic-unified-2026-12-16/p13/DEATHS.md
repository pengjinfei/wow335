# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/p13

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | p13/realm3 | 1823 s (30:23) | shaman_elemental:1160 | pack 1317 1xYmirjar Dusk Shaman, 2xYmirjar Berserker (3 yd) | damage in window: SPLASH 伊米隆国王 Bane 17869 (100%)<br>gap 13.5 yd at 1810 s -> 13.5 at death; closed by the victim +0.0 yd, by the tank +0.0 yd | replay/p13-realm3.html#t=1820 ([截图](replay/p13-realm3-1820.png)) | 之巅伊米隆，18% 血。1820.4 伊米隆放灾祸（5 秒），同一拍放亡者尖啸（全队昏迷 8 秒）走向西北灵魂船的停靠点 (381.5,−314.4)。萨满站在 (389.9,−312.2)，离停靠点 8.6 码，在灾祸的 10 码内。昏迷中身上的持续伤害（活体炸弹、毒、神圣复仇、烈焰震击）继续打伊米隆，灾祸反弹 3 次共 17869 打死萨满。截图：三名远程挤在伊米隆西侧几码处。日志：`up-step-out … refused: blocked ×5`，即被昏迷动不了。第一偏离：远程站在灵魂船停靠点的 10 码内。真人会站在四个停靠点都够不着的地方。 | 不是本轮改动造成，和 q15/realm7 法师是同一机制、同一条船。昏迷后躲不掉，证据: Spell.dbc 51750 效果为昏迷、持续 8 秒；59302 半径索引 13（10 码）；boss_ymiron.cpp 第 213–219 行按血量触发尖啸并走向船。下一轮候选：伊米隆战远程和治疗的站位避开四个停靠点 10 码（要用户确认）。 |

## 逐次倒推

### 1. p13/realm3 1823 s (30:23) shaman_elemental:1160

```
== shaman_elemental:1160 died at 1823.7 s; tank paladin_prot:1156; window 1808.7-1823.7 s
 1808 hp 17239/17239 gap  12.6
 1809 hp 17239/17239 gap  11.4 moved v 0.0 t 4.3 (gap -1.3)
 1810 hp 17239/17239 gap  13.5 moved v 2.2 t 0.0 (gap +2.2)
 1811 hp 17239/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0)
 1812 hp 17239/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0)
 1813 hp 17239/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0)
 1814 hp 17239/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0)
 1815 hp 17239/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0) | tank did: holy shield
 1816 hp 17239/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0)
 1817 hp 17239/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0)
 1818 hp 17239/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0)
 1819 hp 17239/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0)
 1820 hp 11187/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米隆国王#119@8->paladin_prot:1156
      1820.5 hit   6052 伊米隆国王#119 Bane SPLASH(on paladin_prot:1156)
 1821 hp 11187/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米隆国王#119@5->paladin_prot:1156
 1822 hp 11187/17239 gap  13.5 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米隆国王#119@9->paladin_prot:1156
 1823 hp     0/14149 gap  13.5 moved v 0.0 t 0.0 (gap -0.0) | near: 伊米隆国王#119@9->paladin_prot:1156
      1823.3 hit   5869 伊米隆国王#119 Bane SPLASH(on paladin_prot:1156)
      1823.7 hit   5948 伊米隆国王#119 Bane SPLASH(on paladin_prot:1156)
   damage in window: SPLASH 伊米隆国王 Bane 17869 (100%)
   gap 13.5 yd at 1810 s -> 13.5 at death; closed by the victim +0.0 yd, by the tank +0.0 yd
```

