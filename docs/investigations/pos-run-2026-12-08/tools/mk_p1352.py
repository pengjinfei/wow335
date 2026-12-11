from pathlib import Path
import hashlib, re, subprocess
inv = Path.home() / "IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08"
pb = Path.home() / "IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots"
route = pb / "data/dungeon-routes/658-pit-of-saron.route"
r = route.read_text()
a = "pack 1352 1019.1 -121.8 623.8 radius=0.0 side=0 elite=1 spawns=201889 # 1xWrathbone Skeleton"
b = ("pack 1352 1019.1 -121.8 623.8 radius=0.0 side=0 elite=1 spawns=201889 hold=1013.9,-125.7,622.8 "
     "from=1013.9,-125.7,622.8 pull=10 stay=1 # 1xWrathbone Skeleton (hold/from at node 1343, 6.5 yd off: pulled "
     "from 12 yd the tank walked back down to 987,-140 and the Skeleton never left its spot 15 yd above, in combat "
     "on heal threat, 100-130 s in pos_open/icyfw/forge2 and 300 s to an abort in pos_open2 r4; pack 1376 is 27 yd on)")
assert r.count(a) == 1
route.write_text(r.replace(a, b))
rsha = hashlib.sha256(route.read_bytes()).hexdigest()
s = (inv / "pos_open2/run.py").read_text()
first = s.split("\n", 1)[0]
for x, y in [(first, '"""Heroic Pit of Saron full run, pos_p1352: pos_open2 + route pack 1352 fought at node 1343 next to it'),
             ("python3 pos_open2/run.py                # preflight only", "python3 pos_p1352/run.py                # preflight only"),
             ("python3 pos_open2/run.py --run          # launch", "python3 pos_p1352/run.py --run          # launch"),
             ("|open2|xd5|", "|open2|p1352|xd5|"),
             ('route sha256 is not the pos_open2 route', 'route sha256 is not the pos_p1352 route')]:
    assert s.count(x) == 1, x
    s = s.replace(x, y)
s, n = re.subn(r'ROUTE_SHA = "[0-9a-f]{64}"', f'ROUTE_SHA = "{rsha}"', s); assert n == 1
d = inv / "pos_p1352"; d.mkdir(exist_ok=True)
(d / "run.py").write_text(s)
(d / "route.diff").write_text(subprocess.run(["git", "diff", "--", "data/dungeon-routes/658-pit-of-saron.route"], cwd=pb, capture_output=True, text=True).stdout)
(d / "PLAN.md").write_text("""# pos_p1352：pack 1352 在它旁边打（2026-12-11，home-mbp）

- 依据：pos_open2 r4 在 1343 码 300 s 无进展中止。单只 Wrathbone Skeleton（spawn 201889，1019.1,-121.8,623.8）被坦克 12 码拉到后，坦克退回下坡营地 987.6,-139.8（低 13 码），骷髅整场站在出生点、满血、在战斗中（威胁全来自治疗），队伍等「in combat」。各批该怪战斗时长常见 15–60 s，长尾 97/107/108/133 s，pos_open2 r4 301 s。
- 改（只改路线，二进制同 pos_open2 ws-pos-open2）：hold=from=节点 1343（1013.9,-125.7,622.8，离骷髅 6.5 码）pull=10 stay=1。pack 1330 已清；pack 1376 离骷髅 27 码。
- 指标：pack 1352 战斗时长；整本击杀 / 0 死亡 / 无中止。门槛：最终配置连续 16 场全击杀零死亡无中止后才开跨副本回归。
""")
print("ok", rsha)
