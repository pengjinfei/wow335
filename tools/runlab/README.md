# runlab：整本跑批的分析工具

不碰服务器，只读事件归档、路线文件和 world 库（只读账号 codex_ro 的 defaults 文件）。

| 工具 | 用途 |
|---|---|
| `segments.py --route R <批次目录>...` | 各段统计：每个 pack/boss 的到达场次、连带拉怪、死亡、团灭，以及团灭落在哪一段。先看它再决定修哪里。 |
| `anomalies.py --route R <批次目录>...` | 异常报告：治疗在战斗中停在脱战引擎且队友在掉血、坦克残血 10 秒没人奶、raidtest 报的卡住时仍在战斗的怪、治疗缺蓝喝不了水。按段汇总，列最长的几段。每批跑完先看它。 |
| `replay.py <realmN 目录> --route R --dbc data/world/dbc/Spell.dbc --names F` | 单场回放：生成一个自包含 HTML（默认写在 realm 目录下 `replay.html`），俯视地图 + 可拖动时间轴，打开即跳到第一次团灭的崩盘点前 10 秒。队员每秒的位置/血蓝/读条、伤害治疗施法、AI 动作、开怪点都在；**怪只在有记录的时刻有位置**（creature_engage、combat_holder、死亡快照的击杀者），raidtest 目前不采样怪的位置。 |
| `routecheck.py --route R --map M --defaults F` | 路线体检：拉怪点能否在射程内拉到（`PULL_OUT_OF_RANGE`/`PULL_CHASE`）、两组活动范围是否进入 10 码呼救（`ASSIST`）、拉怪点/hold 点是否在别组仇恨内（`AGGRO_*`）。 |

用法要点：
- 体检标记是风险，不是结论：`PULL_CHASE` 只有附近还有活着的怪时才致命，要和 `segments.py` 的团灭分布对照着排优先级。
- 静态检查不含视线和游戏物件；选新拉怪点后用 `.raidtest los` 两遍法核对。
- 异常要和基准比：Tribunal 里牧师 46% 的战斗时间在脱战引擎，但首次死亡前 10 秒的占比（48%）与队友挨打时的基准（49%）相同，不是死因；所以只计队友在掉血时的那部分。
- 自检：`python3 tools/runlab/test_segments.py`、`test_routecheck.py`、`test_anomalies.py`、`test_replay.py`。
- 回放页快捷键：空格 播放/暂停，←/→ 跳 5 秒（Shift 1 秒）；拖地图平移、滚轮缩放（拖动后关闭"跟随"）；点日志行跳到该时刻；地址栏 `#t=秒` 可分享时刻。
