# 第 46 轮 · 普通怪组拉怪视线

[上轮](FINDINGS-round45.md) hn9/realm5 只剩不可见目标和闷棍目标。5b3327c4 是 57bf5584 之上唯一改动，[真人处理、历史、机制、两次复审和静态探针](PLAN-sidestep.md)。三机 ws-m52-1221 分别增量一个对象，其他输入沿用上轮。ln10、wn10 跑城堡 8+6，hn10 同 hn9 分配，古达克 4、达克萨隆 2、城堡 2。总计 22 场。

核对城堡 1084 的显式开怪，铁盔 #157 是否在视线内，闷棍是否还在，横移后是否引到邻组，坦克能否成功拉回。其他各本同查。检查桥下、回拉、控场、切换和萨满仇恨见[前轮计数](PLAN-round45.md)。每次中止复盘，每次死亡查回放、逐秒轨迹并填死亡表。无同条件重试时保留未验证。零中止、零团灭且无目标跳过和新回归，再在相同版本跑 16 本 66 场，门槛同第 36 轮，至少 63 场零死亡。

```bash
set -- ln10 hn10 wn10
python3 fix30/check_sidestep.py
python3 fix30/iron.py "$D"
python3 fix30/pull_los.py "$D" "$@"
for b do
  for f in "$D/$b"/realm*/Playerbots.txt.gz; do
    echo "$f"
    gzip -dc "$f" | grep -aE '^dungeon-run .* (sidestep |skip item=|pull item=.*along=1084 )'
  done
done
```
