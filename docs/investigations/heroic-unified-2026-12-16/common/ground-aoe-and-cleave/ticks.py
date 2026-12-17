"""Tick-level view of members hit inside hostile DynamicObject circles: distance to the centre, whether the member
moved in the second before, was casting, was flagged in combat.  usage: ticks.py <data root> <out.tsv>"""
import collections, gzip, json, math, sys
from pathlib import Path
import dbc
S = dbc.spells()

def kv(text):
    return dict(p.split("=", 1) for p in text.split(" ") if "=" in p)

def scan(lane, batch, out):
    scen = json.loads((lane / "terminal.json").read_text()).get("scenario", "?").replace("heroic-", "").replace("-run-h5g", "").replace("-run-h219", "")
    grp = "base" if batch[0] == "r" else ("f1" if batch == "f1" else "fix")
    rows, members, tank = [], set(), None
    for line in gzip.open(lane / "events.tsv.gz", "rt"):
        p = line.rstrip("\n").split("\t", 7)
        if len(p) < 8: continue
        if p[7].startswith("resource:"): members.add(p[2])
        elif p[7].startswith("tank_state:") and tank is None: tank = p[2]
        if p[7].startswith(("resource:", "pos:", "aoe:")) or p[1] in ("damage", "death"):
            rows.append((int(p[0]) / 1000,) + tuple(p[1:]))
    inst, spells = {}, set()
    for t, kind, src, dst, spell, entry, amount, text in rows:
        if text.startswith("aoe:") and src not in members:
            d = kv(text[4:]); x, y, z = map(float, d["pos"].split(","))
            v = inst.setdefault((src, spell, d["id"]), dict(t0=t, x=x, y=y, z=z, r=float(d["r"])))
            v["t1"] = t; spells.add(spell)
    hist = collections.defaultdict(list); res = {}
    seq = collections.Counter()
    for t, kind, src, dst, spell, entry, amount, text in rows:
        if text.startswith("pos:"):
            hist[src].append((t,) + tuple(map(float, text[4:].split(","))))
        elif text.startswith("resource:"):
            res[src] = kv(text[9:])
        elif kind == "damage" and dst in members and spell in spells and entry not in ("", "0") and int(amount or 0) > 0 and hist[dst]:
            h = hist[dst]; cur = h[-1]
            prev = next((x for x in reversed(h) if x[0] <= cur[0] - 0.9), cur)
            best = None
            for k, v in inst.items():
                if k[1] == spell and v["t0"] - 1.6 <= t <= v["t1"] + 1.6:
                    dd = math.dist(cur[1:], (v["x"], v["y"], v["z"]))
                    if best is None or dd < best[0]: best = (dd, k, v)
            if not best: continue
            seq[(dst, best[1])] += 1
            r = res.get(dst, {})
            out.append((grp, batch, lane.name, scen, f"{t:.1f}", entry, spell, S[int(spell)]["name"], f"{best[2]['r']:.1f}", dst,
                        "tank" if dst == tank else "nontank", str(seq[(dst, best[1])]), amount, f"{best[0]:.1f}",
                        f"{math.dist(cur[1:], prev[1:]):.1f}", r.get("casting", "?"), r.get("in_combat", "?"), f"{t - best[2]['t0']:.1f}"))

out = []
root = Path(sys.argv[1])
for b in sorted(p for p in root.iterdir() if p.is_dir() and p.name[0] in "rfv" and p.name[1:].isdigit()):
    for lane in sorted(b.glob("realm*")):
        scan(lane, b.name, out)
Path(sys.argv[2]).write_text("group\tbatch\trealm\tscen\tt\tentry\tspell\tname\tr\twho\trole\tseq\tamount\tdist\tmoved1s\tcasting\tin_combat\tage\n" + "\n".join("\t".join(r) for r in out) + "\n")
