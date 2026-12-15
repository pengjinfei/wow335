p = "run.py"; s = open(p).read()
old = "b17+: same binary + route V6 on top: pack 1180's group held at node 1168."
assert s.count(old) == 1
sha = open("/private/tmp/hol-ro-2XFfA64O/mm/ov.sha").read().split()[0]
s = s.replace(old, old + f"\nb18: same binary and route + map 602 navmesh regenerated (mmaps_generator 602, mapsOverrides 602 walkableHeight 13; tiles sha-of-shas {sha[:12]}; originals in /private/tmp/hol-ro-2XFfA64O/mm/orig).")
open(p, "w").write(s)
c = open("chain10.sh").read()
for a, b in [("b17 and b18 (ws-hol-t1 + G1 S1 R1 V1 V2 V4 V5 V4' V6)", "b18 alone (ws-hol-t1 + G1 S1 R1 V1 V2 V4 V5 V4' V6 + navmesh 602 walkableHeight 13)"), ("for batch in b17 b18; do", "for batch in b18; do")]:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open("chain11.sh", "w").write(c)
open("PLAN.md", "a").write(f"""
## b18：b17 的输入 + 重生 602 导航网格（用户 12-14 选了方案 B）

起因：熔渣坑的坑面是副本模型，在 z 23.23；它下面 3.1 码还有一层地形，在 z 20.2。两层之间的高度够站人，生成网格时两层都被当成能走的地面。bot 沿下层寻路，就走到了坑面下面，看不见上面的熔渣。b13、b16 各死 1 人。
改法：`mmaps-config.yaml` 加 `mapsOverrides: "602": walkableHeight: 13`（3.47 码，原来是 6 = 1.6 码），然后 `mmaps_generator 602`。同一文件里黑暗深渊（48）用 `cellSizeVertical` 处理过同类的地下层。
离线对比（`navgrid.py`）：坑区原来两层重叠的部分只剩上层。注意新网格是用当前生成器重生的：同样用默认配置重生，602 也会从 6.0 万个多边形变成 17.2 万个（覆盖项版是 16.9 万），所以这批检验的是整张新网格。
离线连通性脚本（`navconn.py`）跨 tile 的拼接不可靠，连旧网格都被它判出断开，所以靠这一批实测。旧文件备份在私有目录 `mm/orig`，卡住就换回去。

| 项 | 改动 | 只有它影响的计数 | 基线 | 期望 |
|---|---|---|---|---|
| N1 | 602 导航网格 | `python3 pithole.py <批>`：坦克掉到坑面下层的场次 | b8–b16 每批 0–3 场 | 0 |
| N1 | 同上 | 路线卡住或中止 | b1–b17 | 0 |
| N1 | 同上 | `python3 slagtank.py <批>`：坦克在 15 码外时熔渣打非坦克的次数 | 21–129 | 下降 |
""")
