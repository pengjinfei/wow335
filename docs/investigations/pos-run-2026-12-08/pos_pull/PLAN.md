# pos_pull：拉怪不等站桩怪 + 伏击一留在集合点（2026-12-10，home-mbp）

依据（pos_drk2 r2，第一波伏击萨满死亡）：坦克 1469.6 用复仇者之盾+清算之手拉死亡使者（施法怪，站着读条不走近）。
PullEndTrigger 要等目标走进近战距离，拉怪状态持续到 1481：期间普攻/审判全被 PullMultiplier 拦，坦克在集合点和怪之间来回走；
已贴身的两只怪仇恨不够，转打牧师和萨满。萨满、盗贼、法师跟着坦克到了拉怪点 (853,52)，坦克回集合点后他们留在原地，萨满离坦克 15 码被打死。
40 场里每场都有 1–4 段 ≥3 s 的「拉怪锁住 + 队友挨打」。

改动（f8cf446f 之上，未提交）：
1. PullEndTrigger（共享）：目标已在打我、没有在移动，且我已在拉怪位置 follow 距离内 → 结束拉怪。
2. 路线字段 stay=1（Pull() 不 ReleaseGroup），只加在第一波伏击 summoned 960。
3. 正义防御选择追踪扩展到 658：遍历每个队友的 getAttackers()（含不在坦克 attackers 列表里的），跳过打坦克的；配置 Logger.playerbots.tribunaltaunt=6,Playerbots（批后撤回）。
4. FreezingCircleAction 移动 MOVEMENT_COMBAT → MOVEMENT_FORCED（pos_drk2 r8 法师在圈里站满 5 秒；原因未知，61 个圈里唯一一次）。

指标：拉怪锁住且队友挨打的段数（pulllock.py）；第一波伏击非坦克伤害、死亡；正义防御追踪里 r2 型窗口的拒绝原因；冰霜之环命中；整本击杀/0 死亡。
风险：近战怪被拉后短暂站住时拉怪提前结束，坦克可能迎上去带到别的包 → 看连带开怪（segments.py），之后要跨副本回归。
