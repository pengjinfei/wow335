#!/usr/bin/env python3
"""Counters of fix4/fix5 for a set of batches: sap outcomes per assignment, crowd-control gate reasons, route skips,
the no-progress window gaps, run durations.

usage: [SCEN=up,uk] counters.py <data dir> <batch> [<batch> ...]      e.g. counters.py $D q1 q2 x1 x2 p1

A sap assignment runs from a `trash cc mark: … -> cross` line to the next `cc gate open:` / `pull item=` line of that
lane. Its outcome is read from the `trash cc sap: <bot> <step> on …` trace lines and the rogue's action lines between.
"""
import collections, glob, gzip, json, os, re, sys

root, batches = sys.argv[1], sys.argv[2:]
out = collections.Counter(); gate = collections.Counter(); skips = collections.Counter(); misc = collections.Counter()
dur = collections.defaultdict(list); dist = collections.defaultdict(list); deaths = 0; runs = 0
for b in batches:
    for lane in sorted(glob.glob(f"{root}/{b}/realm*")):
        term = json.load(open(lane + "/terminal.json")); scen = term["scenario"].replace("heroic-", "").split("-run")[0]
        if os.environ.get("SCEN") and scen not in os.environ["SCEN"].split(","):
            continue
        runs += 1
        row = term.get("terminal_row", "").split("\t")
        if len(row) > 4 and row[3] == "kill":
            dur[scen].append(int(row[4]) // 1000)
        cur = None

        def close(why):
            global cur
            if not cur:
                return
            if cur["sap"]:
                k = "sap cast"
            elif cur["steps"]:
                k = ("started, a ranged crowd control landed first" if cur["ranged"]
                     else "started, ended at " + cur["steps"][-1])
            elif cur["stealth_fail"]:
                k = "never started: Stealth not ready"
            elif not cur["ran"]:
                k = "never started: the sap action never ran"
            else:
                k = "never started: other"
            out[k] += 1; dist[k].append(cur["d"]); cur = None

        for line in gzip.open(lane + "/Playerbots.txt.gz", "rt", errors="replace"):
            if line.startswith("trash cc mark: "):
                misc["cc marks"] += 1
                if "-> cross" in line:
                    close("mark")
                    m = re.search(r"for (\S+) dist=([\d.]+)", line)
                    cur = dict(rogue=m.group(1), d=float(m.group(2)), steps=[], sap=False, ranged=False, ran=0,
                               stealth_fail=0)
            elif "cc gate open:" in line:
                m = re.search(r"cc gate open: (\w+) icons=(\d+) held=(\d+)", line)
                gate[m.group(1)] += 1
                if m.group(1) == "timeout":
                    gate[f"timeout icons={m.group(2)} held={m.group(3)}"] += 1
                close("gate")
            elif line.startswith("dungeon-run bot="):
                if " pull item=" in line:
                    close("pull")
                elif " skip item=" in line:
                    reason = line.split(" - ", 1)[1].strip() if " - " in line else "?"
                    reason = re.sub(r"\d+ yd", "N yd", reason)
                    name = re.search(r"target=(.+?) - ", line)
                    skips[f"{scen}: {name.group(1) if name else '?'}: {reason}"] += 1
                elif "no-progress window held over" in line:
                    misc["no-progress gaps held"] += 1
            elif cur is not None:
                if line.startswith("trash cc sap: "):
                    st = line.split()[4]; cur["steps"].append(st); cur["sap"] |= st == "sap"
                elif line.startswith(cur["rogue"] + " A:trash cc sap - "):
                    cur["ran"] += 1
                elif "spellid: 1784" in line and "result: 67" in line and cur["rogue"] in line:
                    cur["stealth_fail"] += 1
                elif cur["steps"] and re.search(r" A:trash cc (polymorph|hex|shackle)[a-z ]* - OK", line):
                    cur["ranged"] = True
        close("end")
        deaths += sum(1 for l in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace")
                      if l.split("\t", 3)[1:2] == ["death"] and l.split("\t")[5] == "0")

total = sum(out.values())
print(f"runs {runs}   member deaths {deaths}   crowd-control marks per run {misc['cc marks'] / max(1, runs):.1f}"
      f"   no-progress gaps held {misc['no-progress gaps held']}")
print(f"\nsap assignments {total}")
for k, c in out.most_common():
    d = sorted(dist[k]); print(f"  {c:3d}  {k:46s} median assignment distance {d[len(d) // 2]:.0f} yd")
if total:
    print(f"  cast {out['sap cast']}/{total} = {100 * out['sap cast'] / total:.0f}%")
print("\ncrowd-control gate:", "  ".join(f"{k}={v}" for k, v in sorted(gate.items())))
print("\nskips:"); [print(f"  {c:2d}  {k}") for k, c in skips.most_common()]
print("\nmedian kill time per dungeon (s):",
      "  ".join(f"{k}={sorted(v)[len(v) // 2]}(n={len(v)})" for k, v in sorted(dur.items())))
