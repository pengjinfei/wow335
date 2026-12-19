#!/usr/bin/env python3
"""A knockback whose landing point lies far under the floor: the bot is carried through the floor by the knockback's
own spline (motion type 16, effect). usage: knockfall.py <data dir> [batch glob] [--list]
An episode: fall_detect rows with motion_type=16 and a spline end 30 yd or more below where the bot stood, 30 s or
more after the last such row of that bot. Only landings within 1 yd of z 0 (the terrain under a dungeon built of
models): a route's own jumps down a level are effect splines too."""
import glob, gzip, json, re, sys
args = [a for a in sys.argv[1:] if not a.startswith("--")]
runs = episodes = 0
for lane in sorted(glob.glob(f"{args[0]}/{args[1] if len(args) > 1 else '*'}/realm*")):
    try:
        scen = json.load(open(lane + "/terminal.json"))["scenario"]
        f = gzip.open(lane + "/events.tsv.gz", "rt", errors="replace")
    except (OSError, ValueError, KeyError):
        continue
    runs += 1
    last = {}
    for line in f:
        if "fall_detect:" not in line or "motion_type=16" not in line:
            continue
        c = line.rstrip("\n").split("\t")
        m = re.search(r"prev_z=([-\d.]+).*spline_dest=([-\d.]+),([-\d.]+),([-\d.]+)", c[7])
        if not m or float(m.group(4)) > float(m.group(1)) - 30 or abs(float(m.group(4))) > 1:
            continue
        t = int(c[0]) / 1000
        if t - last.get(c[2], -99) >= 30:
            episodes += 1
            if "--list" in sys.argv:
                print(f"{'/'.join(lane.split('/')[-2:])} {scen} {t:.0f} s from z {m.group(1)} to ({m.group(2)},{m.group(3)},{m.group(4)})")
        last[c[2]] = t
print(f"runs={runs} knockbacks through the floor={episodes}")
