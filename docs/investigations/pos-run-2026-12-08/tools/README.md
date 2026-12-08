# PoS 分析脚本（只读）

都读 `--defaults-file` 指向的 codex_ro 只读账号（原私有目录 `/private/tmp/pos-ro-*`，批后删除；复用时改 CNF 路径）。

- `cwseg.py <batch>`：每场第二波伏击逐段（≥15 s 间隔切战斗，取有 Coldwraith 的段，按 y 分上下层），Coldwraith 击杀看 `unit:` 的 alive=false（怪物没有 death 行）。
- `cwm.py <batch>`：第一段 Coldwraith 战斗的坦克存活、寒冰箭、打断、Coldwraith 挨打占比。
- `wave.py <db> <attempt>`：最后一战的死亡与伤害分布。`tl.py <db> <attempt> <from> <to>`：坦克/治疗逐秒时间线。
- `tyrtl.sh <realm>` / `tyrend.sh`：Tyrannus/Rimefang 时间线与各场 Tyrannus 结局（读 batch 归档）。
