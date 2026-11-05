# mod-playerbots 2026-11 语义冲突决策

日期：2026-11-04。工作分支 `sync/2026-11`，HEAD `2f8bd43499ae0564fe8a37086271bb6439f8cd26`，合并对端 / MERGE_HEAD `05a1f6fceb8a32aa879b13f5f48934c6e46a774c`，merge-base `7bae1b5c58c76a0aa20381155edc08096d1485b2`。

原始 25 个未合并文件共 **41 个 diff3 冲突块**，均已消除工作区标记。每个文件两侧的 `git log <base>..HEAD/origin/master -- <file>` 和原始块保存于 `analysis/`；涉及这些文件的提交消息及 diff 保存在 `commits/`。以下依据是本地 Git 对象中的 PR 标题、说明和源码；没有远程逐条检索 PR 讨论，也不把历史提交中的实测结果当成本轮验证。

**没有 git add、commit、configure 或 build。** `git ls-files --stage` 与开始时的 `index-before` 逐字节相同，原有暂存的改名消解保持在索引中。因为按要求没有暂存，`git diff --diff-filter=U` 仍列出原来 25 个路径，这是预期结果，不代表还有冲突标记。未重做既有纯改名消解；另外 17 个文件只作必要的配置接口适配、Rogue 迁移和 TOC 废弃链清理（完整清单见后文）。

## 每个冲突块

行号为合并后约数；“原约”来自开始时的 diff3 文件，块序号在每文件内递增。相邻的小块可能落在同一函数上。

