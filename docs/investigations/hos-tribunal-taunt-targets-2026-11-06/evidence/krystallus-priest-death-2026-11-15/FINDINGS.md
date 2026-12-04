# Krystallus 战牧师先死的原因（2026-11-15 离线）

数据：11-15 共 10 批、46 场 Krystallus 战（D5…N1），脚本 `kadds.py` `kdom2.py` `kprst.py`，在 evidence 目录运行：`python3 krystallus-priest-death-2026-11-15/kprst.py hos-*-2026-11-15`。

## 结论
1. **路线漏掉了一组精英**：pack 504（Dark Rune Controller 126732 + 3 Crystalline Shardling 126776/7/8，(955.9,781.6,196.9)）在 route 里是 `side=1`，`ItemOpen` 直接跳过不清。
   Controller 沿 path 1267320 巡逻，最近到 (969.5,773.5)，离 Krystallus 约 41 码。**46/46 场**都在开打后 12–28 秒被拉进来（被拉的人是远程或治疗，距离约 12 码）。
2. Controller 施放 Domination 51503（精神控制，2.5 秒读条），每场 0–4 次。
   Controller 打牧师 6 秒内造成 11–13k 伤害（牧师血量 16k）。
3. 队友之间的伤害 217 万来自 Shatter 61547，其他技能只有约 15 万，被控造成的伤害不是主因。
4. 46 场里死亡来源：Shatter 28、Krystallus 28、Controller 5、Shardling 2、队友（非 Shatter）1。
5. **5 次团灭里，4 次牧师第一个死（或与第一个同时死），另 1 次（G1 r2）牧师是第三个死。** 牧师死后，其余人 70–140 秒内被 Krystallus 打死。
   牧师一共死 7 次：4 次死于 Shatter，3 次死于 Controller（N1 r3、E1 r2、K2 r4）。
   在 G1 r2 里，Controller 还先打死了法师和萨满。

## 建议（未执行）
- 把 pack 504 改成 `side=0`，在 Krystallus 之前清掉。这是路线数据，运行时读取，**不需要编译**，可沿用 ws-hos-summongate-1115（当前 HoS 代码与 M1 指纹一致）。
- 剩下的牧师 Shatter 死亡（4/7）另查。
