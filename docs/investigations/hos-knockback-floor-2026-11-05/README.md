# HoS技能效果移动落层（2026-11-05）

## 本轮结论（17:49全部收尾）

**已修复“无地板时把未使用导航网格的直线快捷路当作完整导航”的判据缺陷；核心击退保持原规则。** playerbots `ddca2ff6`只在已有条件中排除PATHFIND_NOT_USING_PATH，raidtest `cfc87ac`只提供read-only collision路径探针；core main162f697b6源码未变，本轮试建的核心空分支已在收尾移除。两模块tracked clean、未推送。

- 旧flee目标普通路径0x11、终点无碰撞地板、底层地形约0；核心碰撞则会从平台内截回边缘。保留207高度改击退会制造空中地板，因此没有实施。实际旧/新完整SearchForBestPath函数体的13个断言证明旧版放行、新版拒绝该输入，真实navmesh与普通地面快捷路等边界保持原结果；worldserver -j4构建、两模块linter、改动行格式/whitespace通过。全文件格式告警与各自基线数量相同。
- 固定完整回归N1/ddca2ff6 **3/5通关、2wipe**；C2/e7f8a2c0独立旧版 **0/1**，所有场次自然终态、不替换失败，不与H1/C1或诊断混算。对照仅一场，不能量化胜率改善。K0/K1各一场25秒左右的软停止几何诊断永久排除完整分母。
- 候选五场均有Krystallus伤害与Ground Slam/石化阶段事件。完整终态flush后，六场阵容在map599的最低记录z均在184.65以上，**没有记录到原z≈0地下存活形态**；也有大量正常平台落差，不能把所有fall_detect当穿地图。审计阈值z<160仅是本病例指标。没有逐次新分支dispatch遥测或原历史整条击退链的现场重演，故不能由“没再落层”宣称所有落层根治或运行时拒绝次数。
- 两次候选失败分别为realm2/run2476的Shatter先杀治疗/法师后团灭，以及realm4/run2492的Shatter先杀治疗、随后领队死亡并恢复冻结。两场治疗都曾被单次61547打16,727。旧对照亦在Krystallus崩盘，首轮治疗另受15438召唤物碎裂11,505；不与本修复作因果归因。详见failure-onsets.json及逐场Krystallus窗口。
- 40份开场快照均valid/cheat=0且装备/天赋指纹匹配H1；源码、两份binary、八套运行配置和路线哈希不变。17:49:17核对八库未闭合均0、无worldserver/relay、本轮caffeinate已停，MySQL保留；见final-verification.json/cohort-closure.json。

下一项优先分析Shatter实际散开为何不足，补充动作候选/移动结果与爆炸时真实距离的证据，兼顾既有召唤物携入造成的额外碎裂。不要取消防跌落约束、放宽攻击LOS或通过改装备/cheat获得通关；#29的错误准入条件已闭合，原异常完整落层链仍留现场验收边界。

| 批次 | realm/run | 结果 | 时长秒 | deaths字段（不同阵容成员） | map599全程最低z |
|---|---|---|---:|---:|---:|
| C2 | 6/2480 | wipe | 922.481 | 5 | 185.41 |
| N1 | 1/2484 | kill | 2543.932 | 2 | 185.20 |
| N1 | 2/2476 | wipe | 898.081 | 5 | 184.65 |
| N1 | 3/2490 | kill | 2469.869 | 4 | 185.13 |
| N1 | 4/2492 | wipe | 1333.283 | 4 | 185.30 |
| N1 | 5/2454 | kill | 2350.431 | 3 | 184.89 |

结果字段仅以finished_at非空为准，运行中aborted/0占位不是结果。闭合表、首次/末次死亡窗口、Krystallus全事件、碎裂明细、fall/低位置审计及版本指纹均持久化在evidence；原始TSV空字段、日志格式和历史polling记录保留。

当前阶段：N1/C2完整回归及K0/K1诊断全部闭合、服务/helper已停。以下保留从旧坐标重放到最小修复的证据链。管理库起点a5d3892，raidtest起点ab1ce4e；core/playerbots/raidtest起点tracked clean，管理库原混合改动保留。沿用户继续实施授权，worldserver增量-j4，不同步上游、不改装备/cheat/难度/属性/怪物。

根因候选：PathGenerator::NormalizePath已保住navmesh高度，Map::CheckCollisionAndGetValidCoords随后再次UpdateAllowedPositionZ，将raycast路径终点降到地形底层；击退使用该返回值。需要实际旧坐标重放，不能仅凭静态猜测或last_move=flee确认。

