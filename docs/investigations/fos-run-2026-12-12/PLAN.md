# 灵魂洪炉整本（home-mbp，2026-12-12 起，分支 fos-2026-12-12）

基线：四库 fork 主干（管理库 011b3e37、核心 b852136f6、playerbots b5bb1150、raidtest 557d7a3），二进制 ws-oc-1212s。
场景 heroic-fos-run-h5g，8 路入口整本。结项口径：最终配置连续 16 场全击杀、零死亡、无中止。

## 全局（segments.py，home-mbp 上全部 24 场历史 FoS）

- Devourer：16 场里 8 场有死亡、17 死、1 团灭 → 第一优先。
- Bronjahm：被 pack 840 连带 3 次、团灭 2 次；Soulstorm 阶段 Soulstorm + Magic's Bane 溅射死人 → 第二。
- 开局 180+210 每场都连带（19/19），2 死；pack 322/406/952 零星。

## fos_tank：坦克也绕到 Devourer 背后躲 Wailing Souls

- 真人：Wailing Souls 从随机玩家方向起扫 90°，全队绕到背后（Wowpedia / Warcraft Wiki / Icy Veins）；
  脚本 boss_devourer_of_souls.cpp：扫的期间 boss 定身、REACT_PASSIVE、清目标，第 33 跳才恢复追人。
- bot：FoSActions.cpp DevourerOfSoulsAction 的“绕到背后”写了 !IsTank。最近 5 次光束（有 68912 采样的场次）
  坦克 4 次吃 17–23/30 跳（41–50k，坦克 29k 血），3 次死；非坦克 1–5 跳。
- 链：坦克死 ← 吃满光束 ← 正面不动 ← 动作排除坦克（第一个偏离点）。改法：去掉 !IsTank（只在 FoS 层）。
- 指标：每次 Wailing 坦克吃的光束跳数（基线中位 20，目标 ≤3）、Wailing 导致的死亡（基线 4 场 3 死 → 0）；
  非坦克跳数不上升。8 路一批。
- 风险：坦克离开正面后 Phantom Blast 照旧打坦克；第 33 跳 boss 恢复追击，坦克在背后 6 码内，无需重新拉。
- 二进制 ws-fos-1212a（sha ed204219…）：HEAD + 本改动（git diff HEAD sha 64694fc1…）；构建顺带重编了
  OCActions.cpp（21:28 改过、ws-oc-1212s 在 21:07 编），新二进制对应已提交的 OC 代码。

## fos_all（ws-fos-1212b，同批验证 5 处改动，各看各段指标）

fos_tank 结果：8/8、2 死，Devourer 0 死，坦克 Wailing 5/2/0 跳 → 保留 A。见 fos_tank/FINDINGS.md。

| 改动 | 内容 | 指标（基线） |
|---|---|---|
| A | Devourer Wailing 坦克绕背后 | 坦克每次 Wailing 跳数（历史 17–23；fos_tank 5/2/0） |
| C | Bronjahm 瞬移（UNIT_FLAG_DISABLE_MOVE）即进 10 码 | 风暴首跳后 6 s 内全队 69049 跳数 |
| D | 萨满风暴阶段插战栗图腾，压其他土图腾/Call of the Elements/Totemic Recall | 被 Fear 后 6 s 内 69049 跳数；风暴阶段死亡（历史 5/5 由 Fear 引起） |
| E | Mirrored Soul 中 boss 读 Phantom Blast 时 DPS 先打断再背对 | Mirrored 窗口内 Blast 命中（最近 5 场约 20/27） |
| F1 | 路线 pack 180 cc=0 | pack 180 首目标为坦克（历史 9/19）、开局死亡 |
| F2 | 路线 pack 840 hold/from node 801、pull=20 | 巡逻在 Bronjahm 开打后才进战（历史 3/18） |

风险：E 的打断若在 Mirrored 期间被 CanCastSpell 判“不在面前”而失败，指标不动；F2 巡逻若长时间不进 20 码，spotwait 默认 60 s 后的行为未验证。

### 合批理由与计数（按 2026-12-12 d0cac677 版 dungeon-run：默认合批，只有两项要降低同一个计数才分批）

每项一个只有它会影响的计数，命令（批后对每路或整批跑）：
`python3 /private/tmp/fos-ro-CiYjCQDs/fos_counts.py <批次>/realm*`（脚本副本存证据目录 fos_counts.py）

| 项 | 计数 | 基线 |
|---|---|---|
| A | 每次 Wailing 坦克挨光束跳数（68873/70324） | 历史 17/19/22/23；fos_tank 5/2/0 |
| C | 风暴首跳后 6 s 内全队 69049 跳数 | 历史 10 场 78；fos_tank 3 场 31 |
| D | Fear 后 6 s 内被吓者挨 69049 跳数 / Fear 次数；战栗图腾施放 | 历史 100/27、0；fos_tank 17/10、0 |
| E | Mirrored Soul 窗口内 Phantom Blast 命中 / 全部 | 有采样历史 26/49；fos_tank 25/29 |
| F1 | pack 180 首个受击者是坦克 | 历史 8/19；fos_tank 0/8 |
| F2 | 840 巡逻在 Bronjahm 开打后进战 | 历史 3/18；fos_tank 0/8 |

C 与 D 同在 Bronjahm 风暴阶段，但计数不同（首跳窗口 vs Fear 后窗口），按新规则可同批；若其中一个计数变差，把那一项拆出来重跑。

## fos_cone（下一批）

