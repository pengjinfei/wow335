"""After a pull: is the healer left behind while the ranged dps went back with the tank?
For every tank fight onset with a pull seen in the 10 s before: 6 s after the onset, healer->tank distance and the mean
mage/shaman->tank distance. split = healer more than 15 yd farther than the ranged dps; far = healer over 30 yd."""
import gzip, json, math, re, sys, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import scan
D = Path("/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16")
agg = collections.defaultdict(lambda: [0, 0, 0, 0, 0.0, 0.0])
for g, bs in scan.GROUPS:
  for batch in bs:
    for rd in sorted((D / batch).glob("realm*")):
        t = rd / "terminal.json"
        if not t.exists(): continue
        scen = json.loads(t.read_text()).get("scenario", "?").replace("heroic-", "").split("-run")[0]
        spec = scan.roster(rd)
        tank = next((k for k, s in spec.items() if s == "paladin_prot"), None); healer = next((k for k, s in spec.items() if s == "priest_disc"), None)
        if not tank: continue
        ranged = [k for k, s in spec.items() if s.startswith("mage") or s.startswith("shaman")]
        pos, comb, hit, pulls, alive = {}, {}, set(), set(), {}
        for line in gzip.open(rd / "events.tsv.gz", "rt"):
            r = line.rstrip("\n").split("\t", 7)
            if len(r) < 8: continue
            s = int(r[0]) // 1000
            if r[1] == "damage" and r[3] == tank and r[2] not in spec: hit.add(s)
            elif r[1] == "state" and r[2] in spec:
                x = r[7]
                if x.startswith("pos:"): pos[(s, r[2])] = tuple(float(v) for v in x[4:].split(","))
                elif x.startswith("resource:"):
                    m = scan.RES.search(x)
                    if r[2] == tank: comb[s] = m.group(3) == "true" and m.group(4) == "true"
                    alive[(s, r[2])] = m.group(4) == "true"
                elif x.startswith("tank_actions:") and r[2] == tank and ("Multiplier pull made" in x or "pull start - OK" in x or "pull action - OK" in x): pulls.add(s)
        for s in sorted(comb):
            if not comb[s] or comb.get(s - 1) or not any(x in hit for x in range(s, s + 11)) or not any(x in pulls for x in range(s - 10, s + 4)): continue
            q = s + 6
            if (q, tank) not in pos or (q, healer) not in pos or not alive.get((q, healer)): continue
            dr = [math.dist(pos[(q, k)], pos[(q, tank)]) for k in ranged if (q, k) in pos and alive.get((q, k))]
            if not dr: continue
            dh = math.dist(pos[(q, healer)], pos[(q, tank)]); md = sum(dr) / len(dr)
            a = agg[(g, scen)]; a[0] += 1; a[1] += dh - md > 15; a[2] += dh > 30; a[3] += md > 30; a[4] += dh; a[5] += md
            if "--list" in sys.argv and dh - md > 15: print(g, batch, rd.name, scen, s, f"healer {dh:.0f} ranged {md:.0f}")
print("pull onsets / healer 15+ yd farther than ranged dps / healer >30 yd / ranged >30 yd / mean healer / mean ranged")
for scen in sorted({s for _, s in agg}) + ["total"]:
    line = f"{scen:6s}"
    for g, _ in scan.GROUPS:
        a = [sum(v[i] for (gg, s), v in agg.items() if gg == g and (scen == "total" or s == scen)) for i in range(6)]
        line += f" | {g[:4]} {a[0]:4d} {a[1]:3d} {a[2]:3d} {a[3]:3d} {a[4] / a[0] if a[0] else 0:4.1f} {a[5] / a[0] if a[0] else 0:4.1f}"
    print(line)
