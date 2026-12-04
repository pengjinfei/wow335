# 四线程构建通过；Tribunal零死亡，整场被重置中断

2026-11-13。用户授权的四线程worldserver构建和唯一realm1原Brann检查点均已执行并收尾，未补跑。**Tribunal零死亡并完成正常离场；整场900.422秒因全员存活传出副本而中断，不能记为战斗团灭或整本通关。** 原始数据库`wipe`保留，项目统计将整场终态标为环境中断；原入口旧批次3/5不变。

[预声明计划](PLAN.md) · [构建核验](build-verification.json) · [场次](run.json) · [终态审计](termination-audit.json) · [独立收尾](final-verification.json)

## 构建与基线

现有构建树使用`MTHREADS=4`、`--parallel 4`、兼容SDK26.5、`CCACHE_DISABLE=1`，19秒完成worldserver目标，无error行。新二进制另存`ws-hos-hor-useful-1113`，SHA-256 `b2e9b256172a8674eeb94c881cd67a3f3a7608a0fcae7efc0b83af2ff0ce11a2`，符号表有`CastHandOfReckoningAction::isUseful()`；实际运行PID/打开的可执行文件另行核对。未install或覆盖旧冻结二进制，35配置在构建前后保持原值。

唯一行为变量仍为PaladinActions.h/cpp的7行实时isUseful守卫；全部既存混合改动保留。本轮未再改产品源码、未新增提交。72项冻结输入在收尾时一致。五份阵容指纹匹配run2506、effective cheats全0，Heroic与原场景`heroic-hos-run-from-brann-h5g`不变。

复用旧单场控制器的正常编排与终态逻辑，新包装器仅调整输出、二进制及指纹来源；旧控制器未改。只读数据库连接器因项目未在IDE打开不可用，改用既有`codex_ro@127.0.0.1`客户端，仅SELECT。凭据正文从未进入归档。

## 场次和终态为何不能计策略失败

realm1 / run2508 / attempt1788429731，11:45:00派发一次`--attempts 1`，12:00:01数据库闭合：

| 项目 | 实际记录 |
|---|---|
| 数据库终态 | `wipe`，900422ms，deaths=1，`all members dead or left the instance` |
| 最后队伍状态 | 900383ms，5/5存活、全员脱战；五份resource均存活且满血 |
| 随后事件 | 900413–900414ms五人同步由map599传到map571，全部`alive=true` |
| 框架判定 | 900422ms命中“本场有过死亡且全员死亡/离图”分支 |
| 实际死亡 | 仅萨满696020ms死亡；698467ms自身施放21169，699299ms恢复存活样本 |
| 场景时限 | 实际加载并启动为4500000ms，不是900秒timeout |

五人传出先于框架收尾、解散和logout，也先于控制器在终态后发送的pmon/`server exit`命令，不能归因本轮控制器提前结束。原终态行和事件不改写。

**高度支持英雄本每日全局重置中断。** 实测正好跨本机12:00；事后`instance_reset`的map599/difficulty1已推进到2026-11-14 12:00，当前实例记录为空。配置`Instance.ResetTimeHour=4`；核心按epoch日界加4小时排重置，对应本机UTC+8的12:00。`InstanceSaveMgr::_ResetOrWarnAll`推进下一次重置并调用`InstanceMap::Reset(INSTANCE_RESET_GLOBAL)`，后者把未保留绑定的玩家立即`RepopAtGraveyard()`；该函数允许存活玩家，并正常传到墓地。此链与五人同步存活传出、随后836入图效果一致。[原生末段、数据库读数与源码快照](termination-audit.json) · [重置表采样](reset-audit.json)

没有直接记录Reset调用栈，因此原因按“时刻、计划和源码链共同强支持”陈述；**直接确定的是五人存活传出，而非五人战斗团灭。** 保留原`wipe`字段，在试验统计层排除整场胜负，不删除或放宽原wipeGone判据来换结果。

## 清算：方向性覆盖，严格验收仍有限

33只护卫中，清算62124有3次实际命中，施放判定附近均以非坦克为受害者，均有67485伤害1312，后续又采到攻击坦克。没有记录对已持有护卫施放清算的同类窗口。

| 护卫 | 62124命中 | 当时受害者 | 67485伤害 | 后续首次坦克受害者样本 |
|---|---:|---|---:|---:|
| 175 | 340369ms | 法师 | 1312 | 341011ms |
| 191 | 385254ms | 法师 | 1312 | 385811ms |
| 197 | 411650ms | 盗贼 | 1312 | 411853ms |

全场坦克清算`USELESS`原始动作行5条，其中两段相邻锚点区间含“current=护卫、victim=坦克”的样本，邻近RD判定所记HoR冷却仍0：

- 318364–319006ms区间内，318527ms护卫174已攻击坦克。
- 508539–509057ms区间内，508581ms护卫243已攻击坦克。

这些支持“提案过时后跳过、仍能对真正攻击队友的目标正常施放”的方向；但是USELESS行没有自身app_ms和拒绝reason，原父级也可返回USELESS。**不能把附近样本直接当作该分支精确触发帧，也不能凭这一场宣称已证明节省冷却的净生存收益。** 另外3条USELESS不强行归为护卫守卫。[代表窗口与冷却原文](representative-hor-windows.json) · [全部USELESS区间](hor-useless-windows.json) · [完整清算分析](hor-analysis.json) · [逐护卫链](guard-chains.json.gz)

原run2506同口径复算为6次护卫清算，其中1次判定同帧已持有、0条USELESS；本场为3次、0次同类已持有、5条USELESS。这是单次不同实战过程的描述，不是稳定性A/B收益。[复算自检](analyzer-selfcheck.json)

## 阶段、恢复与性能边界

正常Brann离场对话有独立日志行，时间由相邻锚点保守界定在611677–640419ms，区间内外此前均无成员死亡。第一条死亡在696020ms后段静态怪群，不混作Tribunal失败；其后萨满21169自行恢复。最后路线进度2089、五人满血脱战，Sjonnir完成未覆盖。

普通治疗局部移动启动3次，2次在观察窗内有存活到点样本并有后续主坦实际治疗；另1次缺合格到点样本，不称导航失败。末点危险源最近14.388码，仅为派发帧测量。保留既有治疗/凝视方案，不新增权重调整。[移动覆盖](movement-coverage.json)

pmon中清算Action执行26次（包含静态怪，非仅护卫），总2406µs、最高181µs；该计量不单独覆盖新isUseful的开销，不宣称与旧版性能等价。原生事件最大相邻间隔832ms，运行窗口无Sleep/Wake/DarkWake。[pmon](pmon-focus.json) · [睡眠审计](system-sleep-audit.json)

正常pull调用链和无受害者边界已有静态/实际方法测试；本场没有把某次原生起手清算与专用pull路径精确配对，不将路线推进冒充完整pull分支验收。

## 收尾及下一步

独立核验八库未闭合均0，无本轮服务器/relay/caffeinate或监听；35配置、原pmon恢复，72冻结输入无漂移，控制器与PLAN保持执行时指纹。私有凭据/配置备份/FIFO已删除，既有用户进程未处理；没有补跑。

**本轮授权已完成并用完。** 下一场可复用当前二进制，无需重编。启动前先只读检查`instance_reset`目标map/difficulty的下一次重置余量，至少覆盖场景时限及启动余量；避开重置窗口，不改服务器时间、重置计划或难度。待新单场授权后再验证；若需要严格区分守卫与父级拒绝，应先评审最小只读reason TRACE，不同改动不同时混入。
