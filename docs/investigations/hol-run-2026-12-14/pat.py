"""Per run: first engage of 627 (126953) and the patrol (126954/5), and each Steam Blast of the patrol on a non-tank
with the tank's and the victim's position. Usage: pat.py <batch dir>"""
import gzip, re, sys, glob
for f in sorted(glob.glob(f"{sys.argv[1]}/realm*/events.tsv.gz")):
    spawn, pos, eng, hits = {}, {}, {}, []
    for line in gzip.open(f, "rt", errors="replace"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 8: continue
        t = int(p[0]) / 1000
        m = re.search(r"origin:spawn_id=(\d+)", p[7])
        if m:
            spawn[p[2]] = m.group(1)
            if p[7].startswith("creature_engage") and m.group(1) in ("126953", "126954", "126955"):
                eng.setdefault(m.group(1), (round(t), re.search(r"victim=(\S+)", p[7]).group(1)[-4:]))
        m = re.match(r"pos:([-\d.]+),([-\d.]+)", p[7])
        if m and p[1] == "state": pos[p[2]] = (float(m.group(1)), float(m.group(2)))
        if p[1] == "damage" and p[4] == "59141" and p[3] in ("1072", "1073", "1074", "1075") and spawn.get(p[2]) in ("126954", "126955"):
            hits.append(f"{t:.0f}:{p[3][-1]} tank={pos.get('1071', (0, 0))[0]:.0f},{pos.get('1071', (0, 0))[1]:.0f} v={pos.get(p[3], (0, 0))[0]:.0f},{pos.get(p[3], (0, 0))[1]:.0f}")
    print(f.split("/")[-2], eng, hits[:6], len(hits))
