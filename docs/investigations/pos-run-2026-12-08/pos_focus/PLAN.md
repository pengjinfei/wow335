# pos_focus：全队集火同一只 Coldwraith（2026-12-08，home-mbp）

- 依据：同行为输入（pos_tyrwait + pos_kill）13/16；pos_cwmult 起第二波伏击失败的 5 段里 4 段只杀了 1/2 只 Coldwraith。
  现在每个输出职业打"离自己最近"的那只，伤害分到两只上。
- 改动（唯一变量）：`ColdwraithFocus` 选 attackers 里活着的 Coldwraith 中血量最低的（相同取 guid 小的），触发在"当前目标不是它"时成立，
  动作打它。群攻仍被压住，大家打的那只始终最低，选择收敛、不来回换。multiplier 不变。diff 在 playerbots.diff（相对 2fcee0ec）。
- 输入：二进制 ws-pos-cwfocus（sha 5f488073…）；路线、场景同 pos_kill。
- 指标：第二波伏击每段两只 Coldwraith 的死亡间隔与第一只的击杀时间（对比 pos_kill/pos_tyrwait/pos_cwmult）、伏击段通过率、整本击杀。
  `attack coldwraith` 次数（换目标是否增多）。
- 风险：盗贼和远程可能要多走几步去打远的那只；某人看不到焦点时 Attack 失败、继续打原目标（dps assist 被压）。
- 判据提醒：pos_kill 已 8/8，单批 8 场看不出整本差异；主要看伏击段的击杀节奏。
