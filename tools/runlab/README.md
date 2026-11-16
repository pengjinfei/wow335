# runlab：整本跑批的分析工具

不碰服务器，只读事件归档、路线文件和 world 库（只读账号 codex_ro 的 defaults 文件）。

| 工具 | 用途 |
|---|---|
| `segments.py --route R <批次目录>...` | 各段统计：每个 pack/boss 的到达场次、连带拉怪、死亡、团灭，以及团灭落在哪一段。先看它再决定修哪里。 |
| `routecheck.py --route R --map M --defaults F` | 路线体检：拉怪点能否在射程内拉到（`PULL_OUT_OF_RANGE`/`PULL_CHASE`）、两组活动范围是否进入 10 码呼救（`ASSIST`）、拉怪点/hold 点是否在别组仇恨内（`AGGRO_*`）。 |

用法要点：
- 体检标记是风险，不是结论：`PULL_CHASE` 只有附近还有活着的怪时才致命，要和 `segments.py` 的团灭分布对照着排优先级。
- 静态检查不含视线和游戏物件；选新拉怪点后用 `.raidtest los` 两遍法核对。
- 自检：`python3 tools/runlab/test_segments.py`、`python3 tools/runlab/test_routecheck.py`。
