# 奉献自身范围门槛局部修复候选

**后续已按明确授权完成21项C++边界测试、四线程构建和唯一run2505。31次真实施放中6次覆盖旧门槛拒绝窗口；本场路线停滞aborted，八库已收尾。见[实测与限制](brann-checkpoint/FINDINGS.md)。以下保留候选阶段定义。**

2026-11-12。用户授权先局部修奉献门槛，保持苦修和移动优先级。本轮完成代码、静态校验和可审阅测试候选；**没有编译、没有执行C++测试或启动新检查点**。固定整本仍4/5，最新已测版本仍是run2504只读诊断版。run2504的合盖睡眠后终态不计正常策略胜负，其[睡眠前机制证据](../tribunal-consecration-position-2026-11-11/brann-checkpoint/FINDINGS.md)用于本次修复。

## 最终行为

只改mod-playerbots的`PaladinActions.h`和`PaladinActions.cpp`，将奉献的宏声明展开为独立动作，保留原名称、构造参数和`CastMeleeSpellAction`继承，只覆盖目标名与`isUseful()`。

- 施法目标由`current target`改为`self target`，符合奉献以施法者为中心的范围效果；空当前目标不再先行阻断自身施法。
- 绕过共享`CastMeleeSpellAction::isUseful()`的当前目标贴身条件，仍首先执行`CastSpellAction::isUseful()`，保留载具、目标世界/地图和`spell cast useful`等检查。
- 从当前实际等级的SpellInfo读取主效果半径，使用`CalcRadius(bot)`，不硬编码近战5码或固定8码。缺法术数据、半径≤0时拒绝。
- 先检查当前目标，再检查现有缓存`attackers`中的敌人。必须存活、在同一实例/相位、中心距在自身效果半径内、可攻击、视线通，并通过原`CanStartAttack(enemy)`接战守卫。
- 缓存里的非当前目标必须已经处于战斗，避免仅因附近未接战怪被列入优先列表就触发新拉怪。当前目标仍允许原接战守卫认可的主动起手，保留原正常起手路径。
- `isPossible()`和`Execute()`不覆盖，沿用原`CanCastSpell`和正常`CastSpell`：失控、引导、冷却、GCD、资源等仍由原路径检查。没有提前制造法术、额外严格检查或资源消耗。

当当前目标在8.830码外、另一只正在打牧师的护卫在1.775码内时，奉献现在可继续进入后续施法检查；原6.611/6.654码同一护卫窗口也可进入评估。**这仍是候选行为，尚未证明实际施放、仇恨接手或通关收益。**

保留`CastMeleeSpellAction`继承有具体兼容性原因：BT主坦阶段乘子和Naxx Heigan乘子按该基类识别动作，直接换成普通`CastSpellAction`会改变它们的分类。MC/ICC及EncounterHelpers对`CastConsecrationAction`的类型匹配也保持原状。CrowdControlProtectionMultiplier仍按奉献的真实法术和缓存敌人/控制图标保护控制目标；动作目标改为自身后，没有把附近受控敌人当作直接目标豁免。

现有tank/ret/offheal/generic策略均复用原`consecration`注册，不改触发器、队列权重、工厂或角色配置。该职业动作会影响各系圣骑士，不限HoS坦克；后续验证须留意正常起手、无当前目标、团控和其他机制乘子。共享近战动作、GenericSpellActions.cpp既存观测、HoS凝视/交怪代码、苦修和所有移动优先级均未改变。

## 观测与成本

保留run2504既有TRACE，新增局部`tribunal-consecration-range`记录最终范围判断：useful、radius、选中合法敌人、原当前目标、实际`target_value`。仍受既有HoS战斗坦克/TRACE开关保护。父类`tribunal-consecration ... useful passed`只表示父级通过，新行表示局部最终判断；后续实际施法/命中仍以原生事件为准。

没有新增世界网格扫描：候选先过父类检查，再看当前目标，必要时遍历现有1秒缓存`attackers`，首个合法敌人即返回。没有跨tick原始指针或同步数据库调用。缓存未及时包含刚刷新的其他敌人时仍可能等待下一次刷新；本轮不扩大到共享选敌或缓存频率修复。自身中心距判断偏保守，不声称重现核心所有碰撞体和动态区域目标条件。

## 验证与复核

- [check.py](check.py)已运行通过：[static-checks.json](static-checks.json)记录只有两份Paladin源码变化，其余受跟踪源码指纹保持原状；原注册、近战分类、父级usefulness与继承的施法/执行路径均保留。
- 读取全部8级奉献本地DBC：主效果均为施法者中心目的地、范围索引1、半径索引14（基础8码）。代码用当前SpellInfo的实际半径，保留技能修改空间。
- run2504三处睡眠前的候选敌人距离均满足新自身范围条件。173/197为当前目标；194虽非当前目标，前一毫秒的原嘲讽TRACE明确`listed=true`，在既有队伍attackers缓存内。该复算只验证已观测几何，不能替代执行C++和实战。
- module原`python3 apps/codestyle/codestyle-cpp.py`全量通过，`git diff --check`通过。两文件整文件clang-format仍有存量警告：h为13→13、cpp为193→193；完整格式化差异不覆盖本轮新增行。[格式结果](format-checks.json)。
- 本轮[两文件差异](candidate.diff)、[变更前状态/四库信息](before-state.json)、两份before源码均已归档，不混入此前17文件本地候选。没有新依赖、SQL、配置或动作名。
- [consecration-action-test.cpp](consecration-action-test.cpp)从真实类声明和真实`isUseful()`方法生成，准备21项隔离C++边界检查：三个历史距离、半径边界、空当前目标、未知GUID、未接战邻怪/合法起手、接战拒绝、死亡、离图、不同地图/相位、不可攻击、无视线、父级拒绝、缺法术数据、零/修改半径。**尚未编译或执行**；使用engine doubles，不是核心集成测试。

本轮检查可复核代码分支和几何，不宣称已经完成正常性能或玩法回归验收。正式PR式的固定commit审查未执行，保留四库既存未提交改动；不将混合候选打包成已验证修复提交。

## 下一项

本节为运行前计划；后续已明确授权并执行C++边界测试、`MTHREADS=4`增量编译和唯一一场realm1原布莱恩检查点run2505，本轮授权已用完。运行要求为：保持开盖，避免上轮的合盖睡眠污染。冻结新binary并与run2504核对原输入、五份阵容、Heroic/cheat0/路线，不同时更改交怪落点或移动优先级。

重点采样`target_value="self target"`、`tribunal-consecration-range useful=true`、原当前目标超近战/为空时的真实48819施放、对应护卫实际伤害及随后受害者。记录冷却/GCD/控制/资源拒绝与正常起手/控制保护。只见useful=true或possible=true不算施放，实际伤害也不能单独等同接手；需要观察护卫改追坦克及持续攻击对象。结果稳定后再安排固定五场原入口回归，当前不扩大本轮授权。
