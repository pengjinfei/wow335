from pathlib import Path
import hashlib, re, subprocess, shutil
inv = Path.home() / "IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08"
core = Path.home() / "IdeaProjects/github/wow335/azerothcore-wotlk"
pb = core / "modules/mod-playerbots"
shutil.copy(core / "var/build/obj/src/server/apps/worldserver", core / "var/bin/ws-pos-open2")
sha = hashlib.sha256((core / "var/bin/ws-pos-open2").read_bytes()).hexdigest()
s = (inv / "pos_forge2/run.py").read_text()
first = s.split("\n", 1)[0]
for a, b in [(first, '"""Heroic Pit of Saron full run, pos_open2: pos_forge2 + the opening AoE/DoT gate limited to the bot\'s first 4 s in combat (pos_open2/playerbots.diff)'),
             ("python3 pos_forge2/run.py                # preflight only", "python3 pos_open2/run.py                # preflight only"),
             ("python3 pos_forge2/run.py --run          # launch", "python3 pos_open2/run.py --run          # launch"),
             ('BINARY = CORE / "var/bin/ws-pos-icyfw"', 'BINARY = CORE / "var/bin/ws-pos-open2"'),
             ("|forge|forge2)/run.py --run\"", "|forge|forge2|open2|xd5|xd6|xd7|xd8)/run.py --run\""),
             ('route sha256 is not the pos_forge2 route', 'route sha256 is not the pos_open2 route')]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
s, n = re.subn(r'BINARY_SHA = "[0-9a-f]{64}"', f'BINARY_SHA = "{sha}"', s); assert n == 1
d = inv / "pos_open2"; d.mkdir(exist_ok=True)
(d / "run.py").write_text(s)
(d / "playerbots.diff").write_text(subprocess.run(["git", "diff"], cwd=pb, capture_output=True, text=True).stdout)
(d / "PLAN.md").write_text("""# pos_open2：开怪限制只管进战斗头 4 秒（2026-12-11，home-mbp）

- 依据：跨副本回归 xd5 的 UP（realm2）在斯卡迪甬道段盗贼死、随后 300 s 卡住中止；同段前 1000 s 法师暴风雪 13→3 次（跳数 102→24）、烈焰风暴 19→3 次（对照 xd1）。OpeningThreatMultiplier 原规则「任一攻击者进战斗不到 4 s 就不放 AoE/DoT」在持续来怪的场合几乎一直生效。
- 改（共享层）：只在本 bot 本次进战斗后的头 4 s 内拦；战斗中途新来的怪不再触发。脱战重置。
- 其余同 pos_forge2。xd6 已中止（旧二进制），回归将用本二进制重跑。
- 指标：二次伏击半段坦克 ≤10% 次数（open 前 9/47、open 后 1/30）、整本击杀 / 0 死亡。
""")
print("ok", sha)
