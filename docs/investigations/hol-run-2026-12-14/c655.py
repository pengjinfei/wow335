"""per case: timeline before pack 655's first engage. usage: c655.py batch/realmN [before_s]"""
import gzip, sys, re, math
d = sys.argv[1]; before = float(sys.argv[2]) if len(sys.argv) > 2 else 30
S655 = {"126954", "126955"}; S627 = {"126953", "126963", "126964"}
H583 = (1348.6, -226.0); N602 = (1349.2, -210.0); T = (1355.0, -201.0)
rows = [l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt")]
tank = None; g2s = {}
for c in rows:
    if c[1] != "state": continue
    if tank is None and c[7].startswith("tank_state:"): tank = c[2]
    m = re.search(r"creature_engage:.*spawn_id=(\d+)", c[7])
    if m: g2s.setdefault(c[2], m[1])
g655 = [g for g, s in g2s.items() if s in S655]; g627 = [g for g, s in g2s.items() if s in S627]
t655 = t627 = None; eng = None
for c in rows:
    if c[1] == "state" and "creature_engage:" in c[7]:
        s = g2s.get(c[2])
        if s in S655 and t655 is None: t655 = int(c[0]); eng = c
        if s in S627 and t627 is None: t627 = int(c[0])
print(d, "tank", tank, "t627", t627 / 1000, "t655", t655 / 1000, "victim", eng[3], eng[7][:120])
# 627 deaths
dead627 = {}
for c in rows:
    if c[1] == "state" and c[2] in g627 and c[7].startswith("unit:") and "alive=false" in c[7] and c[2] not in dead627:
        dead627[c[2]] = int(c[0]) / 1000
print(" 627 died", {g2s[g]: t for g, t in dead627.items()})
pos = {}; along = "?"; stage = "?"; mob = {}; last = -1
names = {"1071": "T", "1072": "P", "1073": "R", "1074": "M", "1075": "S"}
for c in rows:
    t = int(c[0])
    if t < t655 - before * 1000: 
        if c[1]=="state" and c[7].startswith("route_progress:along="): along = c[7].split("=")[1].split()[0]
        continue
    if t > t655 + 3000: break
    if c[1] == "state":
        x = c[7]
        if x.startswith("pos:"): pos[c[2]] = tuple(map(float, x[4:].split(",")))
        elif x.startswith("route_progress:along="): along = x.split("=")[1].split()[0]
        elif x.startswith("team_stage:"): stage = x.split()[0][11:] + x.split()[-1]
        elif x.startswith("unit:pos=") and c[2] in g655: mob[c[2]] = tuple(map(float, x[9:].split()[0].split(","))) + (("C" if "combat=true" in x else ""),)
    elif c[1] == "death": print("  DEATH", t / 1000, c[2], c[7][:100])
    sec = t // 1000
    if sec != last and pos:
        last = sec
        m = mob.get(g655[0]) if g655 else None
        out = []
        for g in ["1071", "1072", "1073", "1074", "1075"]:
            if g not in pos: continue
            p = pos[g]
            dm = f"{math.dist(p[:2], m[:2]):.0f}" if m else "-"
            out.append(f"{names[g]}({p[0]:.0f},{p[1]:.0f},{p[2]:.0f} m{dm} h{math.dist(p[:2], H583):.0f})")
        ms = f"mob({m[0]:.0f},{m[1]:.0f}{m[3]})" if m else "mob?"
        print(f" {sec - t655 // 1000:+4d} al={along} {stage:16s} {ms} " + " ".join(out))
