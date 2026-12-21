# 第 40 轮 · 单独撤回延后控制

[第 39 轮](FINDINGS-round39.md)的 950 团灭及真人、全批与偏离三项对照见 H5-05。此前 699 的呼救依据见[第 39 轮方案](PLAN-round39.md)。本轮仅检验 3415f3bd 整体撤回的影响，不能把路线开关和控制时机独立归因。两个 Mac 保持 ln3 和 hn3 每条线路的副本、配置与装备，改用 ln4 和 hn4，b69a574e，ws-m46-1221。WSL 的 wn3 为前轮独立对照，不并入。

独立只读审查确认三文件为原提交的精确逆补丁，与 f4d72763 相比只保留防恐。无必改项。按审查意见复核 699 坦克承伤和其他副本施法者先接风险。950 看旧骷髅是否让同一末怪无人转火，同时核对 377、第二簇、过桥与首领伤亡。不能靠未重现一次判断消除，仍需修复明知失效的标记。各批死亡都检查回放。

在 fix30 下运行。首条按日志文字统计，旧骷髅若随后参加本组战斗则另计。第 39 轮候选两对分别 1089 和 1 行，只有前者未接战。其他指标沿用上轮命令，将批次换为 ln4 hn4。

```bash
for b in ln3 hn3 ln4 hn4; do
  for f in "$D/$b"/realm*/Playerbots.txt.gz; do
    echo "$f"
    gzip -dc "$f" | grep -aE '^cc last: .*combat=false' | grep -v 'skull on none' | sort | uniq -c
  done
  python3 cc_open.py "$D" "$b" | awk '{n[$4]++;if ($8!="-" && $8>-100 && $8<100 && $9=="caster")a[$4]++}END{for(k in n)print k,n[k],a[k]+0}'
  python3 ../fix29/gd_contact.py "$D" "$b" | awk '$3==699 || $3==377'
  python3 ../fix29/crossgap.py "$D" "$b" --list
  python3 contact.py "$D" "$b"
  python3 ward.py "$D" "$b"
done
```
