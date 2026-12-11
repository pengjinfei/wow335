# pos_drake：巡逻 Proto-Drake 单独拉（2026-12-10，home-mbp，只改路线）

- 依据：Iceborn Proto-Drake（spawn 202197，背 Ymirjar Skycaller）沿 path 2021970 在 (626.5,0.7)–(621.3,77.0) 往返，路线把它当静止 pack 291（出生点）。32 场中 24 场它在坦克打 pack 247 Wrathbone Laborer 时走进战斗，非坦克被打；head2 r7 盗贼、tland2 r5 坦克+法师死于此（另 head1 r7 along 299）。
- 改动：删 pack 291，新增 pack 210（Laborer 之前）：hold=598,104,506.7 from=605,92,507.5 pull=26 spotwait=90，在巡逻北端单独拉回 hold；hold 离 Laborer 201985 约 50 码。routecheck 无告警。
- 输入：ws-pos-tankds（= d135fbdf）；路线 sha 68e29eec…（pos_wait 路线 + 本条）。
- 指标：龙进入战斗时坦克是否已在打 Laborer（基线 24/32）；龙与 Skycaller 对非坦克伤害；along 143–330 死亡；整本击杀与零死亡。
- 风险：拉怪点等待拖时间；坦克站 from 时被 Laborer 或龙北端以外的怪拉到。
