"""Tables from clusters.tsv. usage: agg.py [clusters.tsv]"""
import collections, csv, gzip, sys
from pathlib import Path
ALL = list(csv.DictReader(gzip.open(Path(__file__).with_name("clusters.tsv.gz"), "rt"), delimiter="\t"))
rows = [r for r in ALL if r["on_tank"] == "0"]
ONT = collections.Counter(r["cat"] for r in ALL if r["on_tank"] == "1")
G = ("base", "fix", "fix3", "merged")
def table(key, rs, top=None):
    c = collections.Counter((key(r), r["group"]) for r in rs)
    tot = collections.Counter(key(r) for r in rs)
    print("key", *G, "all", "creatures", "taken10", "below40", "died", "react_med", "react_p90", "same_cat_on_tank", sep="\t")
    for k, n in tot.most_common(top):
        sub = [r for r in rs if key(r) == k]
        re = sorted(float(r["react_any"]) for r in sub if float(r["react_any"]) >= 0)
        print(k, *(c[(k, g)] for g in G), n, sum(int(r["n_nontank"]) for r in sub), sum(int(r["taken10"]) for r in sub),
              sum(int(r["below40"]) for r in sub), sum(int(r["died"]) for r in sub), re[len(re) // 2] if re else "-", re[int(len(re) * 0.9)] if re else "-", ONT[k], sep="\t")
if __name__ == "__main__":
    table(lambda r: r["cat"], rows)
