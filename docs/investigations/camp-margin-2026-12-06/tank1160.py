#!/usr/bin/env python3
"""Tank track in the HoL pack 1160 fight: position each second from the first Vanguard engage, Charge (58619) casts,
and when packs 1165/1205/1221 engage. usage: tank1160.py <realm dir>... (events.tsv.gz)"""
import gzip
import math
import re
import sys
from pathlib import Path

PACK = {"126937": "1160", "126938": "1160", "126907": "1165", "126908": "1165", "126927": "1165",
        "126913": "1205", "126944": "1205", "126932": "1221"}
S1165, P1205 = (1060.1, -176.0), (1045.8, -146.4)  # 1165 Sentinel, 1205 Vanguard
for d in sys.argv[1:]:
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(Path(d) / "events.tsv.gz", "rt")]
    eng = [(int(r[0]), r[2], re.search(r"spawn_id=(\d+)", r[7])) for r in rows
           if r[1] == "state" and r[7].startswith("creature_engage")]
    first = [(t, src, m[1]) for t, src, m in eng if m and m[1] in PACK]
    if not first:
        print(d, "no 1160 engage"); continue
    t0 = first[0][0]
    tank = next(r[3] for r in rows if r[1] == "state" and "spawn_id=" + first[0][2] in r[7])
    print(f"== {d} tank={tank}")
    seen = set()
    for t, src, sp in first:
        if sp not in seen:
            seen.add(sp); print(f"  {(t - t0) / 1000:+6.1f} engage {PACK[sp]} {sp}")
    vanguards = {src for t, src, sp in first if PACK[sp] == "1160"}
    for r in rows:
        t = int(r[0])
        if not t0 - 2000 <= t <= t0 + 40000:
            continue
        if r[1] == "state" and r[2] == tank and r[7].startswith("pos:"):
            x, y, _ = map(float, r[7][4:].split(","))
            print(f"  {(t - t0) / 1000:+6.1f} tank {x:7.1f} {y:7.1f}  d1165={math.dist((x, y), S1165):5.1f} "
                  f"d1205={math.dist((x, y), P1205):5.1f}")
        elif r[1] == "state" and r[2] in vanguards and r[7].startswith("unit:") and "casting=58619" in r[7]:
            print(f"  {(t - t0) / 1000:+6.1f} Charge cast by {r[2]}")
