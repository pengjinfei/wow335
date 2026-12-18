#!/usr/bin/env python3
"""Skadi gauntlet: who stands on the half Grauf is about to breathe on, and what it costs them.

usage: skadibreath.py <batch dir>... [--list]
A breath = Grauf (26893) gaining 47590 (left half, y > -511) or 47592 (right half, y < -511). Per member and breath:
on the breathed half at the aura sample, at the sample 2 s earlier (Grauf already hovering at that side), casting at
the aura sample, cloud damage (47579/60020) in the next 14 s. Samples are 1 Hz, so times are +-1 s.
"""
import sys, glob, gzip, json, re, collections

SPLIT = -511.0
ROLE = ["tank", "priest", "rogue", "mage", "shaman"]

def scan(lane):
    pos = collections.defaultdict(list); res = collections.defaultdict(list); grauf = []; breaths = []; dmg = []
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8: continue
        t = int(c[0]) / 1000.0; x = c[7]
        if c[1] == "damage":
            if c[4] in ("47579", "60020"): dmg.append((t, c[3], int(c[6])))
        elif x.startswith("pos:"):
            px, py, _ = x[4:].split(","); pos[c[2]].append((t, float(px), float(py)))
        elif x.startswith("resource:"):
            m = re.search(r"casting=(\d+) left_ms=(\d+)", x)
            if m: res[c[2]].append((t, int(m.group(1)), int(m.group(2))))
        elif c[5] == "26893" and x.startswith("unit:pos="):
            px, py, _ = x[9:].split(" ")[0].split(","); grauf.append((t, float(px), float(py)))
        elif x.startswith("aura:on") and c[4] in ("47590", "47592"):
            breaths.append((t, c[4]))
    members = sorted(pos, key=int)[:5]
    out = []
    def at(series, t):
        best = None
        for row in series:
            if row[0] <= t + 0.05: best = row
            else: break
        return best
    for t0, spell in breaths:
        right = spell == "47592"
        hover = [g for g in grauf if t0 - 5.5 <= g[0] < t0 - 0.5 and g[1] > 485 and g[2] > -530]
        for i, m in enumerate(members):
            p0 = at(pos[m], t0); p2 = at(pos[m], t0 - 2.0); r0 = at(res[m], t0)
            if not p0: continue
            wrong = lambda p: p is not None and ((p[2] < SPLIT) if right else (p[2] > SPLIT))
            taken = sum(a for t, d, a in dmg if d == m and t0 - 0.5 <= t <= t0 + 14)
            first = min((t for t, d, a in dmg if d == m and t0 - 0.5 <= t <= t0 + 14), default=None)
            out.append(dict(lane=lane.split("/")[-2] + "/" + lane.split("/")[-1], t=round(t0), side="R" if right else "L",
                            role=ROLE[i] if i < 5 else "?", x=round(p0[1]), y=round(p0[2], 1), wrong0=wrong(p0),
                            wrong2=wrong(p2), casting=bool(r0 and r0[1] and t0 - r0[0] < 1.6), left_ms=r0[2] if r0 else 0,
                            dmg=taken, delay=None if first is None else round(first - t0, 1), hover=len(hover)))
    return out

def main():
    dirs = [a for a in sys.argv[1:] if not a.startswith("--")]; rows = []; runs = 0
    for d in dirs:
        for lane in sorted(glob.glob(d + "/realm*")):
            try:
                if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "up": continue
            except Exception: continue
            r = scan(lane); runs += 1; rows += r
    nb = len({(r["lane"], r["t"]) for r in rows})
    print(f"runs {runs}  breaths {nb}  member-breaths {len(rows)}")
    def line(name, sel):
        s = [r for r in rows if sel(r)]; hit = [r for r in s if r["dmg"] > 0]; big = [r for r in s if r["dmg"] >= 10000]
        tot = sum(r["dmg"] for r in s)
        print(f"{name:46s} n={len(s):5d}  hit={len(hit):4d}  >=10k={len(big):4d}  damage={tot:8d}")
    line("all", lambda r: True)
    line("on the breathed half at the aura", lambda r: r["wrong0"])
    line("  and casting at the aura", lambda r: r["wrong0"] and r["casting"])
    line("  and not casting", lambda r: r["wrong0"] and not r["casting"])
    line("on the breathed half 2 s before the aura", lambda r: r["wrong2"])
    line("on the other half at the aura", lambda r: not r["wrong0"])
    # The trigger calls a bot safe 1 yd past the split; the clouds reach 4.5 yd from their rows (-514.7 / -509.3).
    band = lambda r: not r["wrong0"] and ((-514.7 < r["y"] <= SPLIT - 1) if r["side"] == "L" else (SPLIT + 1 <= r["y"] < -509.3))
    line("  counted safe by the trigger, inside the reach", band)
    for role in ROLE:
        line("  breathed half, " + role, lambda r, role=role: r["wrong0"] and r["role"] == role)
    for lo, hi in ((300, 400), (400, 440), (440, 470), (470, 520)):
        line(f"  breathed half, x {lo}-{hi}", lambda r, lo=lo, hi=hi: r["wrong0"] and lo <= r["x"] < hi)
    d = sorted(r["delay"] for r in rows if r["wrong0"] and r["delay"] is not None)
    if d: print("first hit after the aura sample, breathed half: median %.1f s  p10 %.1f  p90 %.1f" % (d[len(d)//2], d[len(d)//10], d[9*len(d)//10]))
    print("runs with a member taking >=10k in one breath:", len({r["lane"] for r in rows if r["dmg"] >= 10000}), "of", runs)
    if "--list" in sys.argv:
        for r in sorted(rows, key=lambda r: -r["dmg"])[:25]: print(r)

if __name__ == "__main__":
    main()
