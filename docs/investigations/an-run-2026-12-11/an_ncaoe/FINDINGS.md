# an_ncaoe 结果（ws-an-1211c：an_keep + 非战斗引擎也挂 avoid aoe）

- 整本 6/8 击杀、2 场"无进展 300 s"中止（r1、r4），死亡 0/0/0/0/1/1/0/0（都是开场小怪，非酸云）。
- 酸云：脱战伤害每场 0–33k（an_keep 1.6k–311k），脱战死亡 0（an_keep 4）。avoid aoe 执行 OK 146 次（an_keep 66）。route stalled 0。
- 两次中止都与本改动无关，旧批次都有前兆：
  - r4（456 码）：碾压者包 1、3 打完，包 2 仍被动站在平台，哈多诺克斯不走第三段；领队"waiting: Txjokwbnfive 38 yd away"，牧师在坡道上 (520.7,510.9,747.5) 战斗状态挂着、combat formation move 一直 FAILED、300 s 未动。旧基线 xd_an r5 有同样的 15 条"等牧师 38 码"（那场自己解开）。未修。
  - r1（646 码）：领队已跳到洞底 (530,553,288.5)，牧师在洞口上方 645 一带打转 240 s：PushOverDrop 只在队员 movespline 完成时才下令，牧师跟随领队、跟随点被 floor-guard 吸回洞口层（31 次），移动永不结束，领队永远不推她。旧批次领队在洞底等过 150–184 s（an_walk r7、an_keep r7、xd_an r3、xd_anb r5）。→ 下一批 an_drop：只在受控槽里是我们自己的命令时才等它走完。
