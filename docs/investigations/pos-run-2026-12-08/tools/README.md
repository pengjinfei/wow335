# PoS 分析脚本（只读）

都读 `--defaults-file` 指向的 codex_ro 只读账号（原私有目录 `/private/tmp/pos-ro-*`，批后删除；复用时改 CNF 路径）。

- `cwseg.py <batch>`：每场第二波伏击逐段（≥15 s 间隔切战斗，取有 Coldwraith 的段，按 y 分上下层），Coldwraith 击杀看 `unit:` 的 alive=false（怪物没有 death 行）。
- `cwm.py <batch>`：第一段 Coldwraith 战斗的坦克存活、寒冰箭、打断、Coldwraith 挨打占比。
- `wave.py <db> <attempt>`：最后一战的死亡与伤害分布。`tl.py <db> <attempt> <from> <to>`：坦克/治疗逐秒时间线。
- `tyrtl.sh <realm>` / `tyrend.sh`：Tyrannus/Rimefang 时间线与各场 Tyrannus 结局（读 batch 归档）。

2026-12-09 夜（`<batch>` 指 `pos_xxx/batch`）：
- `deaths.py <batch>...`：每场每次死亡的路段（along）与死前 6 s 伤害来源。
- `garf.py` / `df.py`：Garfrost 各人最大永冻层数与死亡；每次深度冻结爆发（70384）的伤害、层数、血量。
- `nova.py`：Ick 剧毒新星命中距离。`ambcd.py`：第二波伏击上下层开打时圣佑术/痛苦压制是否可用、坦克阵亡。`ps.py`：痛苦压制施放。
- `tyrfw.py` / `tyrpos.py` / `prepos.py <batch> <realm>`：Tyrannus 段 Fallen Warrior 与队伍互打量、各人中位位置、开打前后每 5 s 位置。`fwfirst.py`：FW 首次交互。
- `icy.py`：Icy Blast 冰面（69628）每人跳数、伤害、最长连续跳数。`lastunits.py <db> <attempt> <entries>`：指定怪最后一次 `unit:` 状态（找没下来的掉队怪）。
- `early.sh` / `ppos.sh` / `pwin.sh`：时间窗内事件、位置、牧师事件。`spelleff.py <Spell.dbc> <id>...`：法术效果/光环/周期字段。
