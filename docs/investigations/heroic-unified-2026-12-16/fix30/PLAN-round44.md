# 第 44 轮 · 验证拉怪视线和两项单撤

[第 43 轮](FINDINGS-round43.md)的开怪停滞和放弃鱼独立检验。三行对照、技能射程及独立审查见[拉怪视线](PLAN-pull-los.md)和[坡岸](PLAN-bank.md)。不改队伍、装备、难度、引擎或中止条件。新增分支提取实际条件编译桩程序，2048 种输入中只有满足全部条件的三种专精策略组合会切换。复核拒绝所有十字的提议已撤。最后审查通过。

| 批次 | 源代码和产物 | 唯一比较对象 |
|---|---|---|
| hn8 | cb8bea0c，ws-m50-1221，2 个增量对象 | 与 hn7 同机同分布，只撤 6084ee30，含恢复 699 的 cc=0。看 813 开怪、其他组法系先接、是否还有原地重试 |
| wn8 | a28c5e1b，ws-m49-1221 | 与 wn7 同机同分布，二进制哈希一致，单撤 06555276，只恢复 1130、1150。看过早放弃、鱼接战及死亡、犀牛与楼层 |
| ln8 | 6061d5f0，ws-m50-1221，6 个增量对象 | 在 a28c5e1b 上只加可见目标选择及防骑技能选择。5 古达克、2 达克萨隆、1 城堡。复核正常拉怪、原地重复受阻、真实转标、过早破控和邻组 |

三份计划 22 场。不能为避免中止直接打闷棍或删除鱼。检查 813 的方块、骷髅、实际拉怪对象、第一发与后续控制。不再出现 18 次原地重试只算安全性证据，未遇见原组合不销项。继续按[上一轮](PLAN-round43.md)逐项复查。若发生事故按回放和死亡表复核，仍有中止或跳过目标时暂停全本验收。

```bash
for b in ln8 hn8 wn8; do
  python3 fix30/pull_los.py "$D" "$b"
  python3 fix30/killorder.py "$D/$b"
  for f in bank keystone contact cc_open release void; do python3 "fix30/$f.py" "$D" "$b"; done
  for f in "$D/$b"/realm*/Playerbots.txt.gz; do
    echo "$f"
    gzip -dc "$f" | grep -aE 'item=37 along=813|item=58 along=1130|item=59 along=1150|^trash cc mark:|^cc skull:'
  done
done
```
