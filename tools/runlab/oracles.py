#!/usr/bin/env python3
"""Per-batch oracles for full dungeon runs: one table instead of hand counting after every batch.

Ideas from mod-dungeon-clear's lab oracles (src/Lab/DcLabOracles.h, AGPL): only the definitions are borrowed, the code
is our own. Read from the events archive (realmN/events.tsv.gz), no server.

  O2 jump      per pull: first DPS damage minus the tank's first damage on the pull's creatures (negative = a DPS
               opened before the tank), and the share of the pull's damage dealt before the tank's first hit.
  O1 threat    creature-seconds spent attacking someone other than the tank. From unit: rows (victim) where the
               archive has them (mod-raidtest unit sampling, 2026-12-05 on), else from creature melee hits (spell 0).
  O4 idle      per DPS: share of seconds, while the group fights and the tank dealt damage in the last 3 s, in which
               that DPS dealt none in the last 5 s.
  progress     content progress clock: the route cursor's best mark moving 1 yd further, the group entering or leaving
               combat, first and last contact with a creature (the last one stands in for its death), the tank dealing
               damage (a long boss fight). Movement alone is not progress, and neither is a member other than the
               tank fighting on: a priest trading blows with one Azure Magus for 5 min (nexus644-1120/realm4) is a
               stall. shortcut: a tank hitting an unkillable creature forever counts as progress; use creature health
               (unit: rows) when archives have it. A gap of --stall s or more is
               reported as no_progress (with where the route cursor stood).
  pull size    with --route: creatures engaged per fight that pulls a route pack (the "actual" side of a pull estimate).

A run is keyed by batch/realmN, never by run id alone (run ids repeat across realms). Pulls: creatures whose first
contact with a member (damage either way) comes within 3 s of the previous one.

usage: oracles.py [--route R] [--stall S] <batch dir>...
"""
import argparse
import bisect
import collections
import gzip
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import segments  # noqa: E402

PULL_GAP_MS = 3000
TANK_RECENT_MS = 3000
IDLE_WINDOW_MS = 5000
ALONG_STEP = 1.0
STALL_S = 300
LAST_CONTACT_MARGIN_MS = 10000
ALONG = re.compile(r"along=(-?[\d.]+) pos=(\S+)")
ALIVE = re.compile(r"alive=(\w+)")
SPAWN = re.compile(r"spawn_id=(\d+)")


def roles(rows):
    members = {r[2] for r in rows if r[1] == "state" and r[7].startswith("resource:")}
    tank = next((r[2] for r in rows if r[1] == "state" and r[7].startswith("tank_state:")), None)
    healers = {r[2] for r in rows if r[1] == "state" and r[7].startswith("heal_strategies:")}
    return members, tank, healers, members - healers - {tank}


