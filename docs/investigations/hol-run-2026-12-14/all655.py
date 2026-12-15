import gzip, glob, re, sys, math
S655 = {"126954", "126955"}; S627 = {"126953", "126963", "126964"}; H = (1348.6, -226.0)
for b in sys.argv[1:]:
  for d in sorted(glob.glob(b + "/realm*")):
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt")]
    g2s = {}; t627 = t655 = None; e627 = e655 = None
    for c in rows:
        if c[1] == "state" and "creature_engage:" in c[7]:
            m = re.search(r"spawn_id=(\d+)", c[7]); 
            if not m: continue
            g2s.setdefault(c[2], m[1])
            if m[1] in S627 and t627 is None: t627 = int(c[0]); e627 = c
            if m[1] in S655 and t655 is None: t655 = int(c[0]); e655 = c
    g627 = e627[2]
    pulled = any(c[1] == "spell" and c[2] == "1071" and c[3] == g627 and t627 - 1500 <= int(c[0]) <= t627 + 50 for c in rows)
    vd = float(re.search(r"victim_dist=([0-9.]+)", e627[7])[1])
    # first out_of_combat after t627, before t655
    fend = next((int(c[0]) for c in rows if c[1] == "state" and int(c[0]) > t627 + 2000 and c[7].startswith("team_stage:out_of_combat")), None)
    pos = {}
    for c in rows:
        if int(c[0]) > t655 - 1000: break
        if c[1] == "state" and c[7].startswith("pos:"): pos[c[2]] = tuple(map(float, c[7][4:].split(",")))
    top = [g for g in ("1072", "1073", "1074", "1075") if pos[g][2] > 49]
    tk = pos["1071"]
    gap = (t655 - fend) / 1000 if fend and fend < t655 else None
    print(f"{d:12s} 627:{'pull' if pulled else 'aggro'}@{vd:.0f}yd  fightend->655 {('%.1fs' % gap) if gap is not None else 'DURING'}  tank_z={tk[2]:.0f} tank_h={math.dist(tk[:2], H):.0f} nontanks_on_top={len(top)}  655victim={'T' if e655[3]=='1071' else e655[3]}")
