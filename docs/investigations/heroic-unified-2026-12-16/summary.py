"""One row per run and one per dungeon for the unified screening: outcome, deaths, wipes, route skips, boss evades,
low-health episodes. A low-health episode starts when a member's health sample drops under the bar after one at or
above it and ends when it is back above or the member dies: consecutive low samples are one episode, not one each.

usage: summary.py <data dir with r1..r8> [--runs] [--batches GLOB]
"""
import collections
import gzip
import json
from pathlib import Path
import re
import statistics
import sys

ROUTES = Path(__file__).resolve().parents[3] / "azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes"
SKIP = re.compile(r"dungeon-run bot=\S+ skip item=(\d+) along=(\d+) target=(.*?) - ")


def bosses(map_id):
    """Entries on the route's boss lines."""
    out = set()
    for route in ROUTES.glob(f"{map_id}-*.route"):
        for line in route.read_text().splitlines():
            if line.startswith("boss "):
                out |= set(map(int, re.search(r"entry=([\d,]+)", line).group(1).split(",")))
    return out


def scan(lane):
    term = json.loads((lane / "terminal.json").read_text())
    _, _, _, result, ms, deaths, note = term["terminal_row"].split("\t", 6)
    row = dict(batch=lane.parent.name, realm=lane.name, scenario=term["scenario"], run=term["run"], result=result,
               seconds=int(ms) // 1000, deaths=int(deaths), note=note, wipes=0, skips=[], evades=collections.Counter(),
               low40=0, low20=0, dead=[])
    tank, last, under40, under20, boss, damaged = None, {}, set(), set(), None, set()
    for line in gzip.open(lane / "events.tsv.gz", "rt"):
        t, kind, src, dst, _, entry, amount, text = line.rstrip("\n").split("\t", 7)
        if boss is None and text.startswith("resource:"):
            boss = bosses(amount)  # resource rows carry the map id in the value column
        if kind == "death" and src in last:
            row["dead"].append((int(t) // 1000, src))
            under40.discard(src), under20.discard(src)
        elif kind == "damage" and int(entry or 0) == 0 and text == "":
            damaged.add(dst)  # creature guid hit by a member
        elif text.startswith("tank_state:") and tank is None:
            tank = src
        elif text.startswith("creature_evade:") and boss and int(entry) in boss and src in damaged:
            row["evades"][int(entry)] += 1
        elif text.startswith("resource:hp="):
            hp, cap = map(int, text[12:].split()[0].split("/"))
            pct = hp / cap if cap else 1
            last[src] = pct
            for bar, low, key, skip_tank in ((.4, under40, "low40", True), (.2, under20, "low20", False)):
                if hp and pct < bar and not (skip_tank and src == tank):
                    row[key] += src not in low
                    low.add(src)
                elif pct >= bar:
                    low.discard(src)
    # A wipe: all five dead inside 60 s (everyone is never sampled dead at once: the first to die is already running back).
    dead, i = row["dead"], 0
    while i + 5 <= len(dead):
        hit = dead[i + 4][0] - dead[i][0] <= 60 and len({who for _, who in dead[i:i + 5]}) == 5
        row["wipes"] += hit
        i += 5 if hit else 1
    log = lane / "Playerbots.txt.gz"
    if log.exists():
        for line in gzip.open(log, "rt", errors="replace"):
            m = SKIP.search(line)
            if m:
                row["skips"].append(f"{m.group(2)}:{m.group(3)}")
    return row


def main():
    data = Path(sys.argv[1])
    pattern = sys.argv[sys.argv.index("--batches") + 1] if "--batches" in sys.argv else "r[0-9]*"  # fix batches: "f*"
    rows = [scan(lane) for lane in sorted(data.glob(pattern + "/realm*")) if (lane / "archived.json").exists()]
    if "--runs" in sys.argv:
        for r in rows:
            print(r["batch"], r["realm"], r["scenario"], r["run"], r["result"], f"{r['seconds']}s", f"deaths={r['deaths']}",
                  f"wipes={r['wipes']}", f"low40={r['low40']}", f"low20={r['low20']}",
                  "skips=" + ",".join(r["skips"]), "evades=" + ",".join(f"{k}x{v}" for k, v in r["evades"].items()),
                  "dead=" + ",".join(f"{t}s/{who}" for t, who in r["dead"]), sep="\t")
        return
    by = collections.defaultdict(list)
    for r in rows:
        by[r["scenario"]].append(r)
    print("| 场景 | 场次 | 击杀 | 零死亡 | 死亡人次 | 团灭 | 中止/超时 | 跳项 | 首领脱战 | 非坦<40% | 任意<20% | 耗时中位 | 最慢 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    total = collections.Counter()
    for name, rs in sorted(by.items(), key=lambda kv: (-sum(r["deaths"] for r in kv[1]), kv[0])):
        kills = [r for r in rs if r["result"] == "kill"]
        cells = dict(n=len(rs), kill=len(kills), clean=sum(r["result"] == "kill" and not r["deaths"] for r in rs),
                     deaths=sum(r["deaths"] for r in rs), wipes=sum(r["wipes"] for r in rs),
                     other=len(rs) - len(kills), skips=sum(len(r["skips"]) for r in rs),
                     evades=sum(sum(r["evades"].values()) for r in rs), low40=sum(r["low40"] for r in rs),
                     low20=sum(r["low20"] for r in rs))
        total.update(cells)
        secs = [r["seconds"] for r in kills] or [0]
        print(f"| {name} | " + " | ".join(str(v) for v in cells.values()) +
              f" | {statistics.median(secs):.0f} | {max(secs)} |")
    print("| **合计** | " + " | ".join(str(total[k]) for k in ("n", "kill", "clean", "deaths", "wipes", "other", "skips",
                                                             "evades", "low40", "low20")) + " | | |")


if __name__ == "__main__":
    main()
