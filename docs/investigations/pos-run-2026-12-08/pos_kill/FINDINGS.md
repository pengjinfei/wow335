# pos_kill 结果（2026-12-08，home-mbp）

**8/8 整本击杀（kill，notes "instance data completion"），整本死亡 0–2 次；第二波伏击 16 段全部通过、0 死亡。**

| realm | 时长 | 死亡 |
|---|---|---|
| 1 | 2357 s | 1 |
| 2 | 2292 s | 1 |
| 3 | 2373 s | 2 |
| 4 | 2620 s | 2 |
| 5 | 2297 s | 0 |
| 6 | 2240 s | 0 |
| 7 | 2236 s | 0 |
| 8 | 2308 s | 0 |

- 场景改 `KillOnInstanceData = 2:3` 后 Tyrannus 一死即记 kill，不再等 Rimefang。
- 第二波伏击（cwseg.py）：下层 8/8、上层 8/8，每段 Coldwraith 全杀（realm 4 上层、realm 8 下层只出现 1 只），队伍 0 死亡。
- 三批合计（ws-pos-cwmult）：下层 21/24、上层 18/21；pos_tyrwait 起 Tyrannus 13/13 击杀。

## 输入

ws-pos-cwmult（ColdwraithFirst 触发 + ColdwraithMultiplier）+ 路线 `wait 1662` + 场景 `KillOnInstanceData = 2:3`。
