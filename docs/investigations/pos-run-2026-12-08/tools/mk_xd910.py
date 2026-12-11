from pathlib import Path
import shutil
inv = Path.home() / "IdeaProjects/github/wow335/docs/investigations/pos-run-2026-12-08"
OLD = "e30de58d3743a85b3c6fb54dae1f3e1aa46c65c5022796d76064344fe8e6b0de"
NEW = "1f960935c3c318a18de58ba0e4f5c03de32dcf3436d7eb69c0e6f0900819e685"
for name, src in [("xd9", "xd7"), ("xd10", "xd8")]:
    s = (inv / src / "run.py").read_text()
    for a, b in [(f"regression {src}:", f"regression {name}:"), (f"python3 {src}/run.py ", f"python3 {name}/run.py "),
                 ("ws-pos-open2", "ws-pos-lowatk"), ("pos_open2/playerbots.diff", "pos_lowatk/playerbots.diff"), (OLD, NEW),
                 ("|xd7|xd8|", "|xd7|xd8|xd9|xd10|lowatk|lowatk2|")]:
        assert a in s, (name, a)
        s = s.replace(a, b)
    d = inv / name; d.mkdir(exist_ok=True)
    (d / "run.py").write_text(s)
    shutil.copy(inv / "pos_lowatk/playerbots.diff", d / "playerbots.diff")
    wave = s.split(" - lanes ")[1].split("; routes")[0]
    (d / "PLAN.md").write_text(f"""# {name}：共享层跨副本回归（2026-12-11，home-mbp）

- 门槛已满足：PoS 最终配置 pos_lowatk + pos_lowatk2 连续 16 场全击杀、零死亡、无中止。用户：「等本副本稳定通关后，再统一跑跨副本回归（每个副本一场）」。
- 二进制 ws-pos-lowatk（f8cf446f + pos_lowatk/playerbots.diff）。待回归共享改动：d9f028aa、d135fbdf、892ff95f（已提交）；工作区：PullEnd 站桩施法怪、治疗走近死区与近距离无视线走向目标、OpeningThreatMultiplier（本次进战斗头 4 s 内非坦克 AoE/DoT 只打已进战斗的怪）、低血且被打时盗贼斗篷/法师冰箱、圣骑 RD trace 扩到 658。
- 本轮：lanes {wave}。
- 判据：通关、死亡、卡住；与各副本历史对照（xd1/xd2 为旧二进制的同口径一场）。一场只用来发现明显退化。
""")
print("ok")