| 文件:大概行号 | 上游改动（commit / PR） | 我们的改动（commit） | 决定 | 理由 | 风险 / 需要回归验证的点 |
| --- | --- | --- | --- | --- | --- |
| `src/Ai/Base/Actions/FollowActions.h:约26`（块 1，原约26） | 2bd0f91b / #2825：删除未使用的 flee-to-leader 动作 | 0596d3c1：该逃跑动作覆写为不可让给读条的 TACTICAL | 采用上游删除 | 全仓无策略、注册和外部消费者；仅为孤立动作添加的 MovementIntent 没有保留价值。FollowAction 的 POSITIONING 保留。上游没有等价新类；普通 flee 后退、runaway 和聊天 flee 继续承担各自已有用途 | 自定义外部策略若硬编码旧动作名需迁移；仓内无依赖 |
| `src/Ai/Base/Actions/MovementActions.cpp:约417`（块 1，原约415） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 0596d3c1：记录 MovementIntent/issuer；c23bd70e：Ingvar 移动诊断 | 合并 | 车辆移动继续 RecordLastMovement 和诊断，等待上限改为 MaxWaitForMove | 车辆位移、施法让路、移动锁 |
| `src/Ai/Base/Actions/MovementActions.cpp:约440`（块 2，原约446） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 0596d3c1：记录 MovementIntent/issuer；c23bd70e：Ingvar 移动诊断 | 合并 | 直接移动保留意图/优先级记录，适配配置改名 | exact_waypoint、禁路径模式 |
| `src/Ai/Base/Actions/MovementActions.cpp:约448`（块 3，原约464） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | c0f702f2：无路径时回到 navmesh；0004a68f 等：水中/落下时禁用回网格 | 合并 | MaxMovementSearchTime 采用上游命名；路径失败的 StepTowardsNavmesh 与既有楼层/水域守卫保留 | Nexus 桥面、AK 平台、AN 落水与断网格，需 pmon |
| `src/Ai/Base/Actions/MovementActions.cpp:约528`（块 4，原约548） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 0596d3c1：记录 MovementIntent/issuer；c23bd70e：Ingvar 移动诊断 | 合并 | 寻路分支同样保留最终 modifiedZ 对应的意图/优先级和诊断，不退回直接 Set | 不同楼层目标、路径锁、治疗读条 |
| `src/Ai/Base/Actions/PullActions.cpp:约286`（块 1，原约294） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | d411ff64：超过 50 yd 的拉怪点过期，防止 Volkhan 后跑回入口 | 合并 | 保留地图/位置检查和 PULL_BACK_MAX_DISTANCE，followDistance 改为 FollowDistance；动作与触发器同一上界 | 0/50 yd 边界、正常短距离 pull back |
| `src/Ai/Base/Trigger/PullTriggers.cpp:约59`（块 1，原约69） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | d411ff64：过期 pull point 超过 50 yd 不再触发回退 | 合并 | 与 ReturnToPullPositionAction 使用同一 PULL_BACK_MAX_DISTANCE 和 FollowDistance，保留 pull started/目标战斗状态/策略条件 | HoL Volkhan 不倒跑 340 yd；合法短距离回拉仍触发 |
| `src/Ai/Base/Trigger/GenericTriggers.cpp:约110`（块 1，原约110） | 2bd0f91b / #2825：删除 Panic 等死触发器；c2f48194 / #2855：玩家目标不嘲讽 | 254e2e67：副坦不抢另一个团内坦克正在扛的目标 | 合并为单一 LoseAggro 实现 | 按玩家目标、已有仇恨、副坦持有者顺序 O(1) 判断；删除 Panic 残壳和重复 HasAggro 定义；Naxx 的专用换坦触发链仍独立 | Patchwerk 副坦、Gluth 专用换坦、坦克死亡后接怪、PvP |
| `src/Ai/Base/Trigger/LootTriggers.cpp:约13`（块 1，原约18） | aa5b17a1 / #2915：重选近战利品、核心交互距离与重试；81c0516b / #2807：锁替代条件 | 84f9ed60：全队仍战斗时不去拾取，避免治疗脱离坦克 | 合并 | 先保留全队战斗门禁，再运行上游完整 nearest loot/CanAttemptLoot/距离逻辑；FarFromCurrentLoot 的相同门禁仍保留 | 治疗自身脱战但队伍交战、stay、延后重试；既有全队扫描/网格搜索需 pmon |
| `src/Ai/Base/Value/PartyMemberToHeal.cpp:约163`（块 1，原约163） | a1d2b36c / #2893：护旗治疗优先、空成员检查及 static_cast；ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 20e3e2b0：治疗低于 65% 且无队友低于等于 45% 时优先自疗；9134211d：独立 no-LOS 接近链 | 合并 | 保留上游取值过程与 static_cast，在最终候选上应用自疗规则；去掉辅助函数因静态调用而闲置的 botAI 参数，两个调用点同步适配；no-LOS 接近与有 LOS 施法取值仍分开 | 自疗与护旗优先的交互、45%/65% 边界、断视线治疗 |
| `src/Ai/Class/Rogue/Strategy/AssassinationRogueStrategy.cpp:约63`（块 1，原约143） | fe1733a3 / #2933：公共生存/打断/威胁与 aoe 策略移入 GenericRogueStrategy | 65dddae6：开场嫁祸；e3c31f6e：刀扇优先级 28；c38af19c：饥渴/切割/破甲轮转 | 采用上游结构并迁移修复 | 删除专精内公共节点；开场嫁祸迁至 GenericRogueStrategy，刀扇 28 迁至 RogueAoeStrategy；保留专精自己的饥渴/切割修复。默认工厂仍加载 aoe | 手动关闭 aoe 后刺杀不再保留原来重复刀扇节点，这是上游职责划分；回归开场嫁祸和 AOE |
| `src/Ai/Class/Rogue/Strategy/CombatRogueStrategy.cpp:约53`（块 1，原约121） | fe1733a3 / #2933：Stealth/Aoe/Boost/Cc 等公共类移至 GenericRogueStrategy | aabfd58f：同步时保留开场嫁祸与刀扇 28（源修复 65dddae6 / e3c31f6e） | 采用上游结构并迁移修复 | 移除本文件重复类定义，保留基类 InitTriggers 链；公共嫁祸和 aoe 优先级只在新归属实现一次 | 两专精/潜行/CC/boost 注册解析，避免重复定义与重复施放 |
| `src/Ai/Dungeon/DTK/DTKStrategy.cpp:约27`（块 1，原约28） | c1de318e / #2831：Fear Ward 已由牧师默认策略维护，删掉过时 TODO | c2bc16ec：Grievous Bite 必须治满，战斗外仍治疗 | 合并 | TODO 使用上游的 Tremor 内容，同时保留 grievous bite reach/heal 两个动作 | Dred 流血出战后清除、视线接近、牧师防恐 |
| `src/Ai/Dungeon/Nex/NexActions.cpp:约127`（块 1，原约127） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 34886ce1：裂隙存活即转火；坦克不转火以保留 Anomalus 仇恨 | 合并 | 静态 IsHeal/IsTank 用上游写法，保留双方角色排除；最近裂隙选取和 multiplier 无改动 | 英雄裂隙出现但尚未有盾、坦克持续持有 boss |
| `src/Ai/Dungeon/TOC/TOCActions.cpp:约483`（块 1，原约505） | 039c537b / #2775：重写骑战移动/技能循环，真实冷却、冲锋拉距、绕行、践踏和重新上马 | f8f227df：有 Defend 时退到 Shield-Breaker 距离 | 采用上游整套骑战 | 该块是新版 StartFlee/KiteDestination 的函数边界，不能与旧 Execute 的 castOn lambda 拼接；新版已有拉距流程 | 有盾近身时是否顺利离开 8 yd 施法死区 |
| `src/Ai/Dungeon/TOC/TOCActions.cpp:约496`（块 2，原约530） | 039c537b / #2775：重写骑战移动/技能循环，真实冷却、冲锋拉距、绕行、践踏和重新上马 | f8f227df：castOn 封装 Charge/Shield-Breaker/Thrust，并人工加 1 秒冷却 | 采用上游整套骑战 | 采用 Kite/Approach/MoveJoust/ChargeCycle 与真实技能/共享分类冷却，删除旧 lambda 与人工 1 秒冷却 | 移动刷新节流、共享技能冷却、掉坐骑后重登 |
| `src/Ai/Dungeon/TOC/TOCActions.cpp:约563`（块 3，原约605） | 039c537b / #2775：重写骑战移动/技能循环，真实冷却、冲锋拉距、绕行、践踏和重新上马 | f8f227df：先破盾再 Charge/Thrust；c88c9d6d：先找步行冠军 | 采用上游整套骑战 | 保持 ChargeCycle 的 flee 结束/阻塞时间状态机及新版 Execute 起点，避免丢失或交叉闭合函数 | 冲锋距离不足/超时、目标消失、充能中 |
| `src/Ai/Dungeon/TOC/TOCActions.cpp:约606`（块 4，原约662） | 039c537b / #2775：重写骑战移动/技能循环，真实冷却、冲锋拉距、绕行、践踏和重新上马 | c88c9d6d：独立践踏动作；f8f227df：旧破盾距离分支 | 采用上游践踏替代旧链 | 新版给骑手分配 walking champions 并行驶践踏；删除旧 ToCTrampleChampionAction/Trigger/扫描函数及所有注册/调度，避免 multiplier 阻塞旧动作后仍每 tick 网格扫描 | 联盟/部落坐骑、三冠军落马、践踏后重登；新版观察范围和分配与旧 80 yd 最近目标不同 |
| `src/Ai/Dungeon/TOC/TOCActions.cpp:约623`（块 5，原约695） | 039c537b / #2775：重写骑战移动/技能循环，真实冷却、冲锋拉距、绕行、践踏和重新上马 | 9b9bafa3：无法施法时骑入 Thrust 距离；f8f227df：8-30 yd 破盾分支 | 采用上游整套骑战 | 新版已包含目标选择、无目标退避和 Charge/Kite/Thrust 接近；不叠加旧 MoveTo。完整骑战源码核对与 origin/master 一致，仅文件末尾追加 Paletress 行为 | 新版优先 Charge 而非强制先破盾；UseFillers 的有效范围与旧 30 yd 不同，必须回归骑战耗时 |
| `src/Ai/Dungeon/TOC/TOCMultipliers.cpp:约22`（块 1，原约16） | 039c537b / #2775：骑战时仅准骑战移动，落马优先备用坐骑 | 647c9c66：Paletress 反盾且 Memory 存活时禁止继续打 boss | 合并为两个 multiplier | 两个机制属不同阶段，分别保留；恢复 GenericSpellActions.h 显式包含，满足上游删 include 后本地 CastSpellAction dynamic_cast 的完整类型要求 | 备用马是否阶段残留误封锁 Paletress；Memory 死亡后必须恢复打盾，不能永久停打 |
| `src/Ai/Dungeon/TOC/TOCMultipliers.h:约13`（块 1，原约10） | 039c537b / #2775：新增 ToCJoustMultiplier；9812a12e / #2846：botAI 命名 | 647c9c66：新增 PaletressShieldMultiplier | 合并类声明 | 两个类都保留，去掉旧 tocMultiplier 注释壳，构造器统一 botAI；与 cpp 实现和 strategy 注册逐项核对 | 不能漏声明或保留重复 include/失效类壳 |
| `src/Ai/Dungeon/TOC/TOCStrategy.cpp:约27`（块 1，原约33） | 039c537b / #2775：注册 ToCJoustMultiplier | 647c9c66：注册 PaletressShieldMultiplier；c88c9d6d：旧独立践踏触发链 | 合并注册并删除重复践踏调度 | 两个 multiplier 同时安装；践踏完全由新版 mounted 承担，Paletress trigger/action 保留，重复头文件去重 | 检查骑战到 Eadric/Paletress 的阶段转换与不同引擎 |
| `src/Ai/Dungeon/UK/UKTriggers.cpp:约102`（块 1，原约105） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | ba81c989 / c23bd70e / 22c1beab：不死形态/ROOT 限定的非坦 Smash 与斧头规避 | 合并，以我们的机制条件为准 | 上游在此仅静态调用改名，原版反向坦克判断不能恢复；保留 boss 存在、非坦、不死形态、ROOT 四项门禁 | 普通/英雄、不死阶段、Smash 后接 Roar、斧头规避 |
| `src/Ai/Dungeon/UK/UKTriggers.cpp:约141`（块 2，原约156） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 689af3d2 / baaf5143：近战背后/边界净空，远程用距离；4eade4b7：散开落点 LOS 与侧移恢复 | 合并，以我们的角色/LOS 分工为准 | 保留 NotBehind 的当前目标/非坦非治疗/近战限制，以及 RangedClearance/Spread/LOS 辅助与触发器全部函数；全部静态角色调用迁移为 PlayerbotAI:: | 后排不可被拉进 10 yd 锥形区；柱子断视线、主坦阵亡后锚点、近战 boundary 半径 |
| `src/Ai/Dungeon/UP/UPActions.cpp:约82`（块 1，原约98） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 0644accc：坦克不躲 Skadi 旋风，防止拖离队伍并跌落平台 | 合并，删除旧坦克后退分支 | 保留函数前置坦克 return false；采用 ours 的空冲突段，不能引入上游残留的开大括号/重复坦克分支；非坦原逻辑保留 | Skadi 落地远程嘲讽、坦克原地承受旋风、非坦退出范围、平台边缘 |
| `src/Ai/Raid/Naxx/Action/NaxxActions_Gluth.cpp:约36`（块 1，原约36） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 633f2949：双坦按实际 victim 分工，准备接手者也选 Gluth | 合并，以动态分工为准 | 保留 helper 两种模式及 SwapPending，不恢复固定主坦/一副坦判定；其 helper 中静态 API 已适配上游 | 双坦 5 层换坦、boss 切换 victim 的瞬间、坦克死亡 |
| `src/Ai/Raid/Naxx/Action/NaxxActions_Gluth.cpp:约38`（块 2，原约44） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 633f2949：双坦中未扛 Gluth 的坦克拉僵尸，拾取半径 30 yd | 合并，以动态分工为准 | 保留 IsZombieTank 和 TwoTankRotation 的拾取范围；三坦时仍走上游旧三坦分配 | 僵尸 pickup、两坦/三坦切换、非坦不能接僵尸 |
| `src/Ai/Raid/Naxx/Action/NaxxActions_Gluth.cpp:约98`（块 3，原约110） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 633f2949：换坦前走入嘲讽距离；双坦采用远端 boss 站位 | 合并，以动态分工为准 | 保留 SwapPending 的 MoveNear 与 IsGluthTank 站位分支，不恢复固定坦克条件 | 嘲讽 20/15 yd 距离、站位与僵尸出生点间距 |
| `src/Ai/Raid/Naxx/Action/NaxxActions_Gluth.cpp:约135`（块 4，原约151） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 633f2949：双坦僵尸风筝环加大、Decimate 前集合 | 合并，以动态分工为准 | 保留 IsZombieTank 动态站位分支和既有 Decimate 处理，三坦模式不受影响 | 僵尸绕圈、Decimate 前后、拾取与换坦动作竞争 |
| `src/Ai/Raid/Naxx/NaxxMultipliers.cpp:约414`（块 1，原约413） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 633f2949：任何坦克持有 5 层及以上 Mortal Wound 时不再嘲讽，包括 Righteous Defense | 合并，以层数门禁为准 | 仅采用上游静态调用写法，不能恢复永久禁止主坦嘲讽；保留所有 taunt 类型的枚举 | 旧主坦 debuff 清掉后可接回，5 层时不能抢回；双坦/三坦 |
| `src/Ai/Raid/Naxx/NaxxTriggers.cpp:约155`（块 1，原约160） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 633f2949：双坦 SwapPending，其他模式沿用第一副坦接手 | 合并 | 先按 TwoTankRotation 使用 SwapPending，再用上游 IsAssistTankOfIndex 静态写法保留三坦路径 | Gluth 专用 taunt spell 可独立于通用 lose aggro 触发；5 层/0 层边界 |
| `src/Bot/Factory/AiFactory.cpp:约326`（块 1，原约326） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | e873b228：可选让无真人 master 的机器人也启用避 AOE | 合并 | AutoAvoidAoe 总开关仍有效；HasGameClientMaster 或 AutoAvoidAoeWithoutMaster 为真才添加；本地选项依旧默认 false | 默认关闭完全保持上游；开启后的 AK 火球与战术移动竞争 |
| `src/Bot/Factory/AiFactory.cpp:约375`（块 2，原约393） | 25b16303 / #2836：默认职业策略命名对齐；7fa0623c / #2800：工厂新增 reaction engine；本块仅空白边界 | 410f8ffc / dad73387：按近战/DK 队友选择大地图腾，新增 shaman 局部作用域 | 保留我们的闭合大括号 | 局部 earthTotem 变量仍在 switch case 中，必须保留作用域结束；接受周围上游默认策略和 reaction 工厂改动 | DK 入组前后初始化、元素/恢复/增强三分支与互斥图腾 |
| `src/Bot/PlayerbotAI.cpp:约4088`（块 1，原约4087） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 0596d3c1：用 SpellInfo 检查移动，prepare 前释放未拥有的 Spell，不先 cancel | 合并 | 保留 TryYieldMovementForCast 的所有权边界；延迟字段改 ReactDelay，未 prepare 的对象直接 delete | 定位移动让路、逃命/战术移动不让路、车辆独立施法 |
| `src/Bot/PlayerbotAI.cpp:约4108`（块 2，原约4117） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 0596d3c1：启用 prepare 错误结果码日志，区分 FAILED 与 IMPOSSIBLE | 合并 | 保留静态 uint32 结果码和日志门禁，仅改 LogInGroupOnly 成员名 | 无蓝/移动/LOS 失败的日志归因与日志量 |
| `src/Bot/PlayerbotAI.cpp:约4299`（块 3，原约4325） | ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 0596d3c1：地面重载移动闸必须在 prepare 前，防止 SpellEvent 重复释放 | 合并 | 保留 prepare 前闸、直接 delete 未 prepare 对象；不把 cancel/释放移回 prepare 之后 | AOE/地面法术移动中失败、不中断保命移动 |
| `src/Bot/PlayerbotAI.cpp:约4308`（块 4，原约4340） | 81c0516b / #2807：地面重载早退开锁/剥皮并移除死代码；ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 0596d3c1：地面重载 prepare 返回码日志 | 合并 | 保留唯一一次 prepare 和失败日志；采用上游 HasEffect 早退并删除 prepare 后的旧 loot/cancel/delete 分支。读取当前 core Spell.cpp 的 SpellEvent 注册确认生命周期 | 地面施法仍保留原有“prepare 失败但返回 true”契约，未顺手改接口；需验证无重复释放 |
| `src/PlayerbotAIConfig.cpp:约170`（块 1，原约164） | ed54b459 / #2854：所有配置键 Playerbots.* / 成员改名；32ca30a9 / #2785：增加任务 NPC 传送概率 | e873b228：无 master 避 AOE 的显式开关 | 合并 | 采用上游整段加载和 ProbTeleToQuestGivers，插入 AutoAvoidAoeWithoutMaster；保持默认 false，模板与工厂一致 | 现有部署配置必须迁移新前缀，否则静默回默认值；不修改用户运行配置 |
| `src/PlayerbotAIConfig.cpp:约818`（块 2，原约911） | ed54b459 / #2854：ExcludedHunterPetFamilies 与配置前缀改名 | f0868e0d：路线加载；2fb7d2b2：区域触发仿真；9fdc5786：重力仿真 | 合并 | 路线/区域索引加载和两个可选开关全部保留；四个本地成员/键也遵循上游命名，排除猎人宠物族只加载一次 | 启动/重载路线、区域入口、空中落地；三个 opt-in 布尔项默认 false |
| `src/PlayerbotAIConfig.h:约129`（块 1，原约110） | ed54b459 / #2854：成员改名；32ca30a9 / #2785 与 c8bc97c5 / #2881：任务 NPC 概率/LFG 扩展字段 | e873b228 / f0868e0d / 2fb7d2b2 / 9fdc5786：四个本地配置成员 | 合并声明并适配所有必要调用点 | 以上游字段布局为底，加 AutoAvoidAoeWithoutMaster、DungeonRouteDir、EmulateAreaTriggers、EmulateGravity；无旧小写成员可执行引用遗留 | 配置模板、加载、工厂、tick、路线命令的名称一致性；外部维护脚本的新前缀迁移 |
| `src/Script/PlayerbotCommandScript.cpp:约9`（块 1，原约9） | ef208b86 / #2920：exec/inspect 命令需要 ChatCommandTags；ed54b459 / #2854：配置成员 UpperCamelCase，静态工具显式用 PlayerbotAI:: | 61948a16：routes reload 需要 DungeonRouteMgr/PlayerbotAIConfig | 合并包含项 | 保留双方头文件、命令注册和实现，路线配置访问改为 DungeonRouteDir | routes reload、exec/inspect 参数和权限；路线加载仍要在无运行时并发修改条件下使用 |