def scan(events_file, stall_s=STALL_S):
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(events_file, "rt")]
    rows = [r + [""] * (8 - len(r)) for r in rows]
    members, tank, healers, dps = roles(rows)
    end = int(rows[-1][0]) if rows else 0

    contact, dealt, melee, spawn = {}, collections.defaultdict(list), collections.defaultdict(set), {}
    unit_victims = collections.defaultdict(set)  # enemy -> {(second, victim)} from unit: rows
    fighting, stage = [], None
    progress, best, cursor = [0], None, []
    own = collections.defaultdict(list)          # member -> damage times
    alive = collections.defaultdict(list)        # member -> [(t, alive)]
    for t_, kind, src, dst, spell, entry, amount, extra in rows:
        t = int(t_)
        if kind == "damage":
            if src in members and dst not in members:
                if dst not in contact or src == tank:
                    contact.setdefault(dst, t)
                    progress.append(t)
                dealt[dst].append((t, src, int(amount or 0)))
                own[src].append(t)
            elif dst in members and src not in members:
                if src not in contact:
                    contact[src] = t
                    progress.append(t)
                if spell == "0":
                    melee[src].add((t // 1000, dst))
        elif kind == "state":
            key, _, rest = extra.partition(":")
            if key == "team_stage":
                s = rest.split()[0]
                if s != stage:
                    fighting.append((t, s == "fighting"))
                    progress.append(t)
                    stage = s
            elif key == "route_progress":
                m = ALONG.search(rest)
                if m:
                    along = float(m[1])
                    cursor.append((t, along, m[2]))
                    if best is None or along >= best + ALONG_STEP:
                        best = along
                        progress.append(t)
            elif key == "resource" and src in members:
                m = ALIVE.search(rest)
                if m:
                    alive[src].append((t, m[1] == "true"))
            elif key == "unit" and src not in members and dst in members and " alive=true combat=true hostile=true" in rest:
                unit_victims[src].add((t // 1000, dst))
            elif key == "creature_engage":
                m = SPAWN.search(rest)
                spawn[src] = (m[1] if m else "0", entry)

    # pulls
    pulls = []
    for enemy, t in sorted(contact.items(), key=lambda kv: kv[1]):
        if pulls and t - pulls[-1]["last"] <= PULL_GAP_MS:
            pulls[-1]["enemies"].append(enemy)
            pulls[-1]["last"] = t
        else:
            pulls.append(dict(t=t, last=t, enemies=[enemy]))
    source = "unit" if unit_victims else "melee"
    victims_of = unit_victims if unit_victims else melee
    for p in pulls:
        hits = sorted(h for e in p["enemies"] for h in dealt[e])
        tank_first = next((t for t, who, _ in hits if who == tank), None)
        dps_first = next((t for t, who, _ in hits if who in dps), None)
        total = sum(a for _, _, a in hits)
        before = sum(a for t, who, a in hits if who in dps and (tank_first is None or t < tank_first))
        p.update(tank_first=tank_first, dps_first=dps_first,
                 lead=None if tank_first is None or dps_first is None else dps_first - tank_first,
                 pre_share=before / total if total else 0.0)
        victims = set()
        for e in p["enemies"]:
            victims |= {(e, s, v) for s, v in victims_of.get(e, ())}
        p["threat_s"] = len({(e, s) for e, s, _ in victims})
        p["nontank_s"] = len({(e, s) for e, s, v in victims if v != tank})

    # O4 idle
    def at(series, t):
        i = bisect.bisect_right(series, (t, True)) - 1
        return series[i][1] if i >= 0 else False

    tank_hits = own.get(tank, [])
    idle = {}
    for m in sorted(dps):
        mine, active, quiet = own.get(m, []), 0, 0
        for t, up in alive[m]:
            if not up or not at(fighting, t):
                continue
            i = bisect.bisect_right(tank_hits, t)
            if not (i and t - tank_hits[i - 1] <= TANK_RECENT_MS):
                continue
            active += 1
            j = bisect.bisect_right(mine, t)
            quiet += not (j and t - mine[j - 1] <= IDLE_WINDOW_MS)
        idle[m] = (active, quiet)

    # progress clock
    # an enemy's last contact stands in for its death (old archives log no creature deaths); one still fighting at
    # the end of the run does not count
    last = collections.defaultdict(int)
    for e, hits in dealt.items():
        last[e] = max((t for t, _, _ in hits), default=0)
    for e, secs in melee.items():
        last[e] = max(last[e], max(s for s, _ in secs) * 1000)
    progress += [t for t in last.values() if end - t > LAST_CONTACT_MARGIN_MS]
    marks = sorted(set(progress)) + [end]
    stalls = []
    for a, b in zip(marks, marks[1:]):
        if b - a >= stall_s * 1000:
            i = bisect.bisect_right(cursor, (a, float("inf"), "")) - 1
            stalls.append((a, b, cursor[i][1] if i >= 0 else None, cursor[i][2] if i >= 0 else ""))
    gap = max((b - a for a, b in zip(marks, marks[1:])), default=0)
    return dict(tank=tank, dps=dps, pulls=pulls, source=source, idle=idle, stalls=stalls, max_gap=gap, end=end,
                spawn=spawn)


def outcome(realm_dir):
    f = Path(realm_dir) / "terminal.tsv"
    if not f.exists():
        return "?", ""
    cols = f.read_text().splitlines()[-1].split("\t")
    return cols[3], cols[6] if len(cols) > 6 else ""


def specs(realm_dir):
    out = {}
    for roster in Path(realm_dir).glob("rosters/*.tsv"):
        kv = dict(line.split("\t", 1) for line in roster.read_text().splitlines() if "\t" in line)
        low = re.search(r"Low: (\d+)", kv.get("guid", ""))
        if low:
            out[low[1]] = kv.get("spec", "")
    return out


def pct(n, d):
    return f"{100 * n / d:.0f}%" if d else "-"


def median_s(values):
    return f"{statistics.median(values) / 1000:+.1f}" if values else "-"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--route", help="label pulls by route item and count creatures per pack pull")
    parser.add_argument("--stall", type=int, default=STALL_S, help="seconds without progress reported (default 300)")
    parser.add_argument("--runs", action="store_true", help="also list every run")
    parser.add_argument("batches", nargs="+")
    args = parser.parse_args()
    by_spawn, by_entry, along = segments.load_route(args.route) if args.route else ({}, {}, {})

    runs, seg, idle_by_spec, stall_rows = [], collections.defaultdict(list), collections.defaultdict(lambda: [0, 0]), []
    pack_sizes = collections.defaultdict(list)
    for batch in args.batches:
        for events in sorted(Path(batch).glob("realm*/events.tsv.gz")):
            run = f"{Path(batch).name}/{events.parent.name}"
            out = scan(events, args.stall)
            result, reason = outcome(events.parent)
            spec = specs(events.parent)
            for m, (active, quiet) in out["idle"].items():
                s = idle_by_spec[spec.get(m, m)]
                s[0] += active
                s[1] += quiet
            for p in out["pulls"]:
                items = sorted({by_spawn.get(out["spawn"].get(e, ("0", ""))[0]) or by_entry.get(out["spawn"].get(e, ("", ""))[1])
                                or "" for e in p["enemies"]} - {""})
                p["label"] = " + ".join(items) if items else "(not on route)"
                seg[p["label"] if args.route else "all"].append(p)
            if args.route:
                for start, stop, items, _ in segments.fights(events, by_spawn, by_entry):
                    n = sum(len(p["enemies"]) for p in out["pulls"] if start - PULL_GAP_MS <= p["t"] <= stop)
                    for item in items:
                        if item.startswith("pack "):
                            pack_sizes[item].append(n)
            for a, b, cur, pos in out["stalls"]:
                stall_rows.append((run, result, a / 1000, (b - a) / 1000, b == out["end"], cur, pos, reason))
            runs.append((run, result, out))

    print(f"runs: {len(runs)} (threat source: {', '.join(sorted({o['source'] for _, _, o in runs}))})\n")
    print("## O2 DPS before tank, O1 creatures on non-tanks (per pull)\n")
    print("| segment | pulls | tank never hit | DPS first | median lead s | p10 lead s | damage before tank | "
          "non-tank creature-s / pull | share of creature-s |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")

    def order(label):
        first = label.split(" + ")[0]
        return (along[first][0] if first in along else 1e9, label)

    for label in sorted(seg, key=order):
        ps = seg[label]
        leads = sorted(p["lead"] for p in ps if p["lead"] is not None)
        p10 = leads[len(leads) // 10] if leads else None
        name = f"{label} {along[label][1]}".strip() if label in along else label
        nontank, threat = sum(p["nontank_s"] for p in ps), sum(p["threat_s"] for p in ps)
        print(f"| {name} | {len(ps)} | {sum(p['tank_first'] is None for p in ps)} | "
              f"{pct(sum(lead < 0 for lead in leads), len(leads))} | {median_s(leads)} | "
              f"{'-' if p10 is None else f'{p10 / 1000:+.1f}'} | "
              f"{100 * statistics.mean(p['pre_share'] for p in ps):.1f}% | {nontank / len(ps):.1f} | {pct(nontank, threat)} |")

    print("\n## O4 DPS idle while the tank is hitting\n")
    print("| spec | seconds | idle |\n|---|---:|---:|")
    for spec, (active, quiet) in sorted(idle_by_spec.items()):
        print(f"| {spec} | {active} | {pct(quiet, active)} |")

    print(f"\n## No progress for {args.stall} s or more\n")
    print("| run | outcome | from s | gap s | until run end | route cursor | tank at | raidtest reason |\n"
          "|---|---|---:|---:|---|---:|---|---|")
    for run, result, a, secs, tail, cur, pos, reason in stall_rows:
        print(f"| {run} | {result} | {a:.0f} | {secs:.0f} | {'yes' if tail else ''} | "
              f"{'' if cur is None else f'{cur:.0f}'} | {pos} | {reason} |")
    flagged = {r for r, *_ in stall_rows}
    by = collections.Counter((result, run in flagged) for run, result, _ in runs)
    print("\n| outcome | runs | flagged |\n|---|---:|---:|")
    for result in sorted({r for r, _ in by}):
        print(f"| {result} | {by[(result, True)] + by[(result, False)]} | {by[(result, True)]} |")

    if pack_sizes:
        print("\n## Creatures engaged per fight that pulls a pack\n")
        print("| along | pack | fights | median | max |\n|---:|---|---:|---:|---:|")
        for key in sorted(pack_sizes, key=order):
            n = pack_sizes[key]
            print(f"| {along[key][0]:.0f} | {key} {along[key][1]} | {len(n)} | {statistics.median(n):g} | {max(n)} |")

    if args.runs:
        print("\n## Runs\n")
        print("| run | outcome | pulls | DPS first | median lead s | max gap s |\n|---|---|---:|---:|---:|---:|")
        for run, result, out in runs:
            leads = [p["lead"] for p in out["pulls"] if p["lead"] is not None]
            print(f"| {run} | {result} | {len(out['pulls'])} | {pct(sum(x < 0 for x in leads), len(leads))} | "
                  f"{median_s(leads)} | {out['max_gap'] / 1000:.0f} |")


if __name__ == "__main__":
    main()
