#!/usr/bin/env python3
"""Per bot: runs of consecutive executed actions that are only "drop target"/"dps assist" (>= MIN_DROPS drop targets).
Reads Playerbots.txt.gz (no timestamps: counts are ticks). Slot = alphabetical order of the five bot names.
usage: droploop_bots.py <data dir> <batch glob>..."""
import collections, fnmatch, gzip, json, re, sys
from pathlib import Path
OKRE = re.compile(r"^(\S+) A:(.+) - OK$")
MIN_DROPS = 20
data, pats = Path(sys.argv[1]), sys.argv[2:]
tot = collections.defaultdict(lambda: [0, 0])  # (group, scen, slot) -> [runs of drops, drop ticks]
for batch in sorted(data.iterdir()):
    if not batch.is_dir() or not any(fnmatch.fnmatch(batch.name, p) for p in pats):
        continue
    group = "baseline" if batch.name.startswith("r") else "fixed"
    for log in sorted(batch.glob("realm*/Playerbots.txt.gz")):
        scen = json.loads((log.parent / "terminal.json").read_text())["scenario"].replace("heroic-", "").split("-run")[0]
        cur = collections.defaultdict(int)
        res = collections.defaultdict(list)
        with gzip.open(log, "rt", errors="replace") as f:
            for line in f:
                if " A:" not in line or not line.endswith(" - OK\n"):
                    continue
                m = OKRE.match(line.rstrip("\n"))
                if not m:
                    continue
                name, act = m.groups()
                if act == "drop target":
                    cur[name] += 1
                elif act != "dps assist":
                    if cur[name] >= MIN_DROPS:
                        res[name].append(cur[name])
                    cur[name] = 0
        for name, n in cur.items():
            if n >= MIN_DROPS:
                res[name].append(n)
        names = sorted(set(cur) | set(res))
        names = [n for n in names if n.endswith("five")][:5] if len(names) > 5 else names
        for slot, name in enumerate(names):
            for n in res.get(name, []):
                tot[(group, scen, slot)][0] += 1
                tot[(group, scen, slot)][1] += n
        print(f"{batch.name}/{log.parent.name} {scen} " + " ".join(f"s{names.index(n)}:{len(v)}/{sum(v)}" for n, v in sorted(res.items()) if n in names), flush=True)
print("\n(group, scenario, slot): loops, drop ticks   [slot 0 tank, 1 priest, 2 rogue, 3 mage, 4 shaman]")
for k in sorted(tot):
    print(k, tot[k])
