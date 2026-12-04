# 单 boss 测试 → 策略修复 → 交接

## 1. 接手与基线

从仓库根目录阅读 docs/START-HERE.md，逐库记录 git status、branch、rev-parse HEAD。不要自动 fetch/merge 或更换装备。读取目标策略的注册、trigger、action、multiplier 和附加 Script；检索直接 Kill/DealDamage/SetPower/AddAura/RemoveAura/TeleportTo 后逐处核验上下文，不能只按关键词判定作弊。

运行前记录实际配置中的 cheat、服务器倍率、难度和机器人行为开关；当前角色指纹不覆盖这些值。发现辅助路径后，分清受开关控制与无条件执行的路径；正常规则验收需要排除绕过机制的行为，并保留证据。

## 2. 扩展场景

复制 BOSS-TEMPLATE.md 到 bosses/<scenario>/README.md。核对 boss entry、难度、坐标、门和前置事件、实例恢复逻辑。默认单 boss 死亡判定不适合所有遭遇（例如治疗目标或多个首领）；先适配编排/判定，再实测。禁止让框架代替机器人完成机制。

**场景范围只能等于或大于真实遭遇战，不能改小。** 删 `PrerequisiteSpawns`、绕过 `KillGateSpawn`、跳过某个阶段，都等于换了一个更容易的遭遇战；这类结果只能记「隔离 boss 战当前配置击杀」，**不能记「正常规则机制验收通过」**。先例：`heroic-uk-ingvar-disc`（隔离）9/9 击杀，而带三骑手前置的官方 `heroic-uk-ingvar` 只有 1/5，台账分开记、不混算。确需隔离形态时，**保留完整场景的条目**，并在 conf 注释与 boss 记录里写死删了什么、为什么。

**自己定坐标时的三关**（详见 [START-HERE 新副本快速开始](../START-HERE.md)）：准备点必须是 `findNearestPoly` 的实测 on-mesh 投影（曾出现距最近多边形 8.3 码、bot 被塞进几何体、LoS 全 false 的情况）；必须落在仇恨半径外——`Creature::CanStartAttack` 用 `GetAggroRange(who) + m_CombatDistance`，而 `GetAggroRange` ≈ `(detection_range 默认 20 − (玩家等级 − 怪等级)) × Rate.Creature.Aggro`，80 级打 82 级英雄怪即 **22 码**（注意源码里 `creatureLevel`/`playerLevel` 变量名是反的）；必须对拉怪目标有视线，单点看不全时用已有的 `AttemptRunner::ApproachPrerequisiteTarget` 分批接近，而不是删怪。

场景模板在 azerothcore-wotlk/modules/mod-raidtest/conf/；实际加载 env/dist/etc/modules/ 下的 .conf，模板文件不等于运行配置。安装可能覆盖运行配置，构建前后对照保存。编译需遵循当前用户授权，已授权时在核心目录运行 `MTHREADS=4 ./acore.sh compiler build`，按子仓库 AGENTS.md 做适用检查。保存构建结果及启动记录，确认服务加载了对应二进制。

## 2.5 验证提速（2026-09-15 起）

一轮 5 场的墙钟几乎全是战斗时间（run 500：墙钟 22 分钟 vs 战斗 21.6 分钟），场间准备开销可忽略，
所以提速只能从下面几处找，且不得改变被测机制：

- **打输就收尾**（已做，mod-raidtest `22107fd`）：有人阵亡 + boss 脱战回满血 + 残存者脱战 → 立即判 wipe，
  不再空跑到 480 秒超时。本会话 5 次 timeout 每次白跑约 200 秒。
- **序贯早停**（约定）：一轮里前 3 场 0 击杀、且改动针对的中间量毫无位移 → 中止该轮，记为「提前中止」。
  **必须事先声明规则**，不能看完数据再决定停不停。本会话 run 507/511/512/515 都是这么处理的。
- **并行多实例**（未做，最大杠杆）：`MapUpdate.Threads` 目前为 1，bot 的 AI tick 实测 0.69 秒/个。
  并发前必须先验证「并发后 tick 间隔和击杀时间分布不变」，否则等于换了个更差的被测对象，结论失真。
- **筛选型场景**（未做）：如「boss 从 25% 起」只测末段改动，一场 60–80 秒。**只能当筛选**，
  留下的候选仍要用完整场次复核；结论里必须标注是筛选场景。

**不可用**：加快服务器时间流速、削 boss 血量/伤害、给 bot 加属性——这些改变被测机制本身。

## 3. 运行与观察

优先复用已存在的空闲服务器，先查询状态；不要按旧 PID 杀进程或无条件重建 FIFO。控制台使用无前导点命令，游戏聊天使用 .raidtest。

