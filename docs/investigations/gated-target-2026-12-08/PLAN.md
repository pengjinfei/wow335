# 闸门目标锁死战斗引擎：修法验证（ws-cos-1208d）

> 状态：已跑完（11:53–13:42）：CoS 8/8、HoS 7/8、AK 7/8，卡住 0 次，见 FINDINGS.md。

## 依据

cos-1208c realm4（`../cos-run-2026-12-08c/FINDINGS.md`）：
- 元素萨满拿着一个已经脱战的静态 Risen Zombie 当当前目标。
- "开打闸门"（`CastSpellAction::CanStartAttack` → `DungeonRunStrategy::CanAssistTarget`）拦下了她所有法术。
- `invalid target` 不触发，她就既不丢弃目标、也回不到非战斗引擎去跟随。
- 她在原地站了 4 分钟，最后被 Salramm 单杀。

## 改动（一项）

`InvalidTargetValue`：bot 自己不在战斗中、当前目标又被开打闸门拦着时，判这个目标无效。坦克不受影响，闷棍等控场动作有自己的目标值，也不受影响。

- 二进制：ws-cos-1208d，sha `6c845377…0322`。
- 源码：playerbots `0a6958d3` 加上工作区 diff（只改 `InvalidTargetValue.cpp`），diff sha `23a28071…1381`。

## 指标

| 副本 | 基线 | 看什么 |
|---|---|---|
| CoS | 1208c 8/8，1 人死亡（萨满） | 击杀率；有没有队员在服务器端已脱战、却停在原地 >60 s 不跟队 |
| HoS | sync-baseline-2026-12-06/hos 8/8 | 击杀率和死亡数不退化 |
| AK | sync-baseline-2026-12-06/ak-react100 8/8 | 同上 |

## 风险

- **开怪瞬间可能多丢一次目标。** 坦克开怪时目标还没进战斗，这时非坦克如果已经拿着它当目标，会被判无效、丢掉，等战斗开始后再重新选一次。预计只差一两个 tick，要看开怪后输出有没有变慢。