| 项 | 段 | 改动 | 计数（fos_counts.py / healstorm.py） | 基线 |
|---|---|---|---|---|
| H | Devourer | 核心 `LoadSpellCones` 把锥形角度复制给 SpellDifficulty 同组未登记的变体（70324 → 5°） | W 被点名者挨跳数；A 坦克挨跳数 | W 历史 0–3、fos_all 4/6/7 |
| G | Bronjahm 风暴 | 有腐化灵魂碎片时只有 DPS 留在圈外，治疗/坦克照样进圈 | 治疗未被恐惧时挨的风暴跳数 | 历史 44/24 场，fos_tank 9，fos_all 4 |

两项不同段、不同计数，合批。H 是共享核心改动：编译前已起只读子 agent 审查，结论见下；本副本稳定后做跨副本回归（受影响的还有 ToC、ICC 等的英雄/25 人变体）。
被点名者“来回穿 boss”是 bot 自身偏差，但先修上游（光束宽度）；若 W 仍 >0 再改 bot 侧（读条中原地不动，扫射开始后先侧移再绕后）。

### H 的独立审查（只读子 agent，2026-12-12 23:2x）：小改后批准

- 加载顺序、重载（`.reload spell_cone` 开头 clear）、std::map 插入、负 SpellID 都没问题；GetSpellCone 查的是按难度换过的 id，补丁会生效。
- 枚举 32 组 62 个变体（含 `spelldifficulty_dbc` 库表组）：目标类型、半径、效果、属性与已登记法术完全一致，没有“复制后错误”的。
- 已采纳：① 变体也做“有锥形目标”校验（否则给 30495 Shadow Cleave、44272 Dragon Gun 写入无效条目）；② 同组登记值冲突时打 LOG_ERROR；③ 先收集再插入，结果不依赖遍历顺序；④ **负值（背后锥）不复制**：71369 的 −82 语义可疑，复制会让 ICC 25 人 Spinestalker Tail Sweep 71370 从背后 24° 变成正面 82° 以外全中。
- 知情接受：征服之岛载具 Ram（67442、67816）与低等级版本对齐（104°→60°/90°）；ToC/ICC/RS/奥妮克希亚 25 人与英雄变体按普通版角度变化，跨副本回归时覆盖 5 人本（PoS 70272、70333；HoR 70180/70181；魔环 62136）。

## fos_cone 结果（ws-fos-1212c）与 fos_tremor（ws-fos-1212d）

fos_cone：8/8 击杀、4 死（Bronjahm 风暴 3 死〔realm4 同一人记了两次死亡〕、开局 pack 180 AoE 1 死），Devourer 0 死。
- H：W 0/2、A 0/0（2 次 Wailing）→ 保留；备用的 bot 侧补丁不用。
- G：治疗未被恐惧时挨风暴 2 跳（fos_all 4、fos_tank 9、历史 44/24 场）→ 保留。
- 风暴死亡都是“被恐惧出圈 → 回程挨跳”：Soulstorm 69049 每跳附带 −50% 减速 2.5 s（效果 2 光环 33），恐惧 68950 带加速（光环 31），出去远、回来慢，3 s 恐惧 + 约 3 s 回程 ≈ 11 跳。
- 战栗图腾 16 场里 14 场插在离 Bronjahm 11–29 码（萨满进圈前就插了）。

fos_tremor 只改 D′：萨满在离 Bronjahm 8 码以内才插战栗图腾。计数：`feardur.py`（恐惧持续时间、图腾离 boss 距离）+ fos_counts.py 的 D（恐惧后 6 s 内被吓者挨跳数/恐惧次数，fos_all 39/14、fos_cone 39/7）。
防恐惧结界会动同一个计数，留到下一批。pack 180 AoE 死亡（历史 2/19、本批 1/8）记为尾部，Bone Volley 按 DBC 不可打断。

## fos_tremor 结果（ws-fos-1212d）与 fos_wail（ws-fos-1212e）

fos_tremor：7/8 击杀、1 团灭（realm5，Devourer）、13 死：Devourer 9（realm5 团灭、realm7、realm8，Wailing Souls + Well of Souls，团灭后 Phantom Blast）、Bronjahm 4（realm3，无图腾）。
- Devourer 段与 fos_cone 完全相同，死亡来自原有偏差：realm5 光束起扫时 5 人全在 boss 正面 4.5–6 码。所有 bot（含被点名者）按当前朝向去“背后 6 码”同一点，读条中 boss 跟踪被点名者（68912 引导跟踪），转向人群。fos_cone 0 死是运气（2 次 Wailing）。
- 另：IsWithinBoundaryRadius 让离 boss 中心 2 码内必中；近距离目标的判定弧会按体型放宽。
- D′：插图腾的 5 场都在 4–6 码；3 场萨满一直没进 8 码（作为 DPS 在圈外追灵魂碎片，G 的规则），没插图腾，realm3 那场死 4 人。恐惧时长按 1 s 采样看不出缩短。Bronjahm 风暴段已经改过 C、D、D′、G 四次，按规则停止在这一段加改动，往上游追（为什么被吓者回不来/奶不住）。

fos_wail 只改 Devourer：读条中被点名者不动；站在 boss 正面（|相对角| < 90°）的人先去 ±120° 侧面，再去背后。
计数：`python3 wailtgt.py <批次>/realm*`，每次 Wailing 被点名者跳数 + 其他人跳数。基线（fos_all+fos_cone+fos_tremor 11 次）：被点名者 0–7、其他人 0–12，2 次死人。
