# 第 48 轮计划 · 验证闪电大厅 N1 网格

依据[真实死亡和已验证网格](SLAG-round47.md)。第 47 轮全部自然结束后才切换，跨层问题单独验证。只在本机和 WSL 备份 602 后同步 home-mbp 现有 N1，home-mbp 同版复核。不得修改其他地图、客户端数据、角色、难度、路线或代码。使用 run_m52.py、第 47 轮原二进制。[本机 8 场](lpit48.plans)、[home-mbp 8 场](hpit48.plans)、[WSL 6 场](wpit48.plans)。对照 [12 月 14 日网格配置](../../hol-run-2026-12-14/PLAN.md)与 ov.sha。三机目录逐个检查，仅在 33 个同名 602 文件、旧版和目标校验值都吻合时替换。先验证备份，再切换，出现异常保留备份并回滚。使用绝对路径，限制在 602.mmap 和 602????.mmtile。

- 真人走同一层穿过炉渣坑，坦克先收怪，避免队员单独留在怪群里。重点看坦克下层和坦克治疗同时下层、萨满在上层的场次。三机上轮前 3 场值均为 1/3，其中本机各为 1/1。该分母太小，另与[历史分布](slag-through471.tsv)比。预期坦克穿入坑面下层 0 场、同类死亡 0 次。若触发，按实际地点区分 579 坡道边缘和坑内。
- 兼查 579 集合、655 蒸汽巡逻、全本掉层与遗漏。所有死亡看回放。无死亡只能说明这一批的结果。不能用此轮代替全本回归，也不把未触发复生算作复生策略已验证。

从本调查目录运行。D 为数据目录，M 为管理库，C 为核心，命令中的批次可替换为 lfull471 hfull471 wfull471 复核基线。

```bash
set -- lpit48 hpit48 wpit48
(cd "$M/data/world/mmaps" && shasum -a 256 602* | shasum -a 256)
python3 fix30/slag_floor.py "$D" "$@"
python3 fix30/selfres.py "$D" "$@"
for b do
  python3 "$M/tools/runlab/deathtable.py" --check "$D/$b/DEATHS.md"
  for f in "$D/$b"/realm*/Playerbots.txt.gz; do
    echo "$f"
    gzip -dc "$f" | grep -aE '^dungeon-run .* (skip item=|sidestep |pull item=.*along=(579|655) )'
  done
done
```
