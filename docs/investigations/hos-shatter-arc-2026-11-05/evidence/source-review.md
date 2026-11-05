# 源码复核（固定bba8a50f）

- 仅HoSActions.cpp既有ShatterSpreadAction，未改core/raidtest、共享移动/选敌/职业/配置/路线/SQL/fixture。原ground slam Trigger→getHandlers→shatter spread注册/调用链保持，无新名字、导出、缓存、跨tick指针或状态。
- 先计算原12方向，已有bestScore>currentScore则在进入第二组前退出，完整保留原接受目标；仅无改善时对原越界方向投影至bossRange内0.01。bossRange至少35、candidateDistance>bossRange才相除，避免零除。投影后的短步仍经原GetHeight上下限、当前间距严格改善、当前/活动spline统一评分和MoveTo守卫，不绕过CanMove/重复请求/等待/同层/导航检查。
- 范围与步长：沿原5码候选方向投影回范围内侧；108个半径35/36.3/55径向状态检查步长≤5码（浮点误差0.001），历史点最佳短步4.93码。实服日志两位小数校验允许0.03，不能把日志舍入误差当放宽真实门禁。正常击退/冰箱/减速/石化均不变，角色坦克早退保留。
- 成本：Trigger/Multiplier未动，无新增tick扫描。Action在原无改善时最多再考虑12个方向，只对越界候选做一次比例投影，复用5人缓存与原评分；增加地板/距离计算，未声称零开销。P1 Action311次/15518微秒、均值49.897、最大4622，含MoveTo/路径/日志；旧P2均值24.034但动作组成不同，不能归为因果性能对照。N1另收全量同口径pmon。
- 580真实函数体断言包含旧469契约、历史几何及缺失/过高地板3项、108径向状态；后者7个旧目标原样保留，89状态新增合法准入。地板替身只能检验门禁，不能证明旧场景新点可达。三个静态高度探针显示最佳点降1.08应拒绝，另两点降0.86/0.46，独立原生navmesh type0x01/2点路径闭合；原始命令/结果均归档。
- CPP linter/改动行格式/-j4构建通过；整文件baseline/current均42行相同既有诊断，未清理无关格式。无依赖、SQL或上游移植，无PR/推送。
- P1正常规则自然kill/0死，35条arc请求接受，28条之后2秒执行观测距请求点≤1码；治疗最大同次4,619。请求/抽样位置不等于每次安全抵达；最终固定五场整本仍须逐次死亡/伤害结算。

## 冰箱场的独立只读补核

本地Spell.dbc与SpellDuration.dbc证实45438正常持续10秒、AttributesEx=0x8000，不含0x10000的SPELL_ATTR1_IMMUNITY_TO_HOSTILE_AND_FRIENDLY_EFFECTS。当前core162f697b6的Unit::IgnoresSchoolImmunityFromFriendlyCaster/HasSchoolImmunityForMask会跳过不带该位的友方施法者学派免疫；Krystallus脚本由队员自己施放ShatterEffect，对队友造成伤害。因此即使冰箱仍在，也不能据此保证挡住友方碎裂。这是当前核心静态规则的解释，旧事件未采光环移除时间，不能证明致死tick冰箱光环必定仍在。本轮不修改核心免疫或取消保命技能，N1源码冻结。

## 最终N1复核（2026-11-06）

- 五场全部自然终态：1 kill/4 wipe（前置1、Krystallus1、Tribunal2），失败未替换。四场Krystallus暴露、三场完成，法师直接碎裂死亡0、治疗仍死一次，最高合并碎裂14,105；不验收安全散开，不宣称性能/胜率收益。
- 110条arc移动接受，85条之后2秒执行观测距请求≤1码。坦克散开接受0、236条非victim角色坦克保持、元素碎裂0。Action1751次/38126微秒、加权均值21.774、最大2274；前置wipe未观测Action性能，avg/max=null。
- 治疗失败现场记录了请求点与spline终点3.348码差，静态原生PathGenerator复现NORMAL仍偏3.4码；旧请求点评分不能保证真实落点同样安全。准备期其他运动/首轮间距不足也存在，未将一次偏差当完整wipe唯一因果。源代码全程冻结，后续按此独立候选继续，不热改或重跑替换本批失败。
- 全6条P1/N1报告重算、30份快照、32配置、源码blob/binary/路线、八库/端口/helper及无睡眠区间均通过。管理库仅提交此完整阶段及当前索引，已有混合改动保留；无在飞测试、MySQL保留。
