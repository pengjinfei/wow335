# 第六轮：验证狼锁定的两处小改进，给坡道来回取证 · 2026-12-18

接 [fix7/FINDINGS.md](../fix7/FINDINGS.md) 和 [fix8/REVIEW.md](../fix8/REVIEW.md)。只跑乌特加德之巅。

## 这批带什么

| # | 内容 | 层 | 行为变化 |
|---|---|---|---|
| 1 | 保护之手只在锁定头 4 秒内给（playerbots `6be105ef`，已提交） | 副本层 | 有 |
| 2 | 盗贼被点时开闪避（同上） | 副本层 | 有 |
| 3 | 领队"朝目标直走一步"兜底每次迈步打一行日志：位置、朝向点、上一次移动是否还在计时内 | 共享层，只加日志 | 无 |

第 3 项是为了证实 fix8 审查里唯一没有日志的那一步：pack 650 下面坡道上的来回，是不是"上一次移动被喝水打断后、计时还没过，直走兜底把领队带下坡"。只读子任务审查了 diff，结论见文末。

## 计数（都能直接运行）

```bash
D=/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
python3 fix7/fixate.py $D p6 q9 x9        # 第 1、2 项
python3 fix9/cloudsit.py $D p6 q9 x9      # 冰霜云：喝水时被冻住没动的次数
for b in p6 q9 x9; do for r in $D/$b/realm*; do echo "$b/${r##*/} $(gzcat $r/Playerbots.txt.gz | grep -c 'straight step item=13 .*last_move_on_clock=true') $(gzcat $r/Playerbots.txt.gz | grep -c 'straight step item=13 ') $(gzcat $r/Playerbots.txt.gz | grep -c 'skip item=13 ')"; done; done   # 第 3 项
```

| 项 | 基线（p5 q8 x8，22 场） | 期望 |
|---|---|---|
| 1 | 牧师被点 31 次：制裁之锤 19 + 保护之手 17 | 两者之和不超过被点次数；牧师跌破 60% 仍为 0 |
| 2 | 盗贼被点 41 次：跌破 60% 28 次，闪避 7 次 | 闪避出现在大部分锁定里；跌破 60% 回到此前比例（25/58）以下 |
| 3 | pack 650 被放弃 4/22 | 被放弃的场次里，直走兜底在"计时内"迈步的次数：≥ 8 则推断成立，0 则推断不成立 |
| 盯 | 冰霜云 `asleep` 1 次（死 1）；灾祸致死 1 次 | 记录，不设期望 |

## 萨满死于冰霜云（p5/realm2 1040 秒）查清了

交接里写的"躲冰霜云触发了但动作失败"不对：那些失败是此前和此后别的时刻的（人不在云里时动作返回失败，属正常）。实际：

- 1034.6 秒萨满坐下喝水，到 1040.1 秒死亡之间**一个 AI tick 都没有**（日志里"喝水成功"的下一行就是"死亡"）。
- 喝水把 AI 休眠 10–27 秒（`UseItemAction.cpp` 的 `SetDuration`）；现有的唤醒只有"队伍被偷袭"一种（`PlayerbotAI.cpp:627`），条件还要求人坐着。
- 1038.1 秒第一跳伤害已经让萨满站起来、饮水光环消失，但休眠计时还在，于是站着又挨了两跳。

链条：2 秒死亡 ← 喝水期间不 tick ← 休眠只认"被怪打" ← 在吐息线上坐下喝水。
量：`cloudsit.py` 在全部 60 多场之巅里只数到这 1 次，和 fix7 的改动无关（喝水、休眠都不在那次改动里）。

候选修法（**共享层，没写代码，等用户确认**）：喝水的休眠在"饮水被打断、人已经站起来"时结束。真人被打断喝水后一定会看一眼发生了什么。改动约 6 行，在 `PlayerbotAI::UpdateAI` 现有那段旁边。

## 批次

二进制 `ws-m9-1218`，脚本 `run_m9.py`：本机 p6 8 路、home-mbp q9 8 路、WSL x9 6 路。
