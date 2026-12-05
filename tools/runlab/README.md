# runlab：整本跑批的分析工具

不碰服务器，只读事件归档、路线文件和 world 库（只读账号 codex_ro 的 defaults 文件）。

| 工具 | 用途 |
|---|---|
| `segments.py --route R <批次目录>...` | 各段统计：每个 pack/boss 的到达场次、连带拉怪、死亡、团灭，以及团灭落在哪一段。先看它再决定修哪里。 |
| `anomalies.py --route R <批次目录>...` | 异常报告：治疗在战斗中停在脱战引擎且队友在掉血、坦克残血 10 秒没人奶、raidtest 报的卡住时仍在战斗的怪、治疗缺蓝喝不了水。按段汇总，列最长的几段。每批跑完先看它。 |
| `replay.py <realmN 目录> --names F` | 单场回放：生成一个自包含 HTML（默认写在 realm 目录下 `replay.html`），打开即跳到第一次团灭的崩盘点前 10 秒。底图是 WebGL 画的 2.5D 场景：建筑（WMO）和摆件（M2）按游戏里的模型、贴图、烘焙光照画（直接读 `data/client/Data/` 下的客户端 MPQ，即 3.3.5 中文客户端的 `Data` 目录整份拷贝；没有时读 `data/client/` 下按 MPQ 路径提取的文件），其余用服务端碰撞模型（`data/world/vmaps`，判视线用的那套）画成灰色，再加导航网格（`data/world/mmaps`，可走地面），队伍头顶 6 码以上切掉，下层变暗；右键拖动或 Q/E 转视角；队员每秒的位置/血蓝/读条，怪每秒的位置/血量/在打谁（需 mod-raidtest 的 `unit:` 采样，旧归档只有开怪/击杀时刻的坐标）；右栏有死亡回顾（死前 10 秒谁打了多少、治疗当时在哪、在做什么）、团灭解读（崩盘前 15 秒起的伤害来源、坦克/非坦克占比、怪打非坦克峰值、叠怪、治疗蓝量、AI 空转、嘲讽冷却、减益）和中文事件日志；点队员或怪只看它的事件。底部每名队员一行（血量、挨打、AI 空转、离治疗 >40 码），加开怪/叠怪标记和"怪打非坦"行。mod-raidtest 2026-12-05 起的采样另有：减益/增益变化（`aura:`）、冷却开始（`cd:`）、地面技能（`aoe:`，画成圈）、怪的仇恨前两名（`unit:` 行的 `t1=`/`t2=`）。路线、Spell.dbc、vmaps、mmaps 默认从本仓库找；`--names` 还会把不可见的触发器 NPC 标出来画成小灰点。 |
| `mpq.py <客户端 Data 目录> get <输出目录> <文件名>… / @清单` | 从 3.3.5 客户端 MPQ 取文件（纯标准库，Python 3.7 可跑，可直接放到 Windows 客户端机器上运行）；补丁和语言包优先。没拷整份 MPQ 时，回放用到的文件按 MPQ 内路径提取到 `data/client/`（`DBFilesClient/Spell.dbc` 带中文技能名、`World/`、`DUNGEONS/` 等）。`list <通配>` 查路径。 |
| `routecheck.py --route R --map M --defaults F` | 路线体检：拉怪点能否在射程内拉到（`PULL_OUT_OF_RANGE`/`PULL_CHASE`）、两组活动范围是否进入 10 码呼救（`ASSIST`）、拉怪点/hold 点是否在别组仇恨内（`AGGRO_*`）。加 `--estimate` 改为列出每个 pack 一拉会来几只（同层仇恨范围 + 一跳 10 码协助 + 编队，精英权重 3），以及附近的巡逻组；偏多，用来标出要专门处理的 pack。 |
| `oracles.py [--route R] <批次目录>...` | 每批一张表：O2 输出先于坦克命中（每拉的领先时间、坦克命中前的伤害占比）、O1 怪打非坦克（有 `unit:` 行用受害者，否则用怪的近战命中）、O4 坦克在打时输出 5 s 没出伤害、无进展时钟（默认 300 s；只有位移或非坦克队员持续打不算进展）、`--route` 时每次拉 pack 实际来几只。思路来自 mod-dungeon-clear 的 lab oracles，代码自写。回测见 `docs/investigations/dungeon-clear-stage0-2026-12-05/`。 |

用法要点：
- 体检标记是风险，不是结论：`PULL_CHASE` 只有附近还有活着的怪时才致命，要和 `segments.py` 的团灭分布对照着排优先级。
- 静态检查不含视线和游戏物件；选新拉怪点后用 `.raidtest los` 两遍法核对。
- 异常要和基准比：Tribunal 里牧师 46% 的战斗时间在脱战引擎，但首次死亡前 10 秒的占比（48%）与队友挨打时的基准（49%）相同，不是死因；所以只计队友在掉血时的那部分。
- 自检：`python3 tools/runlab/test_segments.py`、`test_routecheck.py`、`test_anomalies.py`、`test_oracles.py`、`test_replay.py`。
- 回放页快捷键：空格 播放/暂停，←/→ 跳 5 秒（Shift 1 秒）；拖地图平移、滚轮缩放（拖动后关闭"跟随"）；点日志行跳到该时刻；地址栏 `#t=秒` 可分享时刻。
