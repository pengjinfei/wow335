"""Shields before heals: the priest's Power Word: Shield 48066 on a member at 60% health or more while another member
(the priest included) stood under 45%. Each such cast is a global cooldown the low member did not get.

usage: shieldfirst.py <batch or realm dir>... [--list]
"""
import collections
import gzip
import json
from pathlib import Path
import sys

SHIELD, HIGH, LOW = "48066", 0.60, 0.45


def scan(lane):
    hp, alive, priests = {}, {}, set()
    for line in gzip.open(lane / "events.tsv.gz", "rt"):
        t, kind, src, dst, spell, _, _, text = line.rstrip("\n").split("\t", 7)
        if text.startswith("resource:hp="):
            a, b = map(int, text[12:].split()[0].split("/"))
            hp[src], alive[src] = (a / b if b else 1), a > 0
        elif text.startswith("heal_strategies:"):
            priests.add(src)
        elif kind == "spell" and spell == SHIELD and src in priests and hp.get(dst, 0) >= HIGH:
            low = [(round(100 * v), who) for who, v in hp.items() if who != dst and alive.get(who) and v < LOW]
            if low:
                yield int(t) / 1000, dst, round(100 * hp[dst]), min(low)


def main():
    per = collections.defaultdict(lambda: [0, 0])
    for arg in (Path(a) for a in sys.argv[1:] if Path(a).is_dir()):
        for lane in sorted(arg.glob("realm*")) or [arg]:
            if not (lane / "events.tsv.gz").exists():
                continue
            name = json.loads((lane / "terminal.json").read_text())["scenario"]
            per[name][0] += 1
            for t, to, pct, (low, who) in scan(lane):
                per[name][1] += 1
                if "--list" in sys.argv:
                    print(name, f"{lane.parent.name}/{lane.name}", f"{t:.1f}", f"shield_to={to}@{pct}%", f"low={who}@{low}%",
                          sep="\t")
    total = [0, 0]
    for name, (runs, n) in sorted(per.items()):
        print(f"{name}\truns={runs}\tshields_past_a_low_member={n}")
        total[0] += runs
        total[1] += n
    print(f"total\truns={total[0]}\tshields_past_a_low_member={total[1]}")


if __name__ == "__main__":
    main()
