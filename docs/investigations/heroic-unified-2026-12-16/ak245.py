"""Tank minimum health and first big heal after the first engage of pack 245's Spell Flinger (30278) in Ahn'kahet runs."""
import gzip, sys
from pathlib import Path
for lane in map(Path, sys.argv[1:]):
    f = lane / "events.tsv.gz"
    if not f.exists(): continue
    tank = t0 = None; low = (9e9, 0); heal = None; blast = []
    for line in gzip.open(f, "rt"):
        t, kind, src, dst, spell, entry, amount, text = line.rstrip("\n").split("\t", 7)
        t = int(t) / 1000
        if text.startswith("tank_state:"):
            tank = tank or src
            if t0 and t <= t0 + 20:
                hp = int(text.split("hp=")[1].split()[0]); low = min(low, (hp, round(t - t0, 1)))
        elif t0 is None and text.startswith("creature_engage:") and entry == "30278" and 300 < t < 700:
            t0 = t
        elif t0 and t <= t0 + 20:
            if kind == "damage" and dst == tank and spell == "59102": blast.append((round(t - t0, 1), int(amount)))
            if heal is None and text.startswith("heal:") and dst == tank and int(amount) >= 1500: heal = round(t - t0, 1)
    if t0: print(f"{lane.parent.name}/{lane.name}", f"engage={t0:.0f}s", f"tank_min={low[0]}@+{low[1]}s", f"first_heal=+{heal}s", f"blast={blast}")
