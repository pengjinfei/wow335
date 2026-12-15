# VH 历史对照（12-11 至 12-15）

取 Mac 上 12-1* 调查中有原始事件的 11 场 VH，路径见下。版本不同，只用于定位。全通，四场共六死，七场零死亡。segments 重叠计数不可累加。anomalies 无治疗滞留脱战、combat_holder 或 evade。nearmiss 最高为 30963 普攻，4 场共 7 次。

|批次及回放秒|直接伤害与第一偏离|复查|
|---|---|---|
|regress-uk q1 r1 532|牧师 528–531 s 停在南门东侧 16 码，坦克已回门边。525.7 s 箭雨后 13080，531.741 三只先选牧师，532.179–209 共 15086，532.241 才被坦克正义之锤命中两只。|按守门怪引导错开刷怪。|
|regress-dtk q1 r1 793|盗贼在南门背打 30893，坦克隔 5.2 码。箭雨后 14136，793.280 四怪首选盗贼，10 ms 后四击共 17548。|坦克接住守门怪不能保证接住新怪。|
|regress 12-11 r1 r1 165|萨满仍在上波附近，坦克 155 秒在中场，两个 30666 先选法师再转萨满，160 s 坦克距萨满 33.5 码。|独立看精英开门和队伍掉队。|
|regress-gd r1 r1 956、959、962|坦克在另一侧追击通向封印的小怪。盗贼、萨满、法师留在 30660 与增援一侧先后死亡。952 s 新一组先选盗贼。|单列坦克与守门怪分离时间，不能把三死当成三次独立开门。|

用 first.py 逐只取首次 creature_engage，分别数首目标、接敌 1 秒内近战对非坦造成正伤的怪、同一人 100 ms 内的三连击（不重叠）。307 只普通增援，96 只先选坦克、205 只先选其他队员、6 只其他目标，47 只在 1 秒内打伤非坦。四次三连击中，两次是以上牧师和盗贼，另两次是 regress-hos r1 r1 508.165 / 830.164，队员存活。192 只精英 68 只先选非坦，10 只在 1 秒内打伤非坦。

样本目录，按下列顺序链接为 realm1–realm11，再向 first.py 传父目录。

```
docs/investigations/hol-run-2026-12-12/reg_b/realm3
docs/investigations/regress-2026-12-11/r1/realm1
docs/investigations/regress-2026-12-11/r2/realm1
docs/investigations/regress-ak-2026-12-13/r1/realm1
docs/investigations/regress-ak-2026-12-13/r2/realm2
docs/investigations/regress-dtk-2026-12-13/q1/realm1
docs/investigations/regress-gd-2026-12-12/r1/realm1
docs/investigations/regress-gd-2026-12-12/r2/realm2
docs/investigations/regress-gd-2026-12-12b/q1/realm1
docs/investigations/regress-hos-2026-12-15/r1/realm1
docs/investigations/regress-uk-2026-12-13/q1/realm1
```
