#!/usr/bin/env python3
"""The four packs pulled past a patrol with hold=, from= and clear=: did the patrol come with the pack?
usage: patroljoin.py <routes dir> <batch dir>..."""
import sys, glob, gzip, json, re, collections
PACKS = dict(up=("575-utgarde-pinnacle.route", 1158), dtk=("600-drak-tharon-keep.route", 301),
             hol=("602-halls-of-lightning.route", 1237), gd=("604-gundrak.route", 377))
def main():
    routes = sys.argv[1]; spec = {}
    for k, (f, pack) in PACKS.items():
        line = next(l for l in open(f"{routes}/{f}") if l.startswith(f"pack {pack} "))
        spec[k] = (set(map(int, re.search(r"spawns=([\d,]+)", line).group(1).split(","))), int(re.search(r"clear=(\d+)", line).group(1)))
    out = collections.defaultdict(collections.Counter)
    for d in sys.argv[2:]:
        for lane in sorted(glob.glob(d + "/realm*")):
            try: k = json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1]
            except Exception: continue
            if k not in spec: continue
            spawns, patrol = spec[k]; tp = tq = None
            for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
                if "creature_engage" not in line: continue
                m = re.search(r"spawn_id=(\d+)", line)
                if not m: continue
                s = int(m.group(1)); t = int(line.split("\t", 1)[0]) / 1000
                if s in spawns and tp is None: tp = t
                if s == patrol and tq is None: tq = t
                if tp is not None and tq is not None: break
            if tp is None: shape = "pack never engaged"
            elif tq is None: shape = "patrol never engaged"
            elif tq <= tp: shape = "patrol first"
            elif tq - tp <= 20: shape = "patrol within 20 s of the pack"
            else: shape = "patrol later"
            out[k][shape] += 1
    for k in sorted(out):
        print(k, "pack", PACKS[k][1], "runs", sum(out[k].values()), dict(out[k]))
main()