## 必要的非冲突文件适配

以下是本轮额外修改的 17 个文件。配置字段改名只改必要的调用点，没有重做 ai/botAI 改名或覆盖已暂存文件；索引本身完全未变。

- `conf/playerbots.conf.dist`：四个本地键改成 `Playerbots.*`，默认值保留。
- `src/Ai/Base/Actions/DungeonRunActions.cpp`、`RtiAction.cpp`，`src/Ai/Base/Actions/QuestAction.cpp`：分别适配 ReactDelay、LogInGroupOnly、SyncQuestWithPlayer。
- `src/Ai/Base/Strategy/CrowdControlProtectionMultiplier.cpp`：适配 LogInGroupOnly。
- `src/Ai/Base/Value/PartyMemberToResurrect.cpp`、`PartyMemberValue.cpp`：适配 SpellDistance。
- `src/Ai/Class/Rogue/Strategy/GenericRogueStrategy.cpp`：公共 InitTriggers 加一次 opener 嫁祸，RogueAoeStrategy 保留刀扇 28。
- `src/Ai/Dungeon/AN/ANActions.cpp`、`HoR/HoRActions.cpp`、`OC/OCActions.cpp`：只适配 LogInGroupOnly。
- `src/Ai/Dungeon/UK/UKActions.cpp`：适配 HealDistance / SpellDistance，并清除文件末尾已有的额外空行，使全仓 codestyle 通过。
- `src/Ai/Dungeon/TOC/TOCActions.h`、`TOCActionContext.h`、`TOCTriggers.cpp`、`TOCTriggers.h`、`TOCTriggerContext.h`：去掉被上游 mounted 流程替代的旧践踏类、扫描、常量和注册，Paletress 内容保留。

