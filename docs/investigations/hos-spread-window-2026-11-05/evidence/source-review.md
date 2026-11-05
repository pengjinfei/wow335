# 固定源码复核：eec60cb6 → f5822ae5

- 起点8c8d5e27，4文件18增/6删。只改HoS Trigger/Strategy/Action及阶段日志，不动core/raidtest、共享移动/选敌/威胁、职业循环、配置/路线/SQL/fixture。33个实际旧/新函数体断言、-j4构建/CPP linter/改动行格式通过；4文件整文件诊断均对应基线未改语句，未扩大格式清理。
- 调用方全检：ground slam只有HoSTriggerContext注册和HoSStrategy一处消费，shatter spread仍由原ActionContext创建。Trigger新增既有virtual getHandlers override，Strategy移除固定65 handler，Engine::ProcessTriggers在Check后读node->getHandlers，回传唯一原action；没有新注册名、全局策略或孤立工厂。
- 动态阶段：Ground Slam两种原aura任一存在即原65/40码，不改变原近战/坦克技能阶段准入。无两种aura时，仅已交战boss的非victim远程/治疗准入，handler11、准备停止阈值20码；近战平时Execute早退。20码用于提前形成不同方向，不是30码碎裂免伤保证。原5码×12方向、boss圈内35/圈外不更远、地板高度、活动队友终点评分、MoveTo所有安全门禁保持。
- 中度/危急治疗及主要常规治疗优先级高于11；接近满血的Renew on party为11，可与准备动作并列，不能宣称优先于所有补续治疗。原Ground Slam期间65仍高于一般治疗，这是保留的旧机制。P1实测prepare队列11、slam65以及减速前移动，零死亡；整本另行固定验证，不能以此证明没有治疗取舍。
- TriggerNode::getFirstRelevance只读静态handlers，旧值65、新空vector为-1；minimal模式两者均低于100而跳过，原行为保留。动态handler只在完整引擎触发后读取。RpgAction/TravelMgr读取同一API但未改变其代码，也未新增RPG动作建议/默认动作。
- 成本与线程：沿已有find target值读取（实际为本人威胁关系识别），新触发条件只有boss/角色/aura读数，不在Trigger添加组员/网格扫描。Action复用原缓存group members，已有近邻扫描后，准备间距>=20即返回，不进入12方向地板/评分；无新增跨tick对象、DB、定时状态或配置读取。getHandlers按值返回小vector、无所有权泄漏；phase/speed/CanMove INFO均只读，调用CanMove不改许可。作用域仅启用wotlk-hos的角色，其他副本不注册该Trigger。
- P1 pmon：shatter spread420次/9954微秒，均值23.700、最大452，包含早退和日志；数量增加符合整个boss战准备动作。它与旧F1的技能阶段样本组成不同，不宣称平均耗时降低等于提速。N1整本将同口径记录Trigger与Action计时。
- 已知边界：仍为局部贪心步行，地形/正常击退/减速/治疗优先级可能让准备间距未达20；已有/未选中boss前的召唤物不由本轮处理。约1Hz位置必须带age说明，moved=true不作为抵达、安全或零伤害证据。最终需审计五场整本所有失败/死亡，不能把检查点或未闭合占位行算入成绩。
- SQL未改；模块无SQL linter，core SQL入口会自动fetch上游，未运行该联网入口。无上游移植，无新依赖，无PR/推送。


## 最终f5822ae5追加复核

- 追加只改HoSActions.cpp行为及HoSTriggers.cpp的治疗优先级注释。N1已自然全闭合后才修改，运行中源码未热改。按IsTank保持位置，保留非坦克当前victim的旧早退；Ground Slam在核心AttackStop后victim为空，不再使角色坦克误入散开。P2实际33条role_tank=true/victim_is_self=false保持记录、0条坦克接受散开请求。
- E72加入活动队友终点评分时未同步准入基准，属于本地修改遗留，不归因上游。当前baseline也考虑相同的当前/活动终点；每个候选另外严格要求当前最近间距改善，防止为了终点评分向当前队友靠近。初始组员循环只增加同类距离/hypot读数，无新扫描层或缓存对象。已完成spline、自己、未解析成员沿原过滤，不降低地板或放宽移动许可。
- 469个实际函数体检查=33原契约+4专项+432有限状态矩阵。矩阵将最终函数与固定eec60cb6真实函数对照：非坦克旧331个接受目标原样保留，新29个准入同时改善当前间距。incoming-before.cpp/.txt冻结并复现旧错误；P2新增1条实际best<current nearest但best>score_before且MoveTo=true的记录，独立于到达/安全验收。
- P2自然kill/0死，治疗没有正数61547命中；pmon action290次/6970微秒、均值24.034、最大534。与P1的阶段/动作组成不同，不据此宣称性能收益。实际物理安全仍需最终整本，不能由离线fakes或请求返回true证明。
- 最终版N2遭合盖睡眠失效，完整5条入口aborted保留，尚未到Krystallus；pmon亦不作为性能样本。用户确认保持开盖后N3另起完整五场，同f5822ae5及P2/N2完全相同binary，独立结算。所有源码/配置/路线在每个批次内冻结。

## N3闭合复核

- 最终版固定五场自然3 kill/2 wipe（前置、Tribunal），四场完成Krystallus，治疗碎裂死亡0；仍有两场法师被坦克碎裂击杀，治疗最大合并碎裂14,809。只能验收本批实际行为/存活，不能宣布全体安全或胜率收益。
- 实际117条准备移动接受、306条role_tank=true/victim_is_self=false保持、坦克散开请求接受0、9条新一致评分准入。pmon Action2397次/51989微秒、加权均值21.689、最大2229，含早退/日志，未执行的realm3没有有效性能样本。
- 共用旧分析器仅补空日志行和缺失Action指标处理（observed=false、avg/max=null），保留前置自然失败；所有原有有数据路径保持。最终17条记录全部重算通过，五条N2排除环境批次，不混合分母。
- 最终指纹/源码blob映射/85份快照/八套32配置/八库/端口/helper均通过，三个源码库tracked clean。未运行SQL联网linter（无SQL改动），没有扩大既有格式清理或新依赖。
