import gzip, json, math, re, sys
from pathlib import Path
D = Path("/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import scan
for batch in "r1 r2 r3 r4 r5 r6 r7 r8 v1 v2 v3 v4 v5 v6 v7 v8 f1 f2 f3 f4 f5 g1 g2 h1 h2".split():
    for rd in sorted((D / batch).glob("realm*")):
        t = rd / "terminal.json"
        if not t.exists() or "nexus" not in t.read_text():
            continue
        spec = scan.roster(rd)
        tank = next(g for g, s in spec.items() if s == "paladin_prot")
        healer = next(g for g, s in spec.items() if s == "priest_disc")
        pos = {}; eng = None; engd = None; hc = {}; thp = {}; heal = set(); deaths = []
        for line in gzip.open(rd / "events.tsv.gz", "rt"):
            r = line.rstrip("\n").split("\t", 7)
            if len(r) < 8: continue
            s = int(r[0]) // 1000
            if s > 900: break
            if r[1] == "state" and r[7].startswith("creature_engage") and r[5] in ("26798", "26796") and eng is None:
                eng = int(r[0]) / 1000; engd = re.search(r"victim_dist=([\d.]+)", r[7]).group(1); engv = r[3]
            elif r[1] == "state" and r[7].startswith("pos:") and r[2] in spec:
                pos.setdefault(s, {})[r[2]] = tuple(float(v) for v in r[7][4:].split(","))
            elif r[1] == "state" and r[7].startswith("resource:") and r[2] in (healer, tank):
                m = re.search(r"hp=(\d+)/(\d+).*in_combat=(\w+)", r[7])
                if r[2] == healer: hc[s] = m.group(3) == "true"
                else: thp[s] = 100 * int(m.group(1)) / int(m.group(2))
            elif r[1] == "state" and r[7].startswith("heal:") and r[2] == healer: heal.add(s)
            elif r[1] == "death" and r[2] in spec: deaths.append((s, spec[r[2]]))
        if eng is None:
            print(batch, rd.name, "no commander engage"); continue
        e = int(eng)
        d0 = {spec[g][:4]: round(math.dist(pos[e][g], pos[e][tank])) for g in pos[e] if g != tank}
        # seconds until healer within 40 yd of the tank, and first heal after engage
        arrive = next((s - e for s in range(e, e + 200) if s in pos and healer in pos[s] and tank in pos[s] and math.dist(pos[s][healer], pos[s][tank]) <= 40), None)
        fh = next((s - e for s in range(e, e + 200) if s in heal), None)
        still = 0; best = 0; p0 = None
        for s in range(e, e + 120):
            p = pos.get(s, {}).get(healer)
            if p and p0 and math.dist(p, p0) < 1 and hc.get(s): still += 1; best = max(best, still)
            else: still = 0; p0 = p
        lo = min((thp[s] for s in range(e, e + 120) if s in thp), default=0)
        print(f"{batch}/{rd.name} engage={eng:.0f}s victim={'tank' if engv == tank else spec.get(engv, engv)} dist={engd} members_from_tank={d0} healer_within40_after={arrive}s first_heal_after={fh}s longest_still_in_combat={best}s tank_min={lo:.0f}% deaths<+120s={[d for d in deaths if e <= d[0] <= e + 120]}")
