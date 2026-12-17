"""Static hold flags against what the archives show: per flagged hold, the chains that opened on a creature of the
offending item while the group was out of combat (first victim tank / non-tank). usage: crossval.py holdcheck.tsv"""
import collections, csv, gzip, sys
from pathlib import Path
here = Path(__file__).parent
DUN = {"574": "uk", "575": "up", "576": "nexus", "578": "oc", "595": "cos", "599": "hos", "600": "dtk", "601": "an",
       "602": "hol", "604": "gd", "608": "vh", "619": "ak", "632": "fos", "650": "toc5", "658": "pos", "668": "hor"}
PRE = ("patrol:held", "patrol:march", "edge:cc", "edge:nocc", "stop", "march", "other")
ch = [r for r in csv.DictReader(gzip.open(here / "clusters.tsv.gz", "rt"), delimiter="\t") if r["cat"] in PRE]
runs = collections.Counter(l["dungeon"] for l in csv.DictReader(open(here / "lanes.tsv"), delimiter="\t"))
flags = [r for r in csv.DictReader(open(sys.argv[1]), delimiter="\t") if r["point"] == "hold"]
best = {}
for r in flags:
    k = (r["route"], r["item"], r["of"])
    if k not in best or float(r["d"]) - float(r["R"]) < float(best[k]["d"]) - float(best[k]["R"]):
        best[k] = r
print("| route | hold of | offender | d / R | walks | runs | opened on non-tank | opened on tank | taken10 | below 40% | died |\n|---|---|---|---|---|---:|---:|---:|---:|---:|---:|")
for (route, item, of), r in sorted(best.items(), key=lambda kv: (kv[0][0], float(kv[0][1].split()[1]))):
    d = DUN[route.split("-")[0]]
    target = item if of == "own" else of
    sub = [c for c in ch if c["dungeon"] == d and (c["item"] == target or (of == "off-route" and c["item"] == "-" and c["entry"] == ""))]
    nt = [c for c in sub if c["on_tank"] == "0"]
    print(f"| {route.split('-')[0]} {d} | {item} | {r['creature']} ({of}) | {r['d']} / {float(r['R']):.0f} {r['verdict']} | "
          f"{'patrol' if r['walks'] == '1' else ''} | {runs[d]} | {len(nt)} | {len(sub) - len(nt)} | "
          f"{sum(int(c['taken10']) for c in nt)} | {sum(int(c['below40']) for c in nt)} | {sum(int(c['died']) for c in nt)} |")
