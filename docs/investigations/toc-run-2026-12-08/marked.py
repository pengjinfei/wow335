"""Per batch: outcome, Black Knight phase-3 Marked For Death windows (heroic 67882) and the deaths in them, every
death with its killer entry, and Mind Control (67229) on the leader (slot 0, the tank). Usage: marked.py <batch dir>"""
import gzip, sys
from pathlib import Path

SPEC = {"1176": "tank", "1177": "priest", "1178": "rogue", "1179": "mage", "1180": "shaman"}  # low guid % pattern
for realm in sorted(Path(sys.argv[1]).glob("realm*")):
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(realm / "events.tsv.gz", "rt")]
    slot = {}
    for f in sorted((realm / "rosters").glob("*slot-*.tsv")):
        g = next(l for l in f.read_text().splitlines() if l.startswith("guid")).split("Low: ")[1]
        slot[g] = next(l for l in f.read_text().splitlines() if l.startswith("spec")).split("\t")[1].split("_")[0]
    name = lambda g: slot.get(g, g)
    term = (realm / "terminal.tsv").read_text().split("\t") if (realm / "terminal.tsv").exists() else ["?"] * 7
    bites = [int(r[0]) for r in rows if r[4] == "67875" and r[1] == "damage"]
    end = max(bites) if bites else 0
    deaths = [(int(r[0]), r[2]) for r in rows if r[1] == "death" and r[2] in slot]
    marks = [(int(r[0]), r[3]) for r in rows if r[4] == "67882" and r[1] == "spell"]
    windows = []
    for t, g in marks:
        if name(g) == "paladin" or min(t + 10000, end) - t < 5000:
            continue
        died = any(g == dg and t <= dt <= t + 10500 for dt, dg in deaths)
        windows.append(f"{name(g)}{'+' if died else ''}")
    tank = next((g for g, s in slot.items() if s == "paladin"), None)
    mc = [int(r[0]) // 1000 for r in rows if r[4] == "67229" and r[1] == "state" and r[2] == tank and "aura:on" in r[7]]
    killers = []
    for dt, dg in deaths:
        last = [r for r in rows if r[1] == "damage" and r[3] == dg and dt - 3000 <= int(r[0]) <= dt]
        killers.append(f"{dt // 1000}s {name(dg)}<-{last[-1][5] + ':' + last[-1][4] if last else '?'}")
    print(f"{realm.name} {term[3]} {int(term[4]) // 1000 if term[4].isdigit() else '?'}s "
          f"| P3 marked windows (non-tank >=5s): {' '.join(windows)} | leader MC: {mc} | deaths: {'; '.join(killers)}")
