# U1：输出职业按仇恨收手（playerbots `threat` 策略）

依据（88 场 Tribunal，tools/runlab 统计）：有人死的 48 场里 31 场首死是法师，几乎都死于护卫 27983；17 次团灭 10 次由此开始。
护卫转打法师 501 次，其中 229 次从坦克身上转走，转向前 5 s 法师对该护卫伤害是坦克的 2.5 倍（42926/42938 等）。
playerbots 的 `threat` 策略（单体仇恨 ≥80%、AoE ≥50% 时把对应动作乘 0）默认没有任何 bot 启用。

改动：共享 playerbots.conf 两行 `Playerbots.CombatStrategies` / `RandomBotCombatStrategies` 由 "" 改为 "+threat"（8 个 realm 链接同一文件）。二进制同 S1/T1。原文件存为 playerbots.conf.before，批后还原。

指标：Tribunal 首死角色与护卫转打法师次数；各段死亡/团灭（segments.py）；各段战斗时长（输出下降代价）；anomalies.py；整本击杀率。
核实生效：heal_strategies / tank_strategies 行出现 `threat`。
风险：全局降输出；新一波坦克尚无仇恨时 ThreatValue 返回 100，输出会等坦克先拉。
