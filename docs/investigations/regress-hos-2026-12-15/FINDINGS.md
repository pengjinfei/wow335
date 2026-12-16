# HoS 结项二进制跨副本回归（2026-12-15）

二进制 `ws-hos-1215i`（playerbots 5da6cada + HoS 工作区改动，diff sha 3ffeccb5…）；core b852136f、raidtest 557d7a3 与 AK 回归相同。
原始大文件（events/Playerbots/Server 的 .gz、runtime、pmon）在 `../wow335-data/investigations/regress-hos-2026-12-15/`。

## 结果：32 场 30 击杀

| 批 | 结果 |
|---|---|
| r1 vh,uk,gd,an,fos,nexus,ak,hol | 8/8，0 死 |
| r2 uk,vh,an,gd,nexus,fos,hol,ak | 8/8；AN 阿努巴拉克践踏死 2 |
| r3 up,dtk,cos,toc,pos,hor,oc,an | 7/8；**PoS 第二次伏击团灭** |
| r4 dtk,cos,toc,pos,hor,oc,up,an | 7/8；**AN 哈多诺克斯团灭**；PoS 第二次伏击死 4（剩一人击杀）+ 第 900 组死 1 |

每次死亡见 `rN/DEATHS.md`（均已 `--check`）。

## 与 HoS 改动的关系

本次共享层改动只有一处：人人为己 / 亡灵意志在“自己与主坦克同处迷惑或可被伤害打断的昏迷”时不放（`GenericSpellActions.cpp`）；AN 删掉了克里克希尔专用的蛛网乘数。
- 三段团灭/死亡窗口内全部玩家负面光环按 Spell.dbc 核对，没有迷惑（aura 5）或昏迷（aura 12），门不会触发。
- HoS 策略只在 599 加载，PoS/AN 日志中 `wotlk-hos` 0 次。
- 结论：两次团灭不经过 HoS 改动。

## 回归问题跟进

1. **PoS 第二次伏击已复验**。五批旧回归可比场次共 8 场。统一按上层前 27 秒比较，牧师有效治疗没有一致下降，两层休整正常。修正治疗退位和坦克选目标等问题后，k1 + k2 连续 16 场全通、零死亡、零中止。详见[逐场分析及版本边界](../pos-ambush-2026-12-15/FINDINGS.md)。
2. **AN 阿努巴拉克法师走进践踏**（r2 realm3）：甲虫目标死后法师 attackers 为空 → 切非战斗引擎 → follow 跟坦克进正面；躲践踏判 boss 不在法师仇恨表。静态视线 6 组全 true（排除“坡沿挡视线”）；attackers 为何为空未查清，需加诊断。
3. **AN 哈多诺克斯**（r4 realm8）：520 s 起连续战斗 500 s，小怪不断，属已知遗留（门不封）；未逐秒倒推。
