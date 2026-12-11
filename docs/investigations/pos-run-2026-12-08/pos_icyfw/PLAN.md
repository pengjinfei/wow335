# pos_icyfw：Rimefang 冰面逃离不靠近 FW 路线（2026-12-11，home-mbp）

- 依据：pos_reach2 r4 牧师 Tyrannus 战中由「tyrannus」与「rimefang icy blast」动作带着东移，离 FW 路线 33→27→21→19 码，三只 FW 扑上来致死。pos_fw 已给绕冰面落点加了 24 码过滤，冰面逃离（NearestClearSpot）还没有。
- 改（PoS 专用）：WarriorWalkDistance 移到前面的匿名命名空间；NearestClearSpot 加 avoidWarriors，冰面逃离传 true：落点在 24 码内且比当前更靠近路线的跳过。
- 其余同 pos_reach2。
- 指标：Tyrannus 段死亡、非坦克吃 FW 伤害；整本击杀 / 0 死亡。
