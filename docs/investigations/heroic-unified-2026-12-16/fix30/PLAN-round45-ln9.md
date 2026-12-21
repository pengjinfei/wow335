# 第 45 轮 · 到位后集合与暴击前的仇恨

对齐[第 43 轮](FINDINGS-round43.md)的三台机器、路号和分配。22 场含 11 古达克、7 达克萨隆和 4 城堡。除了已在第 44 轮单独核验的[拉怪视线](PLAN-pull-los.md)，只改首次到达集合点的计时、元素萨满的暴击前仇恨。古达克路线与第 43 轮逐字相同，和第 44 轮旧水边落点分开观察。装备、角色和规则不变。

1. [39a72fc2 首次到位](PLAN-arrival.md)和 57bf5584 坡岸。先在 8 码范围内真正到达，再等同伴。看日志实际消耗时间、是否 1130 全部清鱼、1150 坦克先接、过桥后是否又回到下层。检查其余本里队伍是否反复往返。独立复审确认先到位再去拉怪点的分支不会漏，首次到位不会重复刷新。
2. [82186821 萨满](PLAN-burst.md)。比较读条及瞬发、仇恨差额、转向且被普攻、与雷霆风暴相邻的命中、战中低蓝、施放次数和完成时长。用实际命中作为分母，仇恨表不完整者单列。
3. 继续验证预控不会先开、骷髅先选参战目标、无长时间重复变形、无不可见目标反复尝试、377 和后续巡逻的首接、699 首伤、治疗躲暗影虚空的回头和顺劈。没有同样条件时保留疑点。

```bash
set -- ln9 hn9 wn9
python3 fix30/arrival.py "$D" 1742.5 752.5 117.53 "$@"
for f in bank keystone contact cc_open release void pull_los; do python3 "fix30/$f.py" "$D" "$@"; done
for b do
  python3 fix30/killorder.py "$D/$b"
  for f in "$D/$b"/realm*/Playerbots.txt.gz; do
    echo "$f"
    gzip -dc "$f" | grep -aE 'reached hold|item=37 along=813|item=58 along=1130|item=59 along=1150'
  done
done
python3 fix30/burst.py "$D" "$@" >burst.tsv
awk '{k=($8=="-"?"unknown":($8<6000?"low":"high"));n[k]++;a[k]+=$10;b[k]+=($11>0);h[k]+=$11}END{for(k in n)print k,n[k],a[k],b[k],h[k]}' burst.tsv
python3 fix30/flight.py "$D" "$@" >shots.tsv 2>mana.tsv
awk '{n[$7]++;a[$7]+=$8;h[$7]+=($9>0)} END{for(k in n)print k,n[k],a[k],h[k]}' shots.tsv
```

若专项稳定，在同一二进制上按第 36 轮的机器、路号与副本分布跑 16 本 66 场。沿用当时零中止、零团灭、至少 63 场零死亡的门槛，另检查跳过路线和关键机制。原始目录保存在管理库旁的数据目录，死亡必须回看截图并通过死亡表检查。

三机源代码均为 57bf5584，二进制 ws-m51-1221，按各机编译产物核对 SHA-256。

## 执行变更

三机已构建。管理库离线包外发未获授权，仅用本机产物顺序执行 [local45.plans](local45.plans)。ln9、ln9b、ln9c 分别沿用原 ln9、hn9、wn9 计划的每一路，无须向其他机器传输资料。复核命令相应改为 `set -- ln9 ln9b ln9c`。后两批与第 43 轮不再同机，跨平台时延和吞吐不可直接对比。原始证据仅在本机保存。
