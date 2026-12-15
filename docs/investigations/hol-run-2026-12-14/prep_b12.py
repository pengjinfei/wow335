import re, subprocess
p = "run.py"; s = open(p).read()
old = "b10+: same binary + route V2: packs 627/655 fight= node 602, hold= node 583 - off pack 655's patrol."
assert s.count(old) == 1
s = s.replace(old, old + "\nb12+: same binary + route V3: the patrol pack 655 pulled first (along 624) from (1330,-178) at 12 yd.")
sha = open("/private/tmp/hol-ro-2XFfA64O/v3.sha").read().split()[0]
s, n = re.subn(r'^PLAYERBOTS_DIFF_SHA = "[0-9a-f]{64}"', f'PLAYERBOTS_DIFF_SHA = "{sha}"', s, flags=re.M)
assert n == 1
open(p, "w").write(s)
c = open("chain5.sh").read()
for a, b in [("b10 and b11 (ws-hol-t1 + G1 S1 R1 V1 V2)", "b12 and b13 (ws-hol-t1 + G1 S1 R1 V1 V2 V3)"), ("for batch in b10 b11; do", "for batch in b12 b13; do")]:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open("chain6.sh", "w").write(c)
open("PLAN.md", "a").write("""
## b12、b13：同一二进制 + 路线 V3（playerbots diff %s…）

依据：子 agent 独立判读，加上 WoW-Pro 攻略（只写了一句"小心拉"，没有给顺序，所以先拉巡逻是按机制推的）。

| 项 | 改动 | 只有它影响的计数（`python3 v3check.py <批>`） | 基线 b8–b11（32 场） | 期望 |
|---|---|---|---|---|
| V3 | 655 改成 along 624，排在 627 前；from=(1330,-178,52.3)、pull=12、spotwait=90 | 655 先打到非坦克 / 和 627 同一场战斗（相隔 15 秒内）/ 655 先于 627 被拉 | 5 / 3 / 0 | 0 / 0 / 16 |

风险：路线文件仍保留 `clear=126955:20`；如果巡逻 90 秒内没进 12 码，坦克会直接走过去找它。连续 16 场从 b12 重新算。
""" % sha[:8])
