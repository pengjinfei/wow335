# HoS治疗落点方案静态评审（2026-11-12）

接手[11-12交接](../../../../testing/HANDOVER-2026-11-12-HOS.md)，核对[待评审方案](../../../../testing/specs/2026-11-12-hos-healer-smash-design.md)与当前源码。本轮只修订设计、归档只读核验；未实现产品代码、编译、运行C++边界测试或新增游戏场次，整本固定五场仍4/5。

## 评审结论

局部子类、同名工厂覆盖和显式250ms缓存可承载方案；范围外委托父实现、继承类型及各动作原意图必须作为A7验收内容。修订下列实施歧义后，未发现其他阻断性的静态接入冲突；方案状态仍为**待评审**，本次AI核对不代替人工通过，也不证明实际导航可达或治疗收益。

| 项目 | 核对结果 | 设计处理 |
|---|---|---|
| 凝视与砸击的圈内规则 | 原凝视一直使用初始净空阈值，直到出6码圈，不是每段都单调远离。 | 分开R3和R6；砸击按已达最大净空更新阈值，0.1码容差不累积，凝视维持原规则；A3增加圈内折返和多短段输入。 |
| 普通候选顺序 | 原稿没有定义三圈各16方向的起始角、同长取舍与停止位置。 | 普通候选以世界+X起、均分16方向，每圈筛完取最短，同长取小索引，首圈有解即停；凝视原16方向顺序保持；A8核对。 |
| 父动作回落的覆盖边界 | 45码收集能覆盖最长30码局部路径加14码安全圈，不能外推到不受此长度限制的父动作路径。 | 风险与A10明确无源父动作回落单列，不计为局部选择器已验证安全路径；本轮未扩大远距离移动范围。 |

第一项可用同一直线上的中心距3→5→3.5→6码说明：原凝视在出圈前阈值为3码，第二段可通过；若误套“该段起始净空”会按5码拒绝。砸击新规则则故意保留已达5码的阈值，拒绝该折返。此为源码规则说明，不是已执行的产品测试。

## 已核对的接入与守卫

以下源码路径相对工作区根目录，P=`azerothcore-wotlk/modules/mod-playerbots/`；行号为本轮核对时的位置。

| 核对点 | 代码依据 | 实施约束 |
|---|---|---|
| 同名工厂覆盖 | `P/src/Bot/Engine/NamedObjectContext.h:148`、`BuildSharedActionContexts.cpp` | 后加入的HoS工厂可覆盖基础两动作，需解析测试确认最终类型及范围外委托。 |
| 缓存单位 | `P/src/Bot/Engine/Value/Value.h:62`、`BuildSharedValueContexts.cpp` | 默认1不缓存，显式250为毫秒；HoSValueContext及近距新入口尚不存在。 |
| flee原守卫 | `P/src/Ai/Base/Actions/MovementActions.cpp:2204`、`:1871` | 保留引导检查，近距新入口只放宽原当前敌人近战限制，仍用MOVEMENT_COMBAT。 |
| 治疗靠近原守卫 | `P/src/Ai/Base/Actions/ReachTargetActions.cpp:138`、`:158`、`ReachTargetActions.h:27` | 保留stay、引导、原目标有用性与POSITIONING意图，原目标和主坦的治疗可达性分别核对。 |
| 等待与意图记录 | `P/src/Ai/Base/Actions/MovementActions.cpp:101`、`:1260` | RecordLastMovement读取虚方法意图，子类不能把治疗靠近改成TACTICAL，也不能提升移动锁。 |
| 已测凝视路径 | `P/src/Ai/Dungeon/HoS/HoSActions.cpp:34`、`:476` | 原初始净空阈值、16方向顺序、正常路径及同路径派发方式保持；新增偏好不移除紧急回落。 |
| 事件状态 | `azerothcore-wotlk/src/server/scripts/Northrend/Ulduar/HallsOfStone/instance_halls_of_stone.cpp:99` | Tribunal使用boss index2的GetBossState，与Krystallus的GetData分开。 |

改动仍限原T1列出的9个产品文件及定向测试；核心、raidtest、共享Flee/Reach、路线、配置、SQL、苦修和奉献逻辑保持原方案边界。本轮没有添加这些产品改动。

## 环境与证据

[audit.json](audit.json)记录15:03只读核验：四库分支/HEAD与交接一致，保留混合工作树；68份冻结输入全部匹配，其中源码/路线20份；已测奉献二进制SHA-256仍为`b1e1deddfec4be0d4fa62e611b2a5afcaebc1cffe7444bed0cc3bcf553d53d64`。

45000–45007无监听；进程采样未见worldserver、ws-hos或fifo_relay，另见独立`caffeinate -i -t 300`（PID27938，14:59:27启动），来源未归属，未终止或复用。该采样早于audit落盘，不当作持续状态。数据库本轮未查询，八库未闭合0仍仅引用run2505的10:54最终核验。

## 下一步与授权边界

请人工评审修订后的D1–D4及上述范围限制。按[tech-design技能](/Users/nowcoder/.codex/plugins/cache/saas/saas-dev/0.1.5/skills/tech-design/SKILL.md)“状态不是已评审……不开始编码”，本轮不自行改为已评审。

评审通过后才实施T1及定向静态检查；C++边界测试、四线程构建和realm1原布莱恩单场仍需新的明确授权。A1–A8及A9/A10的实战结果本轮均未产生，不能据本次静态评审改变4/5成绩或宣称局部修复已验收。
