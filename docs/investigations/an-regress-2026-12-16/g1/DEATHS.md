# 死亡表：/Users/nowcoder/IdeaProjects/github/wow335/../wow335-data/investigations/an-regress-2026-12-16/g1

8 场，1 次死亡。最后两列填完（`deathtable.py --check DEATHS.md` 通过）之前，不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。

| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |
|---|---|---|---|---|---|---|---|---|
| 1 | g1/realm6 | 904 s (15:04) | rogue_assassination:1073 | boss 800 1xAnub'arak (7 yd) | damage in window: CAST 阿努巴拉克 Pound 31596 (100%)<br>gap 15.4 yd at 891 s -> 8.0 at death; closed by the victim +14.8 yd, by the tank -6.1 yd | replay/g1-realm6.html#t=901 ([截图](replay/g1-realm6-901.png)) | 盗贼在王背后 143.3°、1.76 码处连续三秒未动。核心 2 码内免锥角检查，躲踏仅按朝向判安全 | H 按王的 IsWithinBoundaryRadius 判断贴身危险，走到原后方 5 码点。用 boundary.py 查贴身采样和非坦命中 |

## 逐次倒推

### 1. g1/realm6 904 s (15:04) rogue_assassination:1073

```
== rogue_assassination:1073 died at 905.0 s; tank paladin_prot:1071; window 890.0-905.0 s
  889 hp 18524/18524 gap  12.6 | near: 阿努巴拉克#104@5->paladin_prot:1071
  890 hp 18524/18524 gap  13.4 moved v 6.5 t 4.0 (gap +1.8) | near: 阿努巴拉克#104@9->paladin_prot:1071
  891 hp 18524/18524 gap  15.4 moved v 1.2 t 4.0 (gap +2.1) | tank did: divine plea
  892 hp 18524/18524 gap  14.1 moved v 2.6 t 1.4 (gap -1.3)
  893 hp 18524/18524 gap  14.1 moved v 0.0 t 0.0 (gap -0.0)
  894 hp 18524/18524 gap  14.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: consecration
  895 hp 18524/18524 gap  14.1 moved v 0.0 t 0.0 (gap -0.0) | near: 腐尸甲虫#686@3->shaman_elemental:1075
  896 hp 18524/18524 gap  14.1 moved v 0.0 t 0.0 (gap -0.0) | tank did: tank assist
  897 hp 18524/18524 gap  13.9 moved v 0.7 t 0.0 (gap -0.3) | near: 腐尸甲虫#686@6->paladin_prot:1071, 腐尸甲虫#685@7->paladin_prot:1071 | tank did: tank assist
  898 hp 18524/18524 gap  13.5 moved v 3.3 t 0.5 (gap -0.4) | near: 腐尸甲虫#690@5->paladin_prot:1071 | tank did: tank assist
  899 hp 18524/18524 gap   3.8 moved v 5.6 t 7.7 (gap -11.7) | near: 腐尸甲虫#687@4->paladin_prot:1071, 阿努巴拉克#104@6->paladin_prot:1071, 腐尸甲虫#691@7->paladin_prot:1071, 腐尸甲虫#692@8->shaman_elemental:1075
  900 hp 18524/18524 gap   6.6 moved v 3.9 t 7.6 (gap +4.0) | near: 腐尸甲虫#691@5->paladin_prot:1071, 阿努巴拉克#104@5->paladin_prot:1071
  901 hp 18524/18524 gap   8.0 moved v 3.1 t 5.7 (gap +0.9) | near: 阿努巴拉克#104@3->paladin_prot:1071
  902 hp 18524/18524 gap   8.4 moved v 0.0 t 2.7 (gap +0.4) | near: 阿努巴拉克#104@2->paladin_prot:1071 | tank did: tank face
  903 hp 18524/18524 gap   6.9 moved v 0.0 t 8.1 (gap -1.5) | near: 阿努巴拉克#104@2->paladin_prot:1071
  904 hp 18524/18524 gap   8.0 moved v 0.0 t 2.3 (gap +1.1) | near: 阿努巴拉克#104@2->paladin_prot:1071
      905.0 hit  31596 阿努巴拉克#104 Pound CAST(on him; meleeing paladin_prot:1071)
   damage in window: CAST 阿努巴拉克 Pound 31596 (100%)
   gap 15.4 yd at 891 s -> 8.0 at death; closed by the victim +14.8 yd, by the tank -6.1 yd
```