已核验 FIFO /tmp/ac_world_fifo 且有 reader 后，非阻塞发送示例：

```python
import os
fd = os.open('/tmp/ac_world_fifo', os.O_WRONLY | os.O_NONBLOCK)
try:
    os.write(fd, b'raidtest status\n')
finally:
    os.close(fd)
```

先 `raidtest scenario list` / `raidtest scenario show <scenario>`，空闲后 `raidtest run <scenario> --attempts 1`；冒烟成功后做连续尝试及同进程下一 run。`raidtest stop` 是软停止，不能当作立刻中断。需重启时先确认当前 run 收尾，识别准确进程，正常退出后再启动并核验版本。

本机 MySQL 客户端 /opt/homebrew/opt/mysql@8.4/bin/mysql；连接凭据按本地环境获取，不写进证据归档。结果库 acore_characters。基础 SQL：

```sql
SELECT id, finished_at FROM raidtest_runs ORDER BY id DESC LIMIT 5;
SELECT run_id, seq, result, duration_ms, deaths, boss_hp_min, notes
FROM raidtest_attempts WHERE run_id = <run_id> ORDER BY seq;
SELECT e.* FROM raidtest_events e
JOIN raidtest_attempts a ON a.id=e.attempt_id
WHERE a.run_id = <run_id> ORDER BY e.rel_ms, e.id;
```

运行中的 aborted/0/NULL 可能仅是占位；必须结合 finished_at 和状态判断。事件按相对时间分析。伤害统计限定当场 boss GUID，避免混入小怪；记录角色/团队/主坦旗标、归属、首末输出和机制响应。

角色快照在 env/dist/bin/raidtest-rosters/，用 `python3 -B scripts/audit_roster_snapshots.py <快照路径...>` 验收和比较。导出的证据放 boss 目录；不要只留 /tmp 路径，日志归档为 .txt 或显式跟踪，避免 *.log 被忽略。保留失败样本；新配置另建基线，不覆盖旧证据。

## 4. 策略缺陷与 fork

先分层：框架/角色/数据/底层策略。最小复现成立后，只在所属仓库修复。mod-playerbots 的 master 和核心 Playerbot 为上游基线，不直接提交；开发主干（2026-09-26 起）：core `main`、playerbots `main`、raidtest `dev`，直接在主干提交；短期实验可建 `exp/<主题>` 分支，合入或放弃后删除。已有 dev 含补丁时不得随意重置。共享同一构建目录时，切分支后必须确认源码与二进制对应，不与其他测试同时操作。

**分支状态（2026-12-04）**：四库工作分支已合入主干（管理库 `main` 含 `codex/post-merge-stalls-1105` 与 `feat/run-replay`；playerbots `main` 含 `codex/post-merge-stalls-1105`；raidtest `dev` 含 `codex/hos-knockback-floor-1105`），均未推送。未合入的只剩 playerbots 9–10 月实验分支：`exp/ak-taldaram-spheres`（判定无收益封存）、`exp/hor-escape-heroism`、`exp/maexxna-cure-webwrap`（WIP）、`exp/skadi-behind-tank`、`exp/skadi-whirlwind-axis`、`exp/svala-channeler`、`exp/svala-channeler-ranged`，以及 `backup/vh-before-rebase`（VH 路线 rebase 前备份，内容已以新提交进主干）。`backlog/2026-09-27`、`backlog/pos`（两库）提交内容已按 patch 进主干。

远端 fork 已配置（2026-09-07）：`pengjinfei/mod-playerbots`，remote `mine`（`git remote add mine https://github.com/pengjinfei/mod-playerbots.git`），`origin` 保留上游地址。主干是 fork 的 `main`（`mine/dev` 已停用）。提交到本地 `main` 后 `git push git@github.com:pengjinfei/mod-playerbots.git main`（HTTPS token 缺 workflow 权限，含 workflow 改动时会被拒）；同步上游：`git fetch origin master && git merge origin/master` 后回归再推。记录 fork URL、base SHA、补丁 SHA、PR 和同步状态。不要因准备修复自动同步上游，先保留稳定复现基线；同步单独形成变更和回归。

修复前后固定配置对照，检查目标机制确实触发，并回归受影响的旧 boss。上游合并补丁后验证再移除本地补丁，避免静默丢失行为。SQL 改动遵循所在子仓库当前 AGENTS.md，不能照旧文档直接修改历史/base SQL。

## 5. 每轮收尾

更新 boss 记录、BOSS-LEDGER 和必要的 START-HERE；写清事实、推断、未覆盖机制、下一条操作。逐库记录提交与 push 状态，保存关键配置/事件/快照。无辅助与同阶段装备验收未完成时，只标“当前配置击杀”。文档不能依赖聊天记录或 Git 忽略的个人台账。
