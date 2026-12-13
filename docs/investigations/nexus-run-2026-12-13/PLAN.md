# 魔枢整本（Windows WSL，nexus-2026-12-13）

## nx_base：基线，ws-nexus-1213a（fork main 合并 UK 共享拉怪结束层 + HoL 后），6 场。
用途：魔枢现状 + 检验合并（拉怪点等满走过去、UK pull-end）。
计数：击杀/死亡/中止；1181 卡死次数（reg_a 1/1）；item 39 "spot wait over" 与跳过；卡住中止的码数。

## nx_rift：ws-nexus-1213b，6 场。
改动：魔枢 "chaotic rift" 触发器只在阿诺玛鲁斯战斗中生效（NexTriggers.cpp，6 行）。
依据：nx_base 6/6 场都在 1181（pack 1190 集合点）出现输出职业目标在路边裂隙与坦克目标间来回切，"chaotic rift target - OK" 33–1090 次，1181 停留 45–160 秒；reg_a r1 在这里卡死 8 分钟。
计数：1181 停留秒数；路上（阿诺玛鲁斯前）rift target OK 次数应为 0；阿诺玛鲁斯战斗时长与死亡不变差；击杀/死亡/中止。

## nx_far：ws-nexus-1213c，6 场。
改动（共享层，子 agent 审查"可以上"）：拉怪点等待只在离开拉怪点 40 码以上回来、或领队死亡后才重新计时；在拉怪点附近打架算作等待。
依据：nx_rift r1/r4 在 1640 拉怪点被杀不死的 Crystalline Frayer（奥莫洛克前变种子复活）每分钟来打一次，10 秒间隔重置让 120 秒等待永远等不完，"没进展跳过"也不会运行，路线停滞中止。
计数：中止 0；1640 停留时长；"restarted: back from" 次数；item 39 spot wait over / 跳过；1181 停留与路上裂隙触发（应保持 0）；击杀/死亡。

## nx_spike：ws-nexus-1213d，6 场。
改动（魔枢专用 NexActions.cpp）：奥莫洛克水晶尖刺立着时，除了站在尖刺里的人往外走，谁都不动；尖刺消失后再贴回 boss。
依据：nx_far r1 法师死亡。尖刺按施法时 boss 位置每 5 码一圈、3 码爆炸；坦克贴 boss 中心把 boss 挤动 0.9 码，法师跟着 boss 走进第一圈尖刺（2 根，14k）。
计数：尖刺命中次数/伤害（nx_base 0–5、nx_rift 0–2、nx_spike 0–10 次/场）；奥莫洛克战死亡；其余同 nx_far。

## 跨副本回归 xr_a / xr_b：ws-nexus-1213d（最终程序），12 场。
原因：本线改了共享层（拉怪点等待重置）。xr_a = uk,up,hos,dtk,hol,gd；xr_b = ak,fos,toc,an,vh,cos。PoS 不在本 run.py 表里、HoR 缺准入任务，未覆盖。
计数：击杀/死亡/中止；"restarted: back from" 与 "spot wait over" 次数；中止点与历史比较。
用户要求只回归可能受影响的 6 本：保留 xr_a（6 本都有拉怪点），取消 xr_b。
