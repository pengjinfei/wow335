"""Compare upper ambushes. No args: original ten runs. With batch directories: new runs."""
import gzip
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BATCHES = ("gd-2026-12-12", "gd-2026-12-12b", "ak-2026-12-13", "uk-2026-12-13",
           "dtk-2026-12-13", "hos-2026-12-15")

# Count a Penance channel once, not each tick, buff or triggered heal.
DIRECT = {"53007", "48071", "48068", "48066", "48113", "33206"}
PACK196 = {"201980", "202107", "202216", "202232"}


def compare(run):
    tank = priest = None
    warriors, casters = set(), set()
    start = None
    casts = healed = damage = late = shield = 0
    pos, live, victim = {}, {}, {}
    locked, behind, chasing = [], [], []
    other_bolts = saves = 0
    opening = {}
    sheep = False
    lower = far = 0
    priest_damage = [0, 0]
    target = yaw = None
    with gzip.open(run / "events.tsv.gz", "rt") as events:
        for line in events:
            ms, kind, src, dst, spell, entry, value, detail = line.rstrip("\n").split("\t", 7)
            if detail.startswith("tank_state:"):
                tank, target = src, dst
                if " orientation=" in detail:
                    yaw = float(detail.split(" orientation=")[1].split()[0])
            if detail.startswith("heal_strategies:"):
                priest = src
            if detail.startswith("creature_engage:") and "spawn_id=" in detail:
                if detail.split("spawn_id=")[1].split()[0] in PACK196:
                    opening.setdefault(src, (ms, dst))
            if kind == "spell" and spell == "12826" and opening.get(dst) == (ms, src):
                sheep = True
            if entry in ("36841", "36842") and detail.startswith("creature_engage:") and "spawn_id=0 " in detail:
                y = float(detail.split(" pos=")[1].split(",")[1])
                if 10 < y < 30:
                    lower = lower or int(ms)
                if -55 < y < -40:
                    start = start or int(ms)
                    (warriors if entry == "36841" else casters).add(src)
            if kind == "damage" and dst == priest and entry in ("36841", "36842") and lower:
                if int(ms) - (start or lower) < 27000:
                    priest_damage[int(start is not None)] += int(value)
            if start is None:
                continue
            t = int(ms) - start
            if t >= 27000:
                break
            if src == priest and dst == tank:
                casts += kind == "spell" and spell in DIRECT
                if detail.startswith("heal:"):
                    healed += int(value)
            if kind == "damage" and dst == tank:
                damage += int(value)
                if t >= 18000:
                    late += int(value)
            if kind == "damage" and dst != tank and src in casters and spell == "70277":
                other_bolts += int(value)
            if kind == "spell" and src == tank and spell == "66235":
                saves += 1
            if t >= 18000 and kind == "damage" and src == tank and spell == "48952":
                shield += 1
            if detail.startswith(("pos:", "unit:pos=")):
                pos[src] = tuple(map(float, detail.split()[0].split(":")[-1].split("=")[-1].split(",")))
                if "alive=true" in detail:
                    live[src] = t
                    victim[src] = dst
                elif "alive=false" in detail:
                    live.pop(src, None)
                # Use the latest tank state at each priest sample. Old runs lack tank orientation.
                if src != priest:
                    continue
                active = {g for g, last in live.items() if t - last < 1500}
                far += any(math.dist(pos[priest], pos[g]) > 38.5 for g in casters & active)
                if (target in casters & active and victim[target] == tank and math.dist(pos[tank], pos[target]) > 5
                        and sum(victim[g] == tank and math.dist(pos[tank], pos[g]) <= 5 for g in warriors & active) >= 3):
                    chasing.append(t // 1000)
                if t < 18000 or len(warriors & active) != 4:
                    continue
                x, y, _ = pos[tank]
                offsets = [(pos[w][0] - x, pos[w][1] - y) for w in warriors]
                if yaw is not None and all(u * math.cos(yaw) + v * math.sin(yaw) < 0 for u, v in offsets):
                    behind.append(t // 1000)
                if target not in casters & active or math.dist(pos[priest], pos[target]) <= 38.5:
                    continue
                if all(u * (pos[target][0] - x) + v * (pos[target][1] - y) < 0 for u, v in offsets):
                    locked.append(t // 1000)
    assert tank and priest and len(warriors) == 4 and len(casters) == 2 and t >= 27000, run
    assert lower and len(opening) == 4, run
    first = "sheep" if sheep else "tank" if all(d == tank for _, d in opening.values()) else "other"
    return (start, casts, healed, damage, late, shield, locked, behind if yaw is not None else None,
            f"far={far}", f"priest={priest_damage}", f"196={first}", f"chase={chasing}",
            f"other_bolts={other_bolts}", f"saves={saves}")


if __name__ == "__main__":
    results = {}
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            for path in sorted(Path(arg).glob("realm*/events.tsv.gz")):
                terminal = path.with_name("terminal.tsv")
                if terminal.exists() and terminal.read_text().split("\t")[3] != "kill":
                    print(f"Excluded non-kill {path.parent}", file=sys.stderr)
                    continue
                print(path.parent, *compare(path.parent))
        sys.exit()
    for batch in BATCHES:
        for req in sorted((HERE.parent / f"regress-{batch}").glob("*/realm*/request.json")):
            if "heroic-pos-run-h5g" in req.read_text():
                results[req.parent.relative_to(HERE.parent)] = compare(req.parent)
    assert len(results) == 10, "Expected eight earlier and two HoS event archives"
    assert sum({24, 25, 26}.issubset(row[6]) for row in results.values()) == 2
    for run, row in results.items():
        print(run, *row)
