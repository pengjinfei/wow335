# 固定源码复核

- 审核对象：playerbots 1b9459a6（纯执行观测）与e72ee064（散开候选），起点ddca2ff6。core162f697b6、raidtest cfc87ac未改。本轮调用方仍为HoSStrategy的ground slam → shatter spread；Trigger/Multiplier、注册表、fixture、配置、路线、SQL均不变，无新名称或依赖。
- 两处行为变化只在ShatterSpreadAction::Execute：35码内保持原范围，圈外不得更远；已有12方向×组员评分同时考虑当前坐标与尚未完成的spline终点。复用MoveSpline/Finalized/FinalDestination，无缓存新增、跨tick指针或DB访问。GetUnit经ObjectAccessor在bot所在Map解析，不读取别的Map的活动轨迹。
- 当前最近距离仍使用现有成员位置，候选只在改善分数时交给既有MoveTo；保留地板上下限、步长、victim跳过与移动引擎安全门禁。未扩大圈内范围，未把寻路返回true当作到达，也不为无地板候选补虚构高度。组员死亡/跨地图处理沿既有解析和MoveTo规则，未新增死亡分支。
- 检查：14个S0观测等价断言、18个候选实际函数体断言通过；两版worldserver -j4构建成功，CPP linter/改动行clang-format/diff whitespace通过。整文件clang-format dry-run仍有既有警告：当前14条、基线15条，具体诊断正文对应同一批未改语句（移除include分隔警告）；未为清理历史格式扩大改动。
- pmon计时包括日志及提前返回：S0 124次/6887微秒，S1五场合计790次/35665微秒、加权均值45.146微秒，单场均值28.366–62.625微秒、最大2236微秒。短场景/调度负载不同，不能据此推断性能提升；没有新增常驻Trigger扫描。
- 剩余边界：局部5码贪心评分并不保证30码碎裂半径外的最终落点，路径归一化/墙面/技能锁定会影响实际移动；spline终点只代表当前排队路径。固定S1实际队友间距已非旧重叠形态，但仍有叠加致死，且火元素召唤门禁漏过导致额外碎裂；未声明整本稳定或死亡根治。
