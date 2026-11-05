# 源码复核（固定8c8d5e27）

- 基线e72ee064；391ef267仅记录七种原召唤动作的识别与原返回值，D0自然闭合并逐blob映射；8c8d5e27为唯一行为候选。改动只有HoSMultipliers.cpp与HoSTriggers.h既有NPC枚举，HoSActions.cpp散开保持e72ee064原样。
- 调用链：wotlk-hos的InitMultipliers注册KrystallusMultiplier，Engine对isUseful动作先乘倍率，再isPossible/执行。两种萨满动作注册都构造fire elemental totem；D0与旧S1均有该动作OK及2894事件，不是未注册/别名漏禁。没有新动作/Trigger/策略名，不需注册/调用方/fixture/配置/导出更新。
- 原find target仅本人的ThreatenedByMe、按名称匹配，不能表示队伍已选中boss。D0在萨满本人combat=false、own_threatened=0时已选中27977且战斗引擎考虑自身目标召唤，旧倍率1。新分支只在原七种召唤名字中，读取已有current target，目标活着且entry27977则同样返回0；原find target命中仍0，其他普通怪/其他boss/无目标/已死目标不触发新增阻断。
- current target保存GUID、每次通过ObjectAccessor::GetUnit按bot所在Map解析，没有新增跨tick裸指针或共享状态。指针先检查再IsAlive/GetEntry；不写NPC/玩家属性、威胁、装备、难度或策略，不修改共享find target，也未以bot战斗标记作为必要条件。
- 原非召唤/移动分支保持：找不到原boss仍1；Ground Slam下普通移动0、ShatterSpread1，其他动作原倍率。尚未选中Krystallus时的预先召唤及已有召唤物不是本轮新分支覆盖，不能宣称所有宠物来源碎裂都被消除。
- 成本：HoS原find target每次调用仍沿既有实现；原无boss早退路径现在多一次7项固定set成员检查，仅匹配召唤时读取已有手动目标和记录INFO。没有新Trigger扫描/群组扫描/网格搜索/DB/配置读取，其他副本不注册该multiplier。D0 pmon 5949次/9015微秒，均值1.515微秒、最大3112微秒，含日志；候选按同口径自然回归再记录，不改BotActiveAlone等基线配置来制造可比性。
- 39个实际旧/当前函数体断言通过，覆盖七种召唤与识别空/当前目标/其他boss、本人combat=false、已死目标、攻击与移动边界；worldserver -j4与CPP linter/改动行格式/whitespace通过。两文件整文件dry-run仍有既有诊断（cpp基线54行→42行，header18→18），正文均对应未改语句，未扩大清理历史格式。
- SQL未改；模块无SQL linter，core入口会自动fetch origin/master，未运行该联网入口。没有上游移植，无新依赖，无PR或推送。实时回归严格使用原场景正常战斗、cheat0，原始死亡/失败均保留。

- F1终态复核：五场均自然kill；26次selected-boss/无本人匹配分支全部阻断，交战后2894与元素碎裂均0，前置正常召唤3次保留。F1 Krystallus共25202次/27965微秒，加权1.110微秒、单场0.956–1.469，最大2165；负载/组合不同，不宣称相对D0提速。治疗仍三场队友碎裂致死，安全间距另项；全部服务/helper及八库已闭合。
