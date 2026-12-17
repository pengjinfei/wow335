"""Sap in the control chain over the archives: assigned / walked / cast / landed / seen, and the unstealth fallback.
From Playerbots.txt.gz (trash cc lines, per-tick action results) and events.tsv.gz (Sap casts, stealth aura).
usage: sapstats.py  -> table by group"""
import collections, csv, gzip, re, json
from pathlib import Path
D = Path("/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16")
BATCHES = {"base": ["r%d" % i for i in range(1, 9)], "fix": ["f1", "f2", "f3"] + ["v%d" % i for i in range(1, 9)],
           "fix3": ["f4", "f5"], "merged": ["g1", "g2", "h1", "h2"]}
SAP = {"6770", "2070", "11297", "51724"}
tot = collections.defaultdict(collections.Counter)
rows = []
for g, bs in BATCHES.items():
    for b in bs:
        for lane in sorted((D / b).glob("realm*")):
            if not (lane / "Playerbots.txt.gz").exists():
                continue
            c = collections.Counter()
            last_fail = None
            for line in gzip.open(lane / "Playerbots.txt.gz", "rt", errors="replace"):
                if "trash cc" not in line and "unstealth" not in line and "AI Tick" not in line:
                    continue
                if "trash cc mark:" in line and "-> cross on" in line:
                    c["assigned"] += 1
                elif "trash cc sap:" in line:
                    m = re.search(r"trash cc sap: \S+ ([a-z-]+) on", line)
                    if m:
                        c["step:" + m[1]] += 1
                elif "A:trash cc sap - FAILED" in line:
                    last_fail = line.split()[0]
                    c["sap action FAILED"] += 1
                elif "A:unstealth - OK" in line:
                    c["unstealth OK"] += 1
                    if last_fail == line.split()[0]:
                        c["unstealth right after sap FAILED"] += 1
                    last_fail = None
                elif "AI Tick" in line and last_fail == line.split()[0]:
                    last_fail = None
            for line in gzip.open(lane / "events.tsv.gz", "rt"):
                p = line.rstrip("\n").split("\t", 7)
                if len(p) == 8 and p[1] == "spell" and p[4] in SAP:
                    c["sap cast"] += 1
                    if "miss=0" in p[7]:
                        c["sap landed"] += 1
            c["runs"] = 1
            c["runs with assignment"] = int(c["assigned"] > 0)
            tot[g].update(c)
            rows.append((g, b, lane.name, json.loads((lane / "terminal.json").read_text())["scenario"].split("-")[1], dict(c)))
keys = ["runs", "runs with assignment", "assigned", "step:stage", "step:distract", "step:approach", "step:hold", "step:stop",
        "step:no-hidden-way", "step:sap", "sap cast", "sap landed", "sap action FAILED", "unstealth OK",
        "unstealth right after sap FAILED"]
print("| | " + " | ".join(BATCHES) + " | all |\n|---|" + "---:|" * (len(BATCHES) + 1))
for k in keys:
    print(f"| {k} | " + " | ".join(str(tot[g][k]) for g in BATCHES) + f" | {sum(tot[g][k] for g in BATCHES)} |")
with open(Path(__file__).with_name("sap-lanes.tsv"), "w") as f:
    print("group", "batch", "realm", "dungeon", *keys, sep="\t", file=f)
    for g, b, r, d, c in rows:
        print(g, b, r, d, *(c.get(k, 0) for k in keys), sep="\t", file=f)
