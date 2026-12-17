"""Drop-target livelock: per bot, runs of consecutive AI ticks whose only successful action is `drop target`.
A tick = lines between '--- AI Tick ---' markers of one bot. usage: droploop.py <data root> [min ticks]"""
import collections, gzip, json, sys
from pathlib import Path
root = Path(sys.argv[1]); MIN = int(sys.argv[2]) if len(sys.argv) > 2 else 20
tot = collections.defaultdict(collections.Counter)
for b in sorted(p for p in root.iterdir() if p.is_dir() and p.name[0] in "rfv" and p.name[1:].isdigit()):
    for lane in sorted(b.glob("realm*")):
        scen = json.loads((lane / "terminal.json").read_text())["scenario"].replace("heroic-", "").split("-run")[0]
        grp = "base" if b.name[0] == "r" else ("f1" if b.name == "f1" else "fix")
        run = collections.Counter(); last_ok = {}; avoid_pushed = collections.Counter(); loops = []
        for line in gzip.open(lane / "Playerbots.txt.gz", "rt", errors="replace"):
            sp = line.find(" ")
            if sp < 0: continue
            bot, rest = line[:sp], line[sp + 1:]
            if rest.startswith("--- AI Tick"):
                ok = last_ok.pop(bot, None)
                if ok == "drop target":
                    run[bot] += 1
                elif ok is not None:
                    if run[bot] >= MIN: loops.append((bot, run[bot]))
                    run[bot] = 0
            elif rest.startswith("A:") and rest.rstrip().endswith("- OK"):
                last_ok.setdefault(bot, rest[2:rest.rfind(" - OK")])
        for bot, n in run.items():
            if n >= MIN: loops.append((bot, n))
        tot[(grp, scen)]["runs"] += 1
        if loops:
            tot[(grp, scen)]["runs_with"] += 1
            tot[(grp, scen)]["loops"] += len(loops)
            tot[(grp, scen)]["ticks"] += sum(n for _, n in loops)
            print(grp, b.name, lane.name, scen, " ".join(f"{bot[-6:-4]}x{n}" for bot, n in loops))
print()
for k, c in sorted(tot.items()): print(*k, dict(c))
