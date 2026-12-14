#!/usr/bin/env python3
"""Near misses on non-tanks: which (route segment, creature, spell) bring them low, before any of it kills.

Deaths are rare (one in 8-24 runs per mechanism) and a 16-run closure restarts with every fix, so fixing one death
per batch costs a batch per mechanism. The mechanisms that kill show up long before as damage and low health on
non-tanks: Halls of Lightning 2026-12-14 b1 already had 100+ Steam Blast hits on non-tanks a batch, Vanguard knockbacks
and 122 fears in 24 runs, each found only after it killed someone, four restarts and nine batches. Run this after the
first batch and fix every row that matters in one batch.

For each non-tank: every damage it takes is counted against (along, source entry, spell). A dip is a health sample
under --low (default 40%) after one at or above it, or a death; it is charged to the key that did the most damage to
that member in the --window seconds before. Sorted by dips, then damage.

Control kills without much damage, so harmful auras creatures put on non-tanks get their own table (fear sent a
shaman onto an areatrigger that woke guards on it alone). Knockbacks show in the damage table under their spell (a
Vanguard's Charge 58619 knocked ranged into packs not yet pulled); position samples are 4 s apart, too coarse to see
the push itself.

usage: nearmiss.py <batch dir>... [--low 0.4] [--window 3] [--top 30]
"""
import argparse
import collections
import glob
import gzip
from pathlib import Path


def runs(paths):
    for p in paths:
        found = sorted(glob.glob(str(Path(p) / "realm*")))
        for d in found or [p]:
            if (Path(d) / "events.tsv.gz").exists():
                yield d


auras = collections.Counter()
aura_runs = collections.defaultdict(set)


def scan(path, low, window, table):
    tank, along = None, 0
    hp = {}       # non-tank member -> last health fraction
    members = set()
    recent = collections.defaultdict(collections.deque)  # member -> (t, key, amount)
    for line in gzip.open(Path(path) / "events.tsv.gz", "rt"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8:
            continue
        t, kind, src, dst, spell, entry, text = int(c[0]) / 1000, c[1], c[2], c[3], c[4], c[5], c[7]
        if kind == "state":
            if tank is None and text.startswith("tank_state:"):
                tank = src
            elif text.startswith("route_progress:along="):
                along = int(text.split("=", 1)[1].split()[0])
            elif text.startswith("resource:hp=") and (members.add(src) or src != tank):
                cur, top = text[12:].split()[0].split("/")
                frac = int(cur) / max(int(top), 1)
                if frac < low and hp.get(src, 1.0) >= low and int(cur) > 0:
                    charge(table, path, recent[src], t, window)
                hp[src] = frac
            elif text.startswith("aura:on") and "harmful=true" in text and src in hp and src != tank and dst not in members and dst != "0":
                # one row per application; the caster column is a unit id, its entry is not logged
                auras[(along, spell)] += 1
                aura_runs[(along, spell)].add(path)
        elif kind == "damage" and dst in hp and dst != tank and entry != "0":
            key = (along, entry, spell)
            row = table[key]
            row["hits"] += 1
            row["damage"] += int(c[6] or 0)
            row["runs"].add(path)
            q = recent[dst]
            q.append((t, key, int(c[6] or 0)))
            while q and q[0][0] < t - window:
                q.popleft()
        elif kind == "death" and src in hp and src != tank:
            charge(table, path, recent[src], t, window)


def charge(table, path, queue, t, window):
    by_key = collections.Counter()
    for when, key, amount in queue:
        if when >= t - window:
            by_key[key] += amount
    if by_key:
        key = by_key.most_common(1)[0][0]
        table[key]["dips"] += 1
        table[key]["dip_runs"].add(path)


def new_row():
    return dict(hits=0, damage=0, runs=set(), dips=0, dip_runs=set())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("batches", nargs="+")
    ap.add_argument("--low", type=float, default=0.4)
    ap.add_argument("--window", type=float, default=3.0)
    ap.add_argument("--top", type=int, default=30)
    args = ap.parse_args()
    table = collections.defaultdict(new_row)
    paths = list(runs(args.batches))
    for path in paths:
        scan(path, args.low, args.window, table)
    print(f"runs: {len(paths)}; non-tank dips under {args.low:.0%} charged to the top damage of the {args.window:g} s before")
    print()
    print("| along | entry | spell | hits | damage k | runs hit | dips | runs with dips |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    rows = sorted(table.items(), key=lambda kv: (-kv[1]["dips"], -kv[1]["damage"]))
    for (along, entry, spell), r in rows[:args.top]:
        print(f"| {along} | {entry} | {spell} | {r['hits']} | {r['damage'] // 1000} | {len(r['runs'])} | "
              f"{r['dips']} | {len(r['dip_runs'])} |")


    print()
    print("harmful auras on non-tanks (fear, stun, root, poison):")
    print()
    print("| along | spell | applications | runs |")
    print("|---:|---:|---:|---:|")
    for key in sorted(auras, key=lambda k: (-len(aura_runs[k]), -auras[k]))[:args.top]:
        print(f"| {key[0]} | {key[1]} | {auras[key]} | {len(aura_runs[key])} |")


if __name__ == "__main__":
    main()
