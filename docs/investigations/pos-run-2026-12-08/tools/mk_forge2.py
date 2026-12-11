from pathlib import Path
import hashlib, re, subprocess
inv = Path.home() / "IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08"
pb = Path.home() / "IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots"
route = pb / "data/dungeon-routes/658-pit-of-saron.route"
r = route.read_text()
a = "sent=1 hold=834.0,72.0,510.5 from=853.0,52.0,514.4 pull=33 cc=0 stay=1  # first ambush (hold on the flat west of "
b = "sent=1 hold=840.0,64.0,511.6 from=853.0,52.0,514.4 pull=33 cc=0 stay=1  # first ambush (hold on the flat west of "
assert r.count(a) == 1
r = r.replace(a, b)
a2 = "pos_hold1441 r5 tank dead; "
b2 = ("pos_hold1441 r5 tank dead; 840,64 is 16 yd from its middle and still inside areatrigger 5578 (859.3,44.4 r=34.5) "
      "that starts the ambush - at 834,72, 37 yd out, nobody walked in and the run stood 300 s, pos_forge r6; ")
assert r.count(a2) == 1
route.write_text(r.replace(a2, b2))
rsha = hashlib.sha256(route.read_bytes()).hexdigest()
s = (inv / "pos_forge/run.py").read_text()
first = s.split("\n", 1)[0]
for x, y in [(first, '"""Heroic Pit of Saron full run, pos_forge2: pos_icyfw + route first-ambush hold at 840,64 (off the Forge cylinder, inside areatrigger 5578)'),
             ("python3 pos_forge/run.py                # preflight only", "python3 pos_forge2/run.py                # preflight only"),
             ("python3 pos_forge/run.py --run          # launch", "python3 pos_forge2/run.py --run          # launch"),
             ("|icyfw|forge)/run.py --run\"", "|icyfw|forge|forge2)/run.py --run\""),
             ('route sha256 is not the pos_forge route', 'route sha256 is not the pos_forge2 route')]:
    assert s.count(x) == 1, x
    s = s.replace(x, y)
s, n = re.subn(r'ROUTE_SHA = "[0-9a-f]{64}"', f'ROUTE_SHA = "{rsha}"', s); assert n == 1
d = inv / "pos_forge2"; d.mkdir(exist_ok=True)
(d / "run.py").write_text(s)
(d / "route.diff").write_text(subprocess.run(["git", "diff", "--", "data/dungeon-routes/658-pit-of-saron.route"], cwd=pb, capture_output=True, text=True).stdout)
(d / "PLAN.md").write_text("""# pos_forge2：第一波伏击等候点 840,64（2026-12-11，home-mbp）

- 依据：pos_forge 7/7 击杀全 0 死亡、第一波非坦克承伤 63k→56k，但 r6「holding for sent item=37」300 s 中止：伏击由区域触发器 5578（859.3,44.4 r=34.5）启动，834,72 离圈心 37.4 码在圈外；其余 7 场靠有人走进圈才触发（整本时长 2.6–2.8M → 2.7–3.1M ms）。
- 改（只改路线，二进制同 pos_icyfw）：hold → 840.0,64.0,511.6（离 Forge 圆柱中心 16.1 码，离触发圈心 25.6 码；历史站位 z 511.4–511.8）。
- 指标：伏击是否按时触发（hold 等待时长）、第一波死亡与承伤；整本击杀 / 0 死亡。
""")
print("ok", rsha)
