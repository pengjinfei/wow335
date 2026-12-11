# pos_wait 结论（2026-12-09，home-mbp）

**整本 5/8 击杀，其中 2 场 0 死亡**（r4、r6）；r2、r5 各 1 死，r1 击杀但 5 死；r3、r8 团灭在 Tyrannus；r7 卡死中止。

- **第二波伏击已解决**：上下层 14/14 段坦克零阵亡，两半开打时圣佑术和痛苦压制都可用（ambcd.py）。路线两处等待生效。
- **Tyrannus 段仍是主要失败**（r3、r8 团灭，r1 五死）。tyrfw.py/tyrpos.py 看到的规律：Fallen Warrior 没来打队伍的 4 场（combo r4/r5、wait r4/r6）都是快速击杀；坦克和 Tyrannus 被带到 y<145 的场次全部被 FW 打。机制（prepos.py，r3/r8）：将军的 FW 从 (1061,103) 走到约 (1052,123) 打奴隶，16 码内有玩家就改打玩家；开场过场让全员进战斗时 Tyrannus 还在天上，牧师停在离坦克约 47 码的原处（"combat formation move" FAILED、"tyrannus" FAILED），离 FW 落点 13–21 码，FW 先打牧师，坦克过去接，把 Tyrannus 拖进奴隶战场。TyrannusMultiplier 让盗贼/萨满不再打 FW，但坦克的群体技能和法师仍打（63–113k）。
- **r7 卡死不是新等待点造成的**：第一波伏击一只 Ymirjar Wrathbringer 卡在 (919.7,89.1,559.0) 的台子上一直脱战不下来，第一波条目以 "hold never gathered" 跳过；第二波要第一波全死才刷，路线在下层等候点永远等 "sent" 的怪。pos_focus r4 是同一只、同一坐标。
- 其他死亡：r2 法师死在冰柱隧道（along 1307，Fallen Warrior）；r5 牧师死于 Rimefang 冰霜（Icy Blast）；r1 萨满早期死亡（along 230）。均未查。
- 下一批 pos_lane：Tyrannus 远程避开 FW 通道；路线加第一波掉队怪条目；深度冻结晚套盾（df2）。
