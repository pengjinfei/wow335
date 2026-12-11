# pos_cwfirst：Coldwraith 优先（2026-12-08，home-mbp）

- 依据：pos_base 0/8，7 场团灭在第二波伏击下层；坦克承伤 40–64% 是两只 Wrathbone Coldwraith 的寒冰箭（70277，每 3.5 s，5–8k），唯一打过的 realm6 远程集火 Coldwraith 并打断 7 次（见 pos_base/FINDINGS.md 机制分析）。真人打法：先打断、先杀施法怪。
- 改动（唯一变量）：PoS 副本策略新增触发 "coldwraith first" → 动作 "attack coldwraith"（ACTION_RAID + 4，同 AN 守望者优先）：输出职业在 attackers 里有活着的 Coldwraith 且当前目标不是它时，换到最近的一只。打断沿用职业现有的"目标读条"规则。diff 在 playerbots.diff。
- 输入：二进制 ws-pos-cwfirst（sha 5721d650…）；路线、场景、配置与 pos_base 相同。
- 指标（第二波下层这一战）：坦克吃的寒冰箭伤害、打断次数、Coldwraith 存活时长、坦克开打后存活时间、通过率；整本击杀数；隧道/Tyrannus 新出现的问题单列。
- 风险：盗贼会离开近战堆去打 25–30 码外的 Coldwraith；隧道里也有 Coldwraith，规则同样生效；若 Attack 失败（视线/追敌上限）可能每 tick 占用输出职业（参考 dungeon-node-scope-hijack）。
