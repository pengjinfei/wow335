from pathlib import Path
import hashlib, re, subprocess, shutil
inv = Path.home() / "IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08"
core = Path.home() / "IdeaProjects/github/wow335/azerothcore-wotlk"
pb = core / "modules/mod-playerbots"
shutil.copy(core / "var/build/obj/src/server/apps/worldserver", core / "var/bin/ws-pos-lowatk")
sha = hashlib.sha256((core / "var/bin/ws-pos-lowatk").read_bytes()).hexdigest()
s = (inv / "pos_p1352/run.py").read_text()
first = s.split("\n", 1)[0]
for a, b in [(first, '"""Heroic Pit of Saron full run, pos_lowatk: pos_p1352 + rogue Cloak of Shadows / mage Ice Block at low health while attacked (pos_lowatk/playerbots.diff)'),
             ("python3 pos_p1352/run.py                # preflight only", "python3 pos_lowatk/run.py                # preflight only"),
             ("python3 pos_p1352/run.py --run          # launch", "python3 pos_lowatk/run.py --run          # launch"),
             ('BINARY = CORE / "var/bin/ws-pos-open2"', 'BINARY = CORE / "var/bin/ws-pos-lowatk"'),
             ("|open2|p1352|xd5|", "|open2|p1352|lowatk|xd5|"),
             ('route sha256 is not the pos_p1352 route', 'route sha256 is not the pos_lowatk route')]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
s, n = re.subn(r'BINARY_SHA = "[0-9a-f]{64}"', f'BINARY_SHA = "{sha}"', s); assert n == 1
d = inv / "pos_lowatk"; d.mkdir(exist_ok=True)
(d / "run.py").write_text(s)
(d / "playerbots.diff").write_text(subprocess.run(["git", "diff"], cwd=pb, capture_output=True, text=True).stdout)
(d / "PLAN.md").write_text("""# pos_lowatk：低血且被打时盗贼斗篷 / 法师冰箱（2026-12-11，home-mbp）

- 依据：pos_p1352 r8 盗贼被 Wrathbone Coldwraith 两发寒冰箭（9.9k+9.0k）从满血到死，46% 停留 3.4 s；斗篷只挂在 critical health（25%）上，从 46% 一下到 0 没机会开。法师两次（pos_open2 r8、pos_hold1441 r7）被 FW 两下（9.5k+7k）打死，冰箱同样只挂 25%。
- 改（职业共享层）：新触发器 low health attacked（低于 LowHealth 45% 且 getAttackers 非空）；盗贼 → cloak of shadows（ACTION_HIGH+10，高于闪避），法师 → ice block（88，低于 critical 的 90）。
- 路线同 pos_p1352。
- 指标：死亡；斗篷/冰箱施放次数与时机；整本击杀 / 0 死亡 / 无中止。开回归门槛：最终配置连续 16 场全击杀零死亡无中止。
""")
print("ok", sha)
