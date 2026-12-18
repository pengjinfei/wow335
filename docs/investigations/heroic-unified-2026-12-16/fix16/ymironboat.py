#!/usr/bin/env python3
"""King Ymiron's walks to a spirit boat (Screams of the Dead stuns the party 8 s): was Bane up, where did each member
stand relative to the stop he walked to, and what Bane damage did they take while stunned.
usage: ymironboat.py <batch dir>... [--list] [--spots]"""
import sys, glob, gzip, json, math, collections, statistics
STOPS = [(404.38, -335.34), (380.81, -335.07), (381.55, -314.36), (404.31, -314.76)]
ROLE = ["tank", "priest", "rogue", "mage", "shaman"]
def d(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
def seg(p, a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]; L = vx * vx + vy * vy
    t = 0 if L == 0 else max(0, min(1, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / L))
    return d(p, (a[0] + t * vx, a[1] + t * vy))
def run(lane):
    tank = None; pos = collections.defaultdict(list); boss = []; scream = []; bane = []; dmg = []
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        if "\tpos:" in line:
            c = line.split("\t"); g = int(c[2])
            if tank is None: tank = g
            if tank <= g <= tank + 4: x, y = c[7][4:].split(",")[:2]; pos[g - tank].append((int(c[0]) / 1000, float(x), float(y)))
        elif "\t26861\t" in line and "unit:pos=" in line:
            c = line.split("\t"); x, y = c[7].split(" ")[0][9:].split(",")[:2]; boss.append((int(c[0]) / 1000, float(x), float(y)))
        elif "\t51750\t" in line and "aura:on" in line:
            c = line.split("\t"); t = int(c[0]) / 1000
            if tank is not None and tank <= int(c[2]) <= tank + 4 and (not scream or t - scream[-1] > 10): scream.append(t)
        elif ("\t59301\t" in line or "\t48294\t" in line) and "aura:on left=" in line:
            c = line.split("\t"); t = int(c[0]) / 1000; left = int(c[7].split("left=")[1].split(" ")[0]) / 1000
            bane.append((t - (5 - left), t + left))
        elif "\tdamage\t" in line and ("\t59302\t" in line or "\t48295\t" in line):
            c = line.split("\t")
            if tank is not None and tank <= int(c[3]) <= tank + 4: dmg.append((int(c[0]) / 1000, int(c[3]) - tank, int(c[6])))
    def at(series, t):
        last = None
        for s in series:
            if s[0] > t + 0.5: break
            last = s
        return last[1:] if last else None
    out = []
    for t in scream:
        b0, b1 = at(boss, t), at(boss, t + 7)
        if not b0 or not b1: continue
        stop = min(STOPS, key=lambda s: d(s, b1))
        if d(stop, b1) > 3: continue
        up = any(a <= t + 0.5 and e > t for a, e in bane)
        for i in range(5):
            p = at(pos[i], t)
            if not p: continue
            out.append(dict(lane=lane, t=t, role=ROLE[i], bane=up, to_stop=d(p, stop), to_path=seg(p, b0, stop), any_stop=min(d(p, s) for s in STOPS),
                            to_boss=d(p, b0), p=p, tank=at(pos[0], t), tank12=at(pos[0], t + 12), n=scream.index(t) + 1, dmg=sum(a for tt, g, a in dmg if g == i and t - 0.5 <= tt <= t + 8)))
    return out
def main():
    rows = []; runs = 0
    for dd in [a for a in sys.argv[1:] if not a.startswith("--")]:
        for lane in sorted(glob.glob(dd + "/realm*")):
            try:
                if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "up": continue
                r = run(lane)
            except Exception: continue
            runs += 1; rows += r
    walks = {(r["lane"], r["t"]) for r in rows}; bw = {(r["lane"], r["t"]) for r in rows if r["bane"]}
    print(f"runs {runs}  walks {len(walks)}  with Bane up at the scream {len(bw)} ({len({l for l, _ in bw})} runs)")
    nt = [r for r in rows if r["role"] != "tank"]
    def line(name, sel):
        g = [r for r in nt if sel(r)]; h = [r for r in g if r["dmg"]]
        print(f"  {name:62s} n={len(g):4d}  hit={len(h):3d}  >=10k={sum(r['dmg'] >= 10000 for r in g):3d}  damage={sum(r['dmg'] for r in g):7d}")
    print("non-tank member-walks:")
    line("all", lambda r: True)
    line("Bane up", lambda r: r["bane"])
    line("Bane up, within 10 yd of the stop he walks to", lambda r: r["bane"] and r["to_stop"] <= 10)
    line("Bane up, within 10 yd of his path only", lambda r: r["bane"] and r["to_stop"] > 10 and r["to_path"] <= 10 and r["to_boss"] > 10)
    line("Bane up, within 10 yd of him at the scream only", lambda r: r["bane"] and r["to_stop"] > 10 and r["to_boss"] <= 10)
    line("Bane up, farther than 10 yd from all of these", lambda r: r["bane"] and r["to_stop"] > 10 and r["to_path"] > 10 and r["to_boss"] > 10)
    line("any walk: within 12 yd of any of the four stops", lambda r: r["any_stop"] <= 12)
    line("any walk: within 12 yd of the stop he walks to", lambda r: r["to_stop"] <= 12)
    for role in ROLE[1:]:
        line(f"within 12 yd of any stop, {role}", lambda r, role=role: r["any_stop"] <= 12 and r["role"] == role)
    print("runs with a non-tank taking >=10k Bane in one walk:", len({r["lane"] for r in nt if r["dmg"] >= 10000}), "of", runs)
    if "--spots" in sys.argv:
        tk = [r["tank"] for r in rows if r["role"] == "tank" and r["tank"]]
        print("tank at the scream: x", [round(v) for v in statistics.quantiles([p[0] for p in tk], n=10)], "y", [round(v) for v in statistics.quantiles([p[1] for p in tk], n=10)])
        for role in ROLE[1:]:
            ps = [r["p"] for r in nt if r["role"] == role]
            print(role, "x", [round(v) for v in statistics.quantiles([p[0] for p in ps], n=10)], "y", [round(v) for v in statistics.quantiles([p[1] for p in ps], n=10)],
                  "to tank median", round(statistics.median(d(r["p"], r["tank"]) for r in nt if r["role"] == role and r["tank"]), 1))
        cnt = collections.Counter((int(r["p"][0] // 6) * 6, int(r["p"][1] // 6) * 6) for r in nt)
        print("non-tank positions, 6 yd cells (x,y lower corner: count):", sorted(cnt.items()))
    if "--design" in sys.argv:
        C = (392.6, -325.0); cast = [r for r in nt if r["role"] != "rogue" and r["bane"]]
        for name, sel in (("casters and healer south of the stops (y <= -340)", lambda r: r["p"][1] <= -340), ("  elsewhere", lambda r: r["p"][1] > -340)):
            g = [r for r in cast if sel(r)]
            print(f"Bane up, {name:52s} n={len(g):4d} hit={sum(bool(r['dmg']) for r in g):3d} >=10k={sum(r['dmg'] >= 10000 for r in g):3d} damage={sum(r['dmg'] for r in g)}")
        tk = [r for r in rows if r["role"] == "tank" and r["tank"] and r["tank12"]]
        for n in (1, 2, 3, 4):
            g = [r for r in tk if r["n"] == n]
            if g: print(f"walk {n}: tank from the centre at the scream median {statistics.median(d(r['tank'], C) for r in g):.0f} yd, within 6 yd {sum(d(r['tank'], C) <= 6 for r in g)}/{len(g)}; "
                        f"tank y median {statistics.median(r['tank'][1] for r in g):.0f}; moved >8 yd in the 12 s after {sum(d(r['tank'], r['tank12']) > 8 for r in g)}/{len(g)}")
        rg = [r for r in nt if r["role"] == "rogue" and r["bane"]]
        for name, sel in (("rogue, tank within 6 yd of the centre", lambda r: r["tank"] and d(r["tank"], C) <= 6), ("rogue, tank elsewhere", lambda r: not (r["tank"] and d(r["tank"], C) <= 6))):
            g = [r for r in rg if sel(r)]
            print(f"Bane up, {name:52s} n={len(g):4d} hit={sum(bool(r['dmg']) for r in g):3d} >=10k={sum(r['dmg'] >= 10000 for r in g):3d} damage={sum(r['dmg'] for r in g)}")
    if "--list" in sys.argv:
        for r in nt:
            if r["dmg"] >= 5000: print(r["lane"].split("heroic-unified-2026-12-16/")[-1], int(r["t"]), r["role"], "bane" if r["bane"] else "-", f"stop {r['to_stop']:.1f} path {r['to_path']:.1f} boss {r['to_boss']:.1f} dmg {r['dmg']}")
main()
