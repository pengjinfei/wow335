"""Classify completed interruptible cast bars from who.tsv. usage: who_agg.py who.tsv [--min N] [--by scenario|entry]"""
import csv, struct, subprocess, sys
from collections import defaultdict
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
MIN = int(sys.argv[sys.argv.index("--min")+1]) if "--min" in sys.argv else 0
BY = sys.argv[sys.argv.index("--by")+1] if "--by" in sys.argv else "scenario"
f = open('/Users/nowcoder/IdeaProjects/github/wow335/data/world/dbc/Spell.dbc','rb').read()
_, n, nf, rs, ss = struct.unpack('<4s4I', f[:20]); recs = f[20:20+n*rs]; strs = f[20+n*rs:]
want = {int(r["spell"]) for r in rows}; sp = {}
for i in range(n):
    sid = struct.unpack_from('<I', recs, i*rs)[0]
    if sid in want:
        r = struct.unpack_from('<%dI' % nf, recs, i*rs); o = r[136]
        sp[sid] = (strs[o:strs.index(b'\0', o)].decode('utf8', 'replace'), bool(r[31] & 0x8) and r[214] == 1)
ents = sorted({r["entry"] for r in rows})
q = "SELECT t.entry,t.name,t.`rank`,COALESCE(i.MechanicsMask,0),t.ScriptName,t.flags_extra FROM creature_template t LEFT JOIN creature_template h ON h.entry=t.difficulty_entry_1 LEFT JOIN creature_immunities i ON i.ID=COALESCE(NULLIF(h.CreatureImmunitiesId,0),t.CreatureImmunitiesId) WHERE t.entry IN (%s)" % ",".join(ents)
out = subprocess.run(["/opt/homebrew/opt/mysql@8.4/bin/mysql","--defaults-extra-file=/private/tmp/heroic-ro-gBiLXaL7/mysql-ro.cnf","--protocol=TCP","--host=127.0.0.1","--port=3306","acore_world","-N","-B","-e",q],capture_output=True,text=True).stdout
ct = {}
for line in out.splitlines():
    e, name, rank, mim, script, fx = line.split("\t"); ct[e] = (name, int(rank), int(mim), script, int(fx))
RNG = {"rogue": 8, "shaman": 25, "mage": 30}
def cls(r):
    A = B = C = False
    for c in ("rogue", "shaman"):
        ready = r[c+"_ready"] == "1"; d = float(r[c+"_range"]); inr = 0 <= d <= RNG[c]; on = r[c+"_on"] == "1"
        if ready and inr and on: A = True
        elif ready and inr: B = True
        elif ready: C = True
    return "A 手上就绪没断" if A else "B 非手上·就绪·够得着" if B else "C 就绪但够不着" if C else "D 都在冷却"
T = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0]))  # key -> cls -> [n, dmg, mage_ready_inrange, tank_on]
for r in rows:
    c = ct.get(r["entry"]); s = sp.get(int(r["spell"]))
    if not c or not s or not s[1] or c[2] & (1 << 25): continue
    if int(r["maxhit"]) < MIN: continue
    boss = c[1] == 3 or c[3].startswith("boss_") or bool(c[4] & 0x10000000)
    k = {"scenario": r["scenario"], "entry": f'{r["scenario"]} {r["entry"]} {c[0]} / {r["spell"]} {s[0]}', "all": "all"}[BY]
    for key in ((r["group"], "boss" if boss else "trash", k), (r["group"], "boss" if boss else "trash", "== 合计")):
        a = T[key][cls(r)]
        a[0] += 1; a[1] += int(r["total"])
        a[2] += int(r["mage_ready"] == "1" and 0 <= float(r["mage_range"]) <= 30)
        a[3] += int(r["tank_on"])
names = ["A 手上就绪没断", "B 非手上·就绪·够得着", "C 就绪但够不着", "D 都在冷却"]
print("组\t类\t键\t" + "\t".join(f"{x}: 次/伤害k/法师可断" for x in names) + "\t合计次/伤害k")
for key in sorted(T, key=lambda k: (k[0], k[1], -sum(v[1] for v in T[k].values()))):
    tot = [sum(v[0] for v in T[key].values()), sum(v[1] for v in T[key].values())]
    print("\t".join(key) + "\t" + "\t".join(f"{T[key][x][0]}/{T[key][x][1]//1000}/{T[key][x][2]}" for x in names) + f"\t{tot[0]}/{tot[1]//1000}")
