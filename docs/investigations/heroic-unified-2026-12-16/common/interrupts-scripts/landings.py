"""Monster spells with a DBC cast time >= 1500 ms that leave no `spell` row in the event stream (area-targeted casts):
count landings from damage clusters (same source and spell within 1 s). usage: landings.py <data dir> casts.tsv"""
import gzip, json, struct, sys, csv, subprocess
from pathlib import Path
from collections import defaultdict
root = Path(sys.argv[1])
seen = {(r["entry"], r["spell"]) for r in csv.DictReader(open(sys.argv[2]), delimiter="\t") if r["kind"] == "done"}
base = '/Users/nowcoder/IdeaProjects/github/wow335/data/world/dbc/'
f = open(base + 'SpellCastTimes.dbc', 'rb').read(); _, n, nf, rs, ss = struct.unpack('<4s4I', f[:20])
ctime = {struct.unpack_from('<Ii', f, 20 + i * rs)[0]: struct.unpack_from('<Ii', f, 20 + i * rs)[1] for i in range(n)}
f = open(base + 'Spell.dbc', 'rb').read(); _, n, nf, rs, ss = struct.unpack('<4s4I', f[:20]); recs = f[20:20 + n * rs]; strs = f[20 + n * rs:]
sp = {}
for i in range(n):
    r = struct.unpack_from('<%dI' % nf, recs, i * rs); o = r[136]
    sp[str(r[0])] = (strs[o:strs.index(b'\0', o)].decode('utf8', 'replace'), ctime.get(r[28], 0), bool(r[31] & 0x8) and r[214] == 1, r[71:74], r[95:98])
A = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0, set()]))
for lane in sorted(root.glob("*/realm*")):
    ev = lane / "events.tsv.gz"
    if not ev.exists(): continue
    g = "base" if lane.parent.name.startswith("r") else "fix"
    scen = json.load(open(lane / "terminal.json"))["scenario"].replace("heroic-", "").split("-run")[0]
    tank = None; last = {}
    for line in gzip.open(ev, "rt", errors="replace"):
        p = line.rstrip("\n").split("\t", 7)
        if len(p) < 8: continue
        if p[1] == "state":
            if tank is None and p[7].startswith("tank_state:"): tank = p[2]
            continue
        if p[1] != "damage" or p[5] == "0" or p[4] == "0": continue
        s = sp.get(p[4])
        if not s or s[1] < 1500 or (p[5], p[4]) in seen: continue
        t = int(p[0]); k = (scen, p[5], p[4]); a = A[k][g]; a[4].add(lane)
        key = (p[2], p[4])
        if key not in last or t - last[key] > 1000: a[0] += 1
        last[key] = t
        amt = int(p[6]); a[2] += amt
        if amt >= 8000: a[1] += 1; a[3] += p[3] == tank
ents = sorted({k[1] for k in A})
q = "SELECT entry,name,ScriptName FROM creature_template WHERE entry IN (%s)" % ",".join(ents)
out = subprocess.run(["/opt/homebrew/opt/mysql@8.4/bin/mysql","--defaults-extra-file=/private/tmp/heroic-ro-gBiLXaL7/mysql-ro.cnf","--protocol=TCP","--host=127.0.0.1","--port=3306","acore_world","-N","-B","-e",q],capture_output=True,text=True).stdout
nm = {l.split("\t")[0]: l.split("\t")[1:] for l in out.splitlines()}
print("副本 | 怪 | 法术(读条ms) | DBC可打断 | 基线: 场/落地簇/单发≥8000(坦)/总伤害k | 修复版: 同")
for k in sorted(A, key=lambda k: -(A[k]["base"][2] + A[k]["fix"][2]))[:40]:
    s = sp[k[2]]; c = nm.get(k[1], ["?", ""])
    fm = lambda a: f"{len(a[4])}/{a[0]}/{a[1]}({a[3]})/{a[2]//1000}"
    print(f"{k[0]} | {k[1]} {c[0]}{' [首领]' if c[1].startswith('boss_') else ''} | {k[2]} {s[0]} ({s[1]}) | {'是' if s[2] else '否'} | {fm(A[k]['base'])} | {fm(A[k]['fix'])}")
