"""Round 80 counters per run: python3 verify80.py <batch dir>...
walked-off: pulls ended because the patrol walked away (H5-82). skull: marks on an unpulled mob while the tank "fights" (H5-83, want 0).
shorten: approaches the core left whole, now cut (H5-84); no-spot: still ends within 5 yd of the mob; stuck: the same bot+target cut 4+ times."""
import collections, glob, gzip, os, re, sys
from concurrent.futures import ProcessPoolExecutor

def one(d):
    c = collections.Counter(); rep = collections.Counter()
    for l in gzip.open(d + "/Playerbots.txt.gz", "rt", errors="replace"):
        if "walked-off" in l: c["walked-off"] += 1
        elif "cc skull:" in l and "tankCombat=true targetCombat=false" in l: c["skull"] += 1
        elif "reach-shorten " in l:
            c["shorten"] += 1; c["no-spot"] += float(re.search(r"stop=([\d.]+)", l)[1]) < 5
            rep[tuple(re.search(r"bot=(\S+) action=(.*?) target=(.*?) range", l).groups())] += 1
    sc = re.search(r"heroic-(\w+?)5?-run", open(d + "/request.json").read())[1]
    return "/".join(d.split("/")[-2:]), sc, dict(c), [(k, n) for k, n in rep.items() if n >= 4]

if __name__ == "__main__":
    ds = sorted(os.path.dirname(x) for b in sys.argv[1:] for x in glob.glob(b + "/realm*/Playerbots.txt.gz"))
    tot = collections.Counter()
    with ProcessPoolExecutor(8) as ex:
        for n, sc, c, r in ex.map(one, ds):
            tot.update(c); print(n, sc, c, r or "")
    print(len(ds), "runs", dict(tot))
