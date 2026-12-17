"""The rogue's stealth ending before a fight (the instant spell 58428 is cast; the sapped creature is not counted): how near the nearest idle hostile creature stood, and whether a creature
engaged the rogue within 3 s. A Sap cast in the 3 s before marks "after a landed sap".
usage: unstealth.py -> table by group; rows to unstealth.tsv"""
import bisect, collections, gzip, json, math, re
from pathlib import Path
D = Path("/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16")
BATCHES = {"base": ["r%d" % i for i in range(1, 9)], "fix": ["f1", "f2", "f3"] + ["v%d" % i for i in range(1, 9)],
           "fix3": ["f4", "f5"], "merged": ["g1", "g2", "h1", "h2"]}
SAP = {"6770", "2070", "11297", "51724"}
out = []
for g, bs in BATCHES.items():
    for b in bs:
        for lane in sorted((D / b).glob("realm*")):
            rogue = None
            for f in (lane / "rosters").glob("*.tsv"):
                row = dict(l.rstrip("\n").split("\t", 1) for l in open(f) if "\t" in l)
                if row.get("spec", "").startswith("rogue"):
                    rogue = row["guid"].split("Low: ")[1].strip()
            if not rogue:
                continue
            offs, saps, eng, rpos, stage, dmg, sapped = [], [], [], {}, {}, [], {}
            cre = collections.defaultdict(dict)
            for line in gzip.open(lane / "events.tsv.gz", "rt"):
                p = line.rstrip("\n").split("\t", 7)
                if len(p) < 8:
                    continue
                t = int(p[0]) / 1000
                if p[1] == "state":
                    x = p[7]
                    if x.startswith("pos:") and p[2] == rogue:
                        rpos[int(t)] = tuple(map(float, x[4:].split(",")))
                    elif x.startswith("unit:") and "combat=false" in x and "hostile=true" in x:
                        m = re.match(r"unit:pos=([-\d.]+),([-\d.]+),([-\d.]+)", x)
                        cre[int(t)][p[2]] = (float(m[1]), float(m[2]), float(m[3]))
                    elif x.startswith("team_stage:"):
                        stage[int(t)] = x.startswith("team_stage:fighting")
                    elif x.startswith("creature_engage:") and p[3] == rogue:
                        eng.append(t)
                elif p[1] == "spell" and p[2] == rogue and p[4] in SAP:
                    saps.append(t)
                    sapped[p[3]] = t
                elif p[1] == "spell" and p[2] == rogue and p[4] == "58428":
                    offs.append(t)                 # Overkill's 20 s tail: cast the instant stealth ends
                elif p[1] == "damage" and p[3] == rogue:
                    dmg.append(t)
            for t in offs:
                s = int(t)
                if stage.get(s - 1, False) and stage.get(s - 2, False):
                    continue                       # a fight was on: stealth ended by fighting
                if any(t - 1.5 <= x <= t - 0.05 for x in dmg):
                    continue                       # hit first
                rp = rpos.get(s) or rpos.get(s - 1)
                near = min((math.dist(rp[:2], c[:2]) for k, c in cre.get(s - 1, {}).items()
                            if abs(c[2] - rp[2]) < 8 and not (k in sapped and t - sapped[k] < 60)),
                           default=99.0) if rp else 99.0
                seen = any(t - 0.3 <= x <= t + 3 for x in eng)
                after_sap = any(t - 3 <= x <= t for x in saps)
                out.append((g, f"{b}/{lane.name}", round(t, 1), round(near, 1), int(seen), int(after_sap)))
with open(Path(__file__).with_name("unstealth.tsv"), "w") as f:
    print("group", "lane", "t", "nearest_idle_hostile_yd", "engaged_rogue_within_3s", "after_landed_sap", sep="\t", file=f)
    for r in out:
        print(*r, sep="\t", file=f)
print("| stealth ended out of combat, nearest idle hostile | base | fix | fix3 | merged | all | engaged the rogue within 3 s |\n|---|---:|---:|---:|---:|---:|---:|")
for name, test in (("< 12 yd", lambda n: n < 12), ("12-22 yd", lambda n: 12 <= n < 22), ("22-30 yd", lambda n: 22 <= n < 30), (">= 30 yd or none sampled", lambda n: n >= 30)):
    sub = [r for r in out if test(r[3])]
    print(f"| {name} | " + " | ".join(str(sum(r[0] == g for r in sub)) for g in BATCHES) + f" | {len(sub)} | {sum(r[4] for r in sub)} |")
sub = [r for r in out if r[5]]
print(f"| of all: within 3 s after a landed Sap | " + " | ".join(str(sum(r[0] == g for r in sub)) for g in BATCHES) + f" | {len(sub)} | {sum(r[4] for r in sub)} |")
