#!/usr/bin/env python3
"""The leader's fight starts while the group is still held at a hold point (read-only, bot log order).

"A:dungeon run release group - OK" on the leader is the combat engine letting the held group go: the fight began with
members still told to stay. If the leader's latest route line before it is "pull item=N", the route pulled (an item
with stay=1 keeps the group at the hold through the pull): kind "pull". Otherwise nothing was pulled - something
reached the leader while it walked or waited: kind "unpulled", with the route line it was on.

usage: unpulled.py <data dir> [--batches ...] [--list]
"""
import argparse, collections, gzip, json, re
from pathlib import Path
import scan

ap = argparse.ArgumentParser()
ap.add_argument("data"); ap.add_argument("--batches", nargs="*"); ap.add_argument("--list", action="store_true")
args = ap.parse_args()
count, runs = collections.Counter(), collections.Counter()
ROUTE = re.compile(r"^dungeon-run bot=(\S+) (.*)")
for group, batches in scan.GROUPS:
    for batch in batches:
        if args.batches and batch not in args.batches:
            continue
        for rd in sorted((Path(args.data) / batch).glob("realm*")):
            term, log = rd / "terminal.json", rd / "Playerbots.txt.gz"
            if not term.exists() or not log.exists():
                continue
            scen = json.loads(term.read_text()).get("scenario", "?").replace("heroic-", "").split("-run")[0]
            runs[(group, scen)] += 1
            leader, last, release = None, "", None
            for line in gzip.open(log, "rt", errors="replace"):
                m = ROUTE.match(line)
                if m:
                    leader = leader or m.group(1)
                    if m.group(1) == leader:
                        last = m.group(2).strip()
                        release = release or f"{leader} A:dungeon run release group - OK"
                elif release and line.startswith(release):
                    pulled = last.startswith("pull item=")
                    item = re.search(r"item=(\d+)", last)
                    what = re.sub(r"[0-9.]+", "N", last.split(" item=")[0])[:40]
                    count[(group, scen, "pull" if pulled else "unpulled")] += 1
                    if not pulled:
                        count[(group, scen, "ctx:" + what)] += 1
                        if args.list:
                            print(f"{group:8s} {batch}/{rd.name} {scen:6s} unpulled after: {last[:150]}")
print("\nper dungeon: runs | fights that began with the group held: after a pull / with no pull")
for scen in sorted({s for _, s in runs}) + ["total"]:
    line = f"{scen:7s}"
    for group, _ in scan.GROUPS:
        f = lambda kind: sum(v for (g, s, k), v in count.items() if g == group and k == kind and (scen == "total" or s == scen))
        n = sum(v for (g, s), v in runs.items() if g == group and (scen == "total" or s == scen))
        line += f" | {group[:4]} n={n:2d} {f('pull'):3d} {f('unpulled'):3d}"
    print(line)
ctx = collections.Counter()
for (g, s, k), v in count.items():
    if k.startswith("ctx:"):
        ctx[k[4:]] += v
print("\nwhat the leader was doing when it was reached with no pull:", dict(ctx.most_common()))