## 固定诊断边界

K0仅一场原入口HoS，永久排除完整胜率。角色进入599后立即用既有path命令新增collision只读模式重放(956.93,737.06,207.82)到(949.51,723.95,207.82)，并检查相邻合法平台点；不要求角色走到旧点、不改角色位置/策略/技能。探针打印普通高度修正前的raycast终点与实际碰撞终点。得到回复后软停止、等finished_at并停服/helper；资格/启动失败也保留，不无限追加。

随后仅在旧坐标证明落层时修复；条件断言需覆盖正常小落差、真实navmesh下坡、空中/水中、动态碰撞与失败路径边界。修复后对相同输入重放，再冻结自然游戏回归清单。不得把几何计算当作角色已完成实际击退或整本通关。

## K0闭合与假说更正（16:57）

realm7原入口K0只读探针已软停止、终态闭合，服务/helper已停。旧失败起点956.93,737.06,207.82至949.51,723.95为0x11=NORMAL|NOT_USING_PATH，两端vmap地板INVALID，实际collision终点z≈0；而从仍有边界碰撞的958.14,741.05出发，碰撞函数截到958.07,740.92,208.00。正常平台点1000,760→1005,760仍是0x01且高度208.01。因此“有效navmesh高度被二次覆盖”不能用于旧案例，不修改core或强留207高度；保持正常击退。

更早的AI缺陷是SearchForBestPath的深层地板回退分支仅检查NORMAL位，误将0x11快捷路径认作完整navmesh路线。该分支正用于地板远低于请求高度的情况；因此不存在地板的近路也能作为完整路径返回。候选只在此现有条件中排除NOT_USING_PATH，普通地面快捷路、真实navmesh楼梯、partial路径规则与原StepTowardsNavmesh恢复保持不变。不全局禁逃跑、击退或无导航移动，不新增配置。

源码边界：只改mod-playerbots MovementActions.cpp；core分支未改源码，raidtest分支只读collision模式无行为干预。实际旧点是否由某一次SnapFloatingDestination等内部取点生成尚无遥测，不能把静态分支修复写成那一调用已被逐毫秒捕获。

## 最终候选与固定整本回归清单（启动前）

playerbots提交ddca2ff6仅在深层地板fallback的既有mask中排除NOT_USING_PATH，13个实际源码体断言通过；-j4构建、两模块C++ linter、改动行格式/whitespace通过。raidtest cfc87ac仅新增只读collision显示，core162f697b6无源码修改。K1只读重放进一步确认旧flee步行目标956.69,736.26,207.82也返回0x11，而核心碰撞会截回平台边缘958.10,740.94,207.97；原core击退规则没有被修改。K0/K1均已闭合停止，未人工改策略或坐标，永久排除完整分母。

现在冻结N1 realm1–5每realm一场完整HoS原入口，使用ws-hos-knockback-k1-1105/ddca2ff6；C2 realm6独立一场相同场景，使用ws-hos-knockback-k0-1105/e7f8a2c0作并行旧版对照。六场Heroic/heroic5gear-n5talents-v2/cheat=0，不人工聊天/移动/改策略，不补跑或替换失败，全部等待自然finished_at。记录所有首次/末次死亡与Krystallus全过程的fall/位置/资源/动作事件，不能从“未落层”或小样本胜率称原始几何已彻底修复；与H1、C1及诊断不混算。

全部闭合后逐realm停服、清本轮helper、核对八库未闭合0和指纹/阵容。运行中只更新持久化状态，不提交运行中结论。

## 旧AI步行目标的地板核对（回归期间，只读）

在realm1仅补充只读los/path显示与无效mode参数检查，没有向任何角色发出移动命令。旧步行from958.14,741.05,207.82→956.69,736.26,207.82：普通路径0x11且末点保留207.82；终点vmap_floor=-200000、LOS=false；核心collision则截回958.10,740.94,207.97。当地5993030.map按GridTerrainData的uint16插值在这几个坐标的地形高度约-0.0011，非洞标记；无vmap地板时Map::GetHeight回落到该底层高度，满足SearchForBestPath的“远低于请求高度”分支。确认这条错误准入的输入形态，而非只用未知地板的想象数值。旧H1 c1be01d8与E7该源码文件SHA相同，见mechanism-summary.json。

旧点击退结果在K0/K1保持相同是预期：不修改核心碰撞，防止AI先以不使用导航的直线走到无支撑位置。是否仍有其他正常路径导致落层，由固定完整回归独立记录；不能提前称历史整条因果链已逐毫秒复现。
