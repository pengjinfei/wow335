#!/usr/bin/env python3
"""Crowd-control gates of a dungeon's runs (fix11): for every gate, each mark dealt (icon, caster, distance) and what
its caster did before the gate opened - did its cast trigger fire, with which results, or which sap steps ran.

usage: gates.py <dungeon key, e.g. uk> <batch dir> [<batch dir> ...] [--all]   (default: timed-out gates only)
"""
import collections, glob, gzip, json, re, sys

key = sys.argv[1]; show_all = "--all" in sys.argv
tot = collections.Counter(); why = collections.Counter()
for batch in [a for a in sys.argv[2:] if not a.startswith("--")]:
    for lane in sorted(glob.glob(batch + "/realm*")):
        if key not in ("all", json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1]):
            continue
        marks = {}; acts = collections.defaultdict(collections.Counter); tot["runs"] += 1; opened = False
        for line in gzip.open(lane + "/Playerbots.txt.gz", "rt", errors="replace"):
            m = re.match(r"trash cc mark: \S+ -> (\w+) on (.+?) \((\d+)\) for (\S+) dist=([\d.]+)", line)
            if m:
                # a mark can outlive a pack whose gate was skipped: keep the order, the gate reports its newest ones
                marks.pop(m.group(4), None); acts.pop(m.group(4), None); opened = False
                marks[m.group(4)] = (m.group(1), m.group(2), float(m.group(5)))
                continue
            m = re.match(r"(\S+) ([TA]):trash cc (polymorph|hex|shackle|sap)(?: - (\w+))?", line)
            if m and m.group(1) in marks:
                acts[m.group(1)][m.group(2) + (":" + m.group(4) if m.group(4) else "")] += 1
                continue
            m = re.match(r"trash cc sap: (\S+) (\w+) on", line)
            if m and m.group(1) in marks:
                acts[m.group(1)]["sap:" + m.group(2)] += 1
                continue
            if "A:trash cc hex - OK" in line:
                tot["hex cast after the gate" if opened else "hex cast before the gate"] += 1
            m = re.search(r"cc gate open: (\w+) icons=(\d) held=(\d) waited=(\d+)ms(?: unreachable=(\d))?", line)
            if not m:
                continue
            opened = True; skipped = int(m.group(5) or 0)   # from fix12 on, icons leaves out what the caster cannot reach
            reason = m.group(1); tot[reason] += 1; tot["wait s " + reason] += int(m.group(4)) // 1000
            tot["held at open"] += int(m.group(3)); tot["unreachable at open"] += skipped
            newest = {}
            for caster, mark in marks.items():
                newest[mark[0]] = (caster, mark)
            dealt = int(m.group(2)) + skipped
            for caster, (icon, name, dist) in list(newest.values())[-dealt:] if dealt else []:
                a = acts[caster]
                if icon == "cross":
                    kind = "sap landed" if a["sap:sap"] else "sap not reached (" + ",".join(
                        k[4:] for k in a if k.startswith("sap:")) + ")"
                elif a["A:OK"]:
                    kind = "cast"
                elif a["T"]:
                    kind = "trigger fired, no cast (" + ",".join(k[2:] for k in a if k.startswith("A:")) + ")"
                else:
                    kind = "trigger never fired"
                band = "<=24" if dist <= 24 else "24-27" if dist <= 27 else ">27"
                why[(reason, icon, kind if icon == "cross" else kind + " dist " + band)] += 1
                if reason == "timeout" or show_all:
                    print(lane[-9:], reason, f"held={m.group(3)}/{m.group(2)}", icon, name, f"dist={dist}", "->", kind,
                          dict(a) if kind != "cast" else "")
            marks = {}; acts.clear()
print(dict(tot))
for k, v in sorted(why.items()):
    print(f"  {v:3} ", *k)
