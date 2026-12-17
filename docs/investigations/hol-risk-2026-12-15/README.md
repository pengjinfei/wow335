# 英雄闪电大厅 · 12 月 15–17 日复验

[逐批结果](RESULTS.md) · [机制分析](FINDINGS.md) · [验证顺序](PLAN.md) · [副本记录](../../testing/bosses/heroic-hol-run/README.md)

以 home-mbp 的 602 网格、英雄 200 档和 100 ms 为基线。r35 与 r36 各跑八路，全部通关，法师死亡一次，路线超时跳过一次。双蒸汽仍需处理跨组连喷。cross35 五个副本各一场，均零死亡通关。详见 [r35](r35/DEATHS.md)、[r36](r36/DEATHS.md) 和 [cross35](cross35/DEATHS.md)。

## 对应代码

| 仓库 | 实测版本 | 合并检查 |
|---|---|---|
| core | `f94fd6137`，平滑路径时补走近角点 | `e8bcff69c`，908 条离线地面路径全部通过 |
| mod-playerbots | `0305e341` 补拉与计时，`3399a0dd` HoL 战术与路线 | `0d9eadc9`，兼容主分支 `69f657de` 新增的待执行移动判断 |
| mod-raidtest | `557d7a3`，仅编排与观察 | 无改动 |

[实测输入](r35/inputs.json)记录提交前的工作树差异。主分支合并后已检查 6 个 C++ 翻译单元、补拉返程、计时、仇恨、蒸汽避让和代码规范。整本与跨本数据均来自合并前的二进制。路线以 mod-playerbots 的 602 文件为准，[生成器覆盖](../../../tools/route-gen/overrides/602-halls-of-lightning.txt)已按该路线核对本轮变动的字段。只读账号无法读取旅行节点表，未重新生成整条路线。

## 复核

在 home-mbp 管理库根目录运行。寻路重放需要已构建的 Detour 和地图数据。返程测试还覆盖主分支等待动作的超时分支，使用合并后的 mod-playerbots。

```sh
I=docs/investigations/hol-risk-2026-12-15
P=azerothcore-wotlk/modules/mod-playerbots
python3 "$I/nav33.py" < "$I/nav33.in"
python3 "$I/test_return.py" "$P/src/Ai/Base/Actions/DungeonRunActions.cpp"
python3 "$I/test_watchdog.py" "$P/src/Ai/Base/Actions/DungeonRunActions.cpp"
python3 "$I/test_steel.py" "$P/src/Ai/Dungeon/HoL/HoLMultipliers.cpp"
python3 "$I/test35.py" "$P"
```

批次目录只保留汇总、复核表和必要输入。截图路径指向 home-mbp 调查目录中的本地文件，原始事件及回放留在相邻的 `wow335-data/investigations/hol-risk-2026-12-15/`。补丁用于还原历史试验，不应再叠加到合并后代码。只读配置留在运行机，回归脚本使用临时副本。