## 非冲突但可能影响本地修复的上游改动（按风险排序，13 条）

下列针对自动合并成功的代码区域及共享依赖，并非尚未消解的冲突。仅静态分析，回归点是建议验证的交互；未确认发生的新缺陷不会写成已发生。

1. **高：ReactionEngine 与喝水/战斗引擎同步。** `7fa0623c / #2800`、`1c6cf8f2 / #2918`，`PlayerbotAI::UpdateAI`、`Engine::ListenAndExecute`、`ReactionEngine`：战斗翻转重置 attackers 缓存、唤醒主 AI，并在主 AI 的延迟检查前运行 reaction。与我们的 `fcaf118f` 喝水遇袭站起、`4511b131/e3c31f6e` 仅有可见 attackers 时进入战斗引擎相交。已查 `SetActionDuration(Action const*)` 声明/定义/引擎调用一致，且 reaction 会应用当前主引擎 multipliers；不能据此认定所有时序已验证。回归：治疗喝水时自己受击/队友受击、门后无 LOS 的拉怪、长读条中的战斗翻转，避免唤醒后仍坐着或在两引擎间反复切换。
2. **高：headless 与默认击退。** `1e5add88 / #2792`，`PlayerbotAI::HandleBotOutgoingPacket` 和 session 接口：改用 `MoveKnockbackFrom(..., true)` / `IsHeadless()`。与 `9fdc5786` 及后续本地 UpdateGravity / fall flags / navmesh 地面恢复相交。回归 Nexus Telestra 击飞、AN 落水、AK 高台、UK 楼层，确认核心默认击退与本地重力仿真不重复驱动或过早清除 falling。需要匹配的 custom core。
3. **高：全局配置键迁移。** `ed54b459 / #2854`：全部 `AiPlayerbot.*` 改成 `Playerbots.*`，无旧键兼容层；模板自动合并原先留下本地四个旧键，本轮已适配。代码静态一致不等于服务器使用了新值。回归前必须迁移实际运行配置、启动注入和外部测试脚本，否则路线、重力、无 master 避 AOE、难度/装备/cheat 基线可能静默回默认。当前任务没有修改任何部署配置。
4. **高：RTI / AOE 动态排除。** `0d53076d / #2912`，`TargetValue::FindTarget`、`HasEnoughAoeTargets`、DpsTarget/TankTarget/RtiTarget：排除集合改由调用侧显式传入，并影响 AOE 人数。与本地 `000c1bc3/26d2ec50` TrashCc、击杀顺序、boss 召唤物豁免相交。已查新签名保留默认空集合，现有一参数 CC/LeastHp 调用仍合法，DPS/Tank 显式传 exclusions。回归 AK 羊/闷棍/束缚、AN 群攻阈值、Jedoga 志愿者和 PoS 埋伏，确认不打破控制也不把必须打的召唤物过滤掉。
5. **中高：拾取目标与客户端交互。** `aa5b17a1 / #2915`、`81c0516b / #2807`、`e4236222 / #2886`，LootAction/MoveToLoot/OpenLoot/LootObjectStack：目标重选、距离、替代开锁、5 s 无进度/10 s watchdog 和最长 16 s backoff 改动均自动合并。与 `84f9ed60` 的群体战斗禁拾取、`fcaf118f` 的非坦不开怪和喝水唤醒相交。回归开箱、尸体切换、stay、治疗自身脱战但主坦仍战斗；不要仅凭 LootAvailable 的门禁假定所有已有拾取路径都受同一限制。
6. **中高：职业默认策略与治疗身份。** `25b16303 / #2836` 改默认 `disc/prot/holy/ret` 等命名并分开牧师 Holy DPS；`6f181614 / #2973` 移除 offheal ret 的 HEAL 类型。与本地补疗、治疗 LOS 接近、自疗优先和按角色处理 boss 机制相交。已查工厂使用的新名字有 creators，牧师/圣骑 heal 别名仍存在。回归戒律/神圣治疗、惩戒补疗及角色判断，外部保存策略字符串也需核对。
7. **中：护旗优先权与自疗。** `a1d2b36c / #2893` 在未冲突的 PartyMemberToHeal 评分里给低血旗手减 15 分并检查 map/range，最终 return 的冲突已处理。我们 `20e3e2b0` 的最终自疗选择仍可能覆盖“旗手尚高于 LowHealth”的优先分；这是保留的本地自保规则，并非不小心丢失上游评分。回归治疗自身 45%-65% 且旗手 45%-65% 的 WSG；WotLK 副本不走旗手分支。
8. **中：装备评分和装备上限。** `60cc3f30 / #2868`、`8b0ee3e2 / #2947`、`55e0c6f9 / #2924`，StatsCollector/StatsWeightCalculator/PlayerbotFactory：新增光环/附魔/等级缩放/真实套装收益与分数上限选装。相同 ilvl/gear score 配置不再保证与本地历史 run 相同装备。回归通关前固定 roster 和实际装备快照；不能把旧 run 的胜率直接当作合并后收益。
9. **中：小目标读条乘子。** `9e8ceed9 / #2839`，CastTimeMultiplier：目标血量先转 float 再换算毫秒，避免原整数乘法溢出。与本地移动让读条和裂隙/小怪输出窗口相交；保留上游 bugfix。回归短命小怪、裂隙、治疗/驱散分支的读条选择与 pmon，不能再用旧溢出行为解释 relevance。
10. **中：恢复德预铺 HoT/树形态。** `552069b0 / #2845`：预铺 HoT 候选进入缓存值并检查 LOS，树形态策略减少重复切换。与本地独立 no-LOS 治疗接近/全血移除 Dred 流血相交。回归断视线恢复德和 Dred 的强制治满，确认预铺路径不吞掉治疗移动机会；不把预铺值的 LOS 过滤扩展到我们的 no-LOS 接近值。
11. **中低：物品保留与补给。** `1f9dd40c / #2948` 仅保留职业施法材料和最佳毒药；`9b2214e0 / #2894` 把 energize 药剂缓存限制为法力药剂。与我们的正常规则/no-cheat 副本、盗贼毒药和 `fcaf118f` 真正回蓝食物选择相交。回归持有材料、施毒、缺水/有奶酪、法力药剂实际补给，避免物品准备阶段变化干扰行为对照。
12. **中低：共享目标有效性与被控制敌人。** `c2f48194 / #2855` 在 InvalidTargetValue 中允许被魅惑的敌方单位（仅过滤己方被控玩家），扩展 BG 玩家 attackers，并禁止对玩家进行纯威胁操作。NPC/车辆共享校验路径与本地 Oculus 载具施法/不主动开怪门禁相交；BG 扩展本身有 InBattleground 门禁。回归 OC 敌对/友方载具选取、正常副本嘲讽与 CC，不把玩家目标的无仇恨规则套到副本 NPC。
13. **低：骑乘技能约束。** `bf88be3c / #2884`，CheckMountStateAction/PlayerbotFactory：常规坐骑按 Riding 实际技能过滤。与我们正常规则整本移动及移动让位给上马相交。回归无 Riding/已有 Riding 的普通坐骑；TOC 任务马和 OC 龙是车辆流程，不能凭普通坐骑检查推定它们的乘坐行为。

