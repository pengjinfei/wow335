# xd3：共享层跨副本回归（2026-12-10，home-mbp）

- 用户指定每个副本跑一场。共享层改动：d9f028aa（路线 wait 被打断后重新计时）、d135fbdf（组队圣骑坦克不开圣盾）、892ff95f（上坐骑 10 s 重试间隔）。
- 二进制 ws-pos-pull（f8cf446f + pos_pull/playerbots.diff；新增共享改动：PullEndTrigger 目标站着打我且我已回到拉怪位置即结束拉怪）；路线为 f8cf446f 版（其他副本路线未改）。
- 本轮：realm1=uk, realm2=up, realm3=nexus, realm4=hos, realm5=dtk, realm6=an, realm7=hol, realm8=gd。
- 判据：通关与否、死亡、卡住；与各副本历史结果对照。一场判不出比例变化，只用来发现明显退化（卡死、团灭、开圣盾相关的死亡）。
- CoS、ToC 场景配置为本次从模块 .dist 安装（与本机配置逐字相同）；GD、HoS、FoS、ToC、CoS 在 home-mbp 首次运行，会新建角色。

**中止（2026-12-10 20:29）**：用户要求「等本副本稳定了，再统一跑跨副本回归」。8 条线发 `raidtest stop`，各场 aborted 收尾并归档；xd4 未启动。
