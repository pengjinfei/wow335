#!/usr/bin/env python3
"""治疗首次死亡瞬间的位置几何 —— ab-arms.sh 的第二/第三类数。

用法: ab-arms-geo.py <geo-file> <route-file> <arm label A|B>
  geo-file 每行: <arm>|R<realm>|<runid>|<tank pos 或 ?>|<healer pos 或 ?>
  route-file: 619-ahnkahet.route（取 pack/boss 行的 x,y,z 当怪堆中心）
输出: 治疗↔坦克脱节程度、治疗是否比坦克更贴近怪堆。

为什么用「治疗首次死亡瞬间」当采样点：那是队伍崩掉的时刻，位置能直接反映
「计划有没有约束住跟随者」。用坦克的最后位置会偏 —— 坦克常是唯一会回撤的那个。
"""
import sys
from math import dist


def main():
    geo_path, route_path, arm = sys.argv[1], sys.argv[2], sys.argv[3]
    packs = []
    for line in open(route_path, encoding="utf-8"):
        p = line.split()
        if len(p) >= 5 and p[0] in ("pack", "boss"):
            packs.append((float(p[2]), float(p[3]), float(p[4])))

    rows = []
    for line in open(geo_path, encoding="utf-8"):
        f = line.rstrip("\n").split("|")
        if len(f) < 5 or f[0] != arm:
            continue
        if f[3] == "?" or f[4] == "?":
            continue
        tank = [float(v) for v in f[3].split(",")]
        heal = [float(v) for v in f[4].split(",")]
        rows.append((dist(tank, heal),
                     min(dist(tank, q) for q in packs),
                     min(dist(heal, q) for q in packs)))

    n = len(rows)
    if not n:
        print("  （该臂没有带位置的 wipe 场次）")
        return

    gap = sorted(r[0] for r in rows)
    print(f"  脱节（治疗↔坦克，死亡瞬间） n={n}  中位 {gap[n // 2]:.1f} 码"
          f"   >25 码 {sum(1 for d in gap if d > 25)} 场 ({100 * sum(1 for d in gap if d > 25) // n}%)"
          f"   >40 码 {sum(1 for d in gap if d > 40)} 场 ({100 * sum(1 for d in gap if d > 40) // n}%)")
    closer = sum(1 for _, dt, dh in rows if dh < dt)
    dt = sorted(r[1] for r in rows)
    dh = sorted(r[2] for r in rows)
    print(f"  治疗比坦克更贴近怪堆: {closer} 场 ({100 * closer // n}%)"
          f"   到最近怪堆中位: 坦克 {dt[n // 2]:.1f} 码 / 治疗 {dh[n // 2]:.1f} 码")


if __name__ == "__main__":
    main()