## 静态验证与边界

- `python3 apps/codestyle/codestyle-cpp.py`：最终全部 Passed。初次发现 UKActions 尾部空行和 NexActions include 后连续空行，已在本轮涉及的文件修正。
- `git diff --check`：通过，输出为空；没有使用 `--cached --check` 去评价用户已暂存的整批合并。
- `python3 /tmp/pb-sync/verify.py`：通过。检查全部 C++ 源文件冲突标记、可执行的旧小写配置引用和删除符号；校验本轮触及的 C++ 括号/制表符/末尾换行、17 个相关 creator 名、TOC 骑战与上游一致、两个 multiplier 声明/实现/安装、Rogue 节点唯一、地面施法 prepare 次序/唯一调用/其后无 delete、四个本地配置的声明/加载/模板，以及索引完全未变。它是源码一致性检查，不是 C++ 编译或运行时测试。
- grep 已逐项查 `RecordLastMovement / StepTowardsNavmesh / SearchForBestPath`、施法重载/移动让路、Gluth helper/触发器/taunt 注册、UK trigger/action 注册、被删 Flee/Panic/践踏链和 Rogue 新归属。上游 `TargetValue::FindTarget` / `SetActionDuration` 签名的调用点也已查。
- `clang-format --dry-run --Werror ...`：**未执行成功**，命令不可用（`command not found: clang-format`，标准 LLVM/Xcode/本地 bin 路径也未找到）。对本轮新产生的 diff 行手动检查 4 空格、120 列、无 tab/尾随空白；保留的既有代码未全量重排。格式检查日志见 `clang-format.log`。
- **未 configure、未编译、未提交/暂存、未运行游戏回归和 pmon。** 因用户明确禁止编译，不能宣称实际可编译或已通关；符号 grep 不能证明 C++ 模板/完整类型或运行时语义完全正确。
- 经验检索工具被自动审批拒绝（需要审批但策略为 never），没有将未获取的经验当依据；本地 Git 历史和源码分析正常完成。

