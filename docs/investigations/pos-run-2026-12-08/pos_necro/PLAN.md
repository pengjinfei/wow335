# pos_necro：打断 Deathwhisper Necrolyte（2026-12-10，home-mbp）

- 依据：Necrolyte（36788）Shadow Bolt 70270，3 s 读条，均 6.7k、暴击 15–17k；每场约 8–9 次读完；48 场 4 次打死法师/萨满，单项第一。
- 改动：PoS 触发 "necrolyte cast"（30 码内有 Necrolyte 在读条）→ "interrupt necrolyte"（ACTION_RAID+7），复用魔导师平台的 CastInterrupt（只用专职打断：脚踢、法术反制、风剪等）。
- 输入：ws-pos-necro（sha 85f5b791…）= 03472ba3 + 本改动；路线 1f19fe44…。
- 指标：70270 读完次数（对比每批 54–75）、命中与 >12k 次数；前段死亡；整本击杀与零死亡。
- 风险：打断抢 GCD；多人同时打断同一读条浪费冷却。
