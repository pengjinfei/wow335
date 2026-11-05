# 本轮整本观察口径

完整场景的CombatEventBus只订阅队员和最终boss Sjonnir。ShouldKeep(Death)只接受订阅实体作为死亡者，Spell/Damage只接受订阅实体为来源或目标。因此缺失Krystallus death不代表未击杀，目标为空的Krystallus 50827也会被过滤；不能将0计数当失败，也不能把路径投影along跳到回程段当通关。

本轮只读补核character_instance→instance.data，保留原始绑定/保存字符串及观察时间于n1-progress.jsonl。instance_halls_of_stone::WriteSaveDataMore在字符串末尾写Encounter[0..5]，halls_of_stone.h中0=Krystallus、1=Maiden、2=Tribunal、3=Sjonnir，DONE=3；Krystallus/Maiden的旧脚本完成态以末六个值为准；Tribunal的Encounter[2]会被事后对白改写为SPECIAL，须结合核心boss-state[2]（instance脚本明确注明该差异），不能只看末六值判它回退。场次结束后绑定可由原清理移除，先前已保存的实时快照才是对应时点证据。最终kill/wipe仍只按finished_at非NULL结算。

analyze_window.py优先使用实际50827；仅完整场景缺失时，按队员50833首个施法（同组25ms内去重）减去本地DBC的2000ms周期估计Ground Slam起点，明确保存ground_slam_time_source。人物位置约1Hz，保留age与alive；不会用治疗死亡后的尸体坐标继续当活治疗站位。此估计不能当逐毫秒核心施法重放。

N1过滤的boss_hp是最终boss高频HP读数，其余技能/伤害/死亡/位置/资源/路线事件全部保存；原数据库不删改。存活计数可在复活后回到5/5，必须另核累计玩家死亡。source_guid按各realm开场角色快照解析，不能复用检查点115x作为整本114x。


复用的上一轮analyze.py已补空散开日志/未观测Action性能行的处理：正常早期团灭可能完全没执行shatter spread，不能因缺pmon行而漏掉该有效失败；count=0、observed=false、avg/max=null，不把未观测当0微秒提速。本轮N3 realm3真实前置wipe验证该路径，原有正数样本解析保持不变。