## 需要人工复核的块（交付后，非残留冲突）

1. **`src/Bot/PlayerbotAI.cpp`，块 1-4**：两种 CastSpell 重载的所有权、移动让路和错误日志。尤其地面法术 prepare 失败仍返回 true 是保留的旧接口契约；匹配 custom core 的 SpellEvent 生命周期、开锁走 Unit 重载、reaction 时序都需实机核对。
2. **`src/Ai/Base/Actions/MovementActions.cpp`，块 1-4**：车辆/直接/寻路三种路径均记录 MovementIntent/issuer；楼层守卫、无 navmesh 回退、落水和真实斜坡需逐场景验证并量 pmon。没有用上游普通 LastMovement.Set 覆盖本地修复。
3. **`src/PlayerbotAIConfig.h` 块 1；`src/PlayerbotAIConfig.cpp` 块 1-2**：成员、四个本地键、模板、实际部署配置和测试脚本统一新前缀；上游新 ProbTeleToQuestGivers / RandomBotJoinLfgOutleveledExpansion 字段已保留。旧前缀不会自动兼容，三个本地布尔选项仍默认 false。
4. **`src/Ai/Dungeon/TOC/TOCMultipliers.cpp` 块 1，连同 `.h`/`TOCStrategy.cpp` 各块 1**：同时启用 joust 和 Paletress；备用马在阶段外是否存在而导致无载具角色被封锁，需要实机核对。Memory 判据仍是“另一存活交战敌人”，不是严格 entry 白名单，属于原本地近似；本轮没有未经验证收窄其条件。Memory 死后必须重新攻击 boss 打破盾。
5. **`src/Ai/Dungeon/TOC/TOCActions.cpp`，块 1-5**：完整选择上游骑战，移除本地重复践踏；需要确认真实技能冷却、破盾/冲锋次序、6-8 yd 死区、25-30 yd 射程差、骑手分配、阵营坐骑和三冠军同时落马。源码覆盖了同类失败模式，但不等价于本地 f8f227df 的强制先破盾政策，故明确列为人工复核。
6. **`src/Ai/Dungeon/UP/UPActions.cpp`，块 1**：坦克承受 Skadi 旋风、落地远程接怪，非坦退出范围；确认正常装备下坦克可承受且不会被共享避 AOE 再拉走。移除旧大括号/坦克后退分支已做结构检查。
7. **`src/Ai/Dungeon/UK/UKTriggers.cpp`，块 1-2**：不死阶段/ROOT/non-tank 条件方向、近战背后与边界净空、后排 10 yd 以外、散开与 LOS 侧移交互。要求实机含坦克死亡后的锚点回退。
8. **`src/Ai/Raid/Naxx/Action/NaxxActions_Gluth.cpp`，块 1-4；`NaxxMultipliers.cpp`/`NaxxTriggers.cpp` 各块 1**：两坦/三坦、死亡接手、5 层与新坦 0 层、追僵尸到嘲讽范围、Decimate 时序。通用副坦不抢怪与专用换坦链代码独立，仍需测实际 action relevance 竞争。
9. **`src/Ai/Base/Trigger/GenericTriggers.cpp`，块 1**：玩家无威胁、Patchwerk 副坦不抢、主坦死亡后接管，与 Gluth/其他 raid 的专用 taunt 行为。
10. **`src/Ai/Base/Trigger/LootTriggers.cpp`，块 1**：治疗自己的 combat flag 已清而全队仍战斗；需要同时检查 Loot/MoveToLoot/OpenLoot，不把一个 trigger 的门禁当作所有拾取路径的证明。保留的 group scan 和上游 all-targets 网格搜索均未测 pmon。
11. **`src/Ai/Base/Value/PartyMemberToHeal.cpp`，块 1**：自疗优先与 WSG 护旗评分交互，副本自疗边界与 no-LOS 接近。按当前保留规则，不危险的旗手可以被自疗抢占，这是有意取舍但本轮没有战场回归。
12. **两份 Rogue 专精文件各块 1 + `GenericRogueStrategy.cpp`**：公共嫁祸移入基类、刀扇 28 移入 aoe，无重复节点；默认配置覆盖完整，手动禁 aoe 的刺杀行为与原本地重复节点不同。
13. **`src/Script/PlayerbotCommandScript.cpp` 块 1**：routes reload 与 exec/inspect 共存已静态核对；路线容器的 reload 并发安全没有在本轮引入新保护，也没有通过运行验证。生产中在无路线运行时操作，是否需要另外改造由实际线程证据决定。

无未解决标记或待选边的块；以上项目是需要人工确认的行为/部署/回归风险。没有用“能 grep 到符号”代替编译保证或实机结果。
