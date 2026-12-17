import gzip, json, math, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import scan
D = Path("/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16")
for g, bs in scan.GROUPS:
  for batch in bs:
    for rd in sorted((D / batch).glob("realm*")):
        t = rd / "terminal.json"
        if not t.exists() or "pos-run" not in t.read_text(): continue
        spec = scan.roster(rd); tank = next(k for k, s in spec.items() if s == "paladin_prot"); healer = next(k for k, s in spec.items() if s == "priest_disc")
        first = None; dmg = {}; hp = {}; pos = {}; eng = []; heal = {}
        for line in gzip.open(rd / "events.tsv.gz", "rt"):
            r = line.rstrip("\n").split("\t", 7)
            if len(r) < 8: continue
            ms = int(r[0]); s = ms // 1000
            if s > 1000: break
            if r[1] == "state" and r[7].startswith("creature_engage") and r[5] == "36891" and first is None:
                first = ms / 1000; vd = re.search(r"victim_dist=([\d.]+)", r[7]).group(1); vict = spec.get(r[3], r[3])
            if r[1] == "damage" and r[3] == tank and r[2] not in spec: dmg.setdefault(s, {}).setdefault(r[5], 0); dmg[s][r[5]] += int(r[6] or 0)
            if r[1] == "state" and r[2] == tank and r[7].startswith("resource:"): hp[s] = int(re.search(r"hp=(\d+)", r[7]).group(1))
            if r[1] == "state" and r[2] in (tank, healer) and r[7].startswith("pos:"): pos[(s, r[2])] = tuple(float(v) for v in r[7][4:].split(","))
            if r[1] == "state" and r[2] == healer and r[7].startswith("heal:") and r[3] == tank: heal[s] = heal.get(s, 0) + int(r[6] or 0)
        if first is None: print(batch, rd.name, "no drake engage"); continue
        e = int(first); ents = {}; tot = 0
        for s in range(e, e + 40):
            for k, v in dmg.get(s, {}).items(): ents[k] = ents.get(k, 0) + v; tot += v
        lo = min(hp.get(s, 99999) for s in range(e, e + 60))
        d = math.dist(pos[(e, tank)], pos[(e, healer)]) if (e, tank) in pos and (e, healer) in pos else -1
        fh = next((s - e for s in range(e, e + 60) if s in heal), None)
        tp = pos.get((e + 5, tank))
        print(f"{g:8s} {batch}/{rd.name} drake engage {first:.0f}s victim={vict} dist={vd} healer_d={d:.0f} tank@+5s=({tp[0]:.0f},{tp[1]:.0f}) dmg40s={tot} by={ents} tank_min={lo} first_heal=+{fh}s healed40s={sum(heal.get(s,0) for s in range(e,e+40))}")
