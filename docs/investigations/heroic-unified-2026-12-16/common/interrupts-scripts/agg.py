"""Aggregate casts.tsv by (scenario, entry, spell). usage: agg.py casts.tsv [--min 8000] [--top 20]"""
import csv, struct, subprocess, sys
from collections import defaultdict
INT = {"1766","57994","2139","63529","8643","10308","32747","1776","1833","51514","12826","118","42950","31661","12355","10890","2094","44572","20066","408","47528","6552","72"}
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
MIN = int(sys.argv[sys.argv.index("--min")+1]) if "--min" in sys.argv else 8000
TOP = int(sys.argv[sys.argv.index("--top")+1]) if "--top" in sys.argv else 20
# spell info
f = open('/Users/nowcoder/IdeaProjects/github/wow335/data/world/dbc/Spell.dbc','rb').read()
_, n, nf, rs, ss = struct.unpack('<4s4I', f[:20]); recs = f[20:20+n*rs]; strs = f[20+n*rs:]
want = {int(r["spell"]) for r in rows}
sp = {}
for i in range(n):
    sid = struct.unpack_from('<I', recs, i*rs)[0]
    if sid in want:
        r = struct.unpack_from('<%dI' % nf, recs, i*rs)
        o = r[136]; name = strs[o:strs.index(b'\0', o)].decode('utf8', 'replace')
        sp[sid] = (name, bool(r[31] & 0x8) and r[214] == 1, r[31], r[214])
ents = sorted({r["entry"] for r in rows if r["entry"].isdigit()})
q = "SELECT t.entry,t.name,t.`rank`,COALESCE(i.MechanicsMask,0),t.ScriptName,t.flags_extra FROM creature_template t LEFT JOIN creature_template h ON h.entry=t.difficulty_entry_1 LEFT JOIN creature_immunities i ON i.ID=COALESCE(NULLIF(h.CreatureImmunitiesId,0),t.CreatureImmunitiesId) WHERE t.entry IN (%s)" % ",".join(ents)
out = subprocess.run(["/opt/homebrew/opt/mysql@8.4/bin/mysql","--defaults-extra-file=/private/tmp/heroic-ro-gBiLXaL7/mysql-ro.cnf","--protocol=TCP","--host=127.0.0.1","--port=3306","acore_world","-N","-B","-e",q],capture_output=True,text=True).stdout
ct = {}
for line in out.splitlines():
    e, name, rank, mim, script, fx = line.split("\t")
    ct[e] = (name, int(rank), int(mim), script, int(fx))
def isboss(e):
    c = ct.get(e)
    return bool(c) and (c[1] == 3 or c[3].startswith("boss_") or bool(c[4] & 0x10000000))
A = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
runs = defaultdict(lambda: defaultdict(set))
for r in rows:
    g = "base" if r["group"] == "base" else "fix"
    k = (r["scenario"].replace("heroic-","").split("-run")[0], r["entry"], r["spell"])
    a = A[k][g]; runs[k][g].add((r["batch"], r["realm"]))
    if r["kind"] == "done":
        a["done"] += 1
        mh = int(r["maxhit"])
        if int(r["nhit"]): a["landed"] += 1
        a["dmg"] += int(r["total"])
        if mh >= MIN:
            a["big"] += 1; a["big_tank"] += int(r["tank"]); a["died"] += int(r["died"])
            if r["minhp"] and float(r["minhp"]) < 25: a["lt25"] += 1
            a["maxhit"] = max(a["maxhit"], mh)
        elif int(r["total"]) >= MIN:
            a["bigsum"] += 1
    else:
        by = set(r["cancel_by"].replace("self:","").split(","))
        if r["cancel_by"].startswith("self"): a["self"] += 1
        elif by & INT: a["intr"] += 1
        else: a["cx_other"] += 1
SORT = sys.argv[sys.argv.index("--sort")+1] if "--sort" in sys.argv else "big"
keys = sorted(A, key=lambda k: -(A[k]["base"][SORT] + A[k]["fix"][SORT]))
print("副本\tentry 怪\t首领\tspell 法术\t可打断(DBC)\t免疫打断\t| 基线: 场 读完 ≥%d(坦) 被断 其它取消 死 <25%% 最大\t| 修复版: 同" % MIN)
def fmt(k, g):
    a = A[k][g]
    return f"{len(runs[k][g])} {a['done']} {a['big']}({a['big_tank']}) {a['intr']} {a['cx_other']+a['self']} {a['died']} {a['lt25']} {a['maxhit']} dmg={a['dmg']//1000}k/{a['dmg']//max(1,len(runs[k][g]))//1000}k"
for k in keys[:TOP]:
    scen, e, s = k
    c = ct.get(e, ("?",0,0,"",0)); si = sp.get(int(s), ("?",None,0,0))
    print(f"{scen.strip()}\t{e} {c[0]}\t{'首领' if isboss(e) else '小怪'}\t{s} {si[0]}\t{'是' if si[1] else '否(%s/%s)'%(hex(si[2]),si[3])}\t{'免疫' if c[2] & (1<<25) else '-'}\t| {fmt(k,'base')}\t| {fmt(k,'fix')}")
# totals
tot = defaultdict(lambda: defaultdict(int))
for k in A:
    scen, e, s = k
    si = sp.get(int(s), ("?",None,0,0)); c = ct.get(e, ("?",0,0,"",0))
    cls = ("boss" if isboss(e) else "trash") + ("/interruptible" if si[1] and not c[2] & (1<<25) else "/not")
    for g in ("base","fix"):
        for m in ("done","big","big_tank","intr","died","lt25"):
            tot[(cls,g)][m] += A[k][g][m]
print()
for k in sorted(tot): print(k, dict(tot[k]))
