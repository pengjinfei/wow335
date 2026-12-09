# pos_noaw 结论（2026-12-09，home-mbp）

**整本 2/8**（比 pos_combo 5/8 差）。

- 第二波伏击下层 **8/8 通过**，下层有 4 段用了圣佑术（之前 32 段 2 次）；但圣佑术和痛苦压制都在下层用掉，**上层坦克倒下 4/8**（r4/r6/r7/r8，19–35 s），上层这 4 段两者都没有。两半之间只隔约 30 s，一个大减伤只够用一层。
- **Tyrannus 段新出现 4 场团灭**（r1/r3/r5/r8）：友方将军在 Tyrannus 战斗中每 3 s 补一只 Fallen Warrior（最多 3 只，pit_of_saron.cpp EVENT_GENERAL_SUMMON_FALLEN_WARRIOR）去打被救的奴隶；bot 的 dps assist 与群攻去打它们，r1 一场 108 s 里来了 13 只。没有复仇之怒后 Tyrannus 战斗变长，问题被放大；combo 的 5 场 Tyrannus 都在拖长前打完了。Tyrannus 69627（37–39k）秒了法师/盗贼各一次，未查。
- r8 Garfrost 盗贼死于深度冻结 17460（盾/痛苦压制没赶上，未查）。
- 结论：去掉复仇之怒本身方向对（下层改善），但需要伏击两半之间等冷却，Tyrannus 段要只打 boss → pos_wait。
