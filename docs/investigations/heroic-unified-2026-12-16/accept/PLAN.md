# 同版本验收批 · 2026-12-17

依据：[基线](../FINDINGS.md) 和 [f2/f3 结果](../fix2/FINDINGS.md)。用户 2026-12-17 指示：提交到本地分支，然后用修复版做同版本验收批。

## 冻结输入

| 项 | 值 |
|---|---|
| 二进制 | `var/bin/ws-f2-1217`，sha256 `a1b8b383…1e1ced`（f2、f3 用的同一个文件） |
| 核心 | `fc3f07418`，干净 |
| mod-playerbots | `5012bcc6`（本地分支 `heroic-regress-2026-12-16`，= `d7f8a020` + 三个提交），干净。提交后的树与 f2 测试用的补丁逐字节相同（`git diff d7f8a020 HEAD` 的 sha256 = `fix2/fix2.patch` 的 sha256） |
| mod-raidtest | `9e1bd8d`，干净 |
| 配置、场景、阵容 | 与基线相同，每批 `inputs.json` 记录哈希 |

## 派发

与基线同一张表，批次名 v1–v8，64 场，每本 4 场、分布在四个 realm。`chain_accept.sh` 连跑，已收尾的批次跳过。

| 批次 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| v1 | pos | an | nexus | cos | hol | ak | up | hos |
| v2 | vh | oc | dtk | gd | uk | fos | toc | hor |
| v3 | up | hos | pos | an | nexus | cos | hol | ak |
| v4 | toc | hor | vh | oc | dtk | gd | uk | fos |
| v5 | hol | ak | up | hos | pos | an | nexus | cos |
| v6 | uk | fos | toc | hor | vh | oc | dtk | gd |
| v7 | nexus | cos | hol | ak | up | hos | pos | an |
| v8 | dtk | gd | uk | fos | toc | hor | vh | oc |

## 看什么

- 总表 `python3 summary.py <数据目录> --batches 'v*'`，与基线 64 场同口径对照：击杀、零死亡场、死亡人次、团灭、中止、跳项、低血事件。
- 每批 `./after.sh vN`，每次死亡填死亡表并过 `--check`。
- 各项修复的计数与基线对照：`shieldfirst.py`（71）、`tauntgap.py` gapA（12）、`dispellag.py`（73，不含矿坑永冻）、安卡赫特 `blast.py`（落地 9）、跳项（安卡赫特 1488 4/4、古达克 988 4/4）、矿坑 1376。
- 加上 f2、f3 的 16 场，同版本共 80 场。

## 判读

64 场是验收的第一轮，不是结项：最终口径是每本连续两批 8/8 零死亡。这一轮回答"修复版的单场零死亡率相对基线的 61/64 到了哪里"，并把剩余死因按副本列全。
期间不改任何行为输入；出现死亡只记录和倒推，修法留到本轮结束后。
