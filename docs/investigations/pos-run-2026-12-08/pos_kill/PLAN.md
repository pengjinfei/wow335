# pos_kill：场景按实例数据判 Tyrannus 击杀（2026-12-08，home-mbp）

- 依据：pos_tyrwait 有 5 场（realm 1、4、6、7、8）打死了 Tyrannus（开打后 136–235 s，hp=0），全部被记成
  "no progress for 300 s at 1662 yd" 的 aborted。场景用 `KillOnBossState = 2`，但 PoS 副本脚本只写自己的 `_encounters`
  （`SetData(DATA_TYRANNUS, DONE)`），从不调 `SetBossState`，`GetBossState(2)` 永远不是 DONE。
- 改动（观察口径，不改 bot 行为）：场景改 `KillOnInstanceData = 2:3`（DATA_TYRANNUS=2、DONE=3），与 UK 整本场景同法。
  .dist 与部署 conf 同改（8 个 realm 的 conf 都链接到 env/dist/etc/modules 那一份）。raidtest.diff 在本目录。
- 输入：二进制 ws-pos-cwmult；路线同 pos_tyrwait（含 wait 1662）。
- 指标：Tyrannus 死亡后是否立刻记 kill；整本通过率（pos_tyrwait 实际 5/8）；第二波伏击作为第三批样本。
- 风险：无行为改动；若 Tyrannus 死后 instance 数据未写 DONE（例如被别的路径打死），仍会中止，需看 Server.log 的 kill confirmed。
