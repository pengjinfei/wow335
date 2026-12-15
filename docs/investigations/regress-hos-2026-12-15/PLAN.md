# HoS 线跨副本回归（2026-12-15，本机）

- 前提：HoS h40 + h41 用 ws-hos-1215i 连续 16 场全击杀零死亡无中止（h41 未结束前不开跑）。
- 二进制：ws-hos-1215i（64e21957…）；playerbots 5da6cada + 未提交 HoS diff（3ffeccb5…）；core b852136f6、raidtest 557d7a3 干净。
- 共享层改动：人人为己/亡灵意志在"自己和主坦克同处于怪会跳过的控制（迷惑、受伤即解的昏迷）"时不放（GenericSpellActions），替代 AN 的 BlindingWebsMultiplier。其余改动都在 src/Ai/Dungeon/HoS 与 599 路线。
- 计划：chain.sh 四次调用 r1–r4（每路一本，AN 4 场、其余 14 本各 2 场、HoS 不跑）。
- 判据：与 AK 线回归（regress-ak-2026-12-13，31/32）对比；AN 看蛛网期间人人为己次数与死亡；任何团灭先倒推确认与本改动无关。

## 用户授权（12-15 12:0x）
- 回归完成没问题就提交、合并主分支并推送。
