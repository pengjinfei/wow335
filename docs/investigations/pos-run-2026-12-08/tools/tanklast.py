"""Tank's last N s: per 5 s window damage in by source entry, heals in, FW attackers count, tank pos. usage: tanklast.py events.tsv.gz death_s [window_s]"""
import gzip, sys, collections
death = float(sys.argv[2]) * 1000; win = float(sys.argv[3] if len(sys.argv) > 3 else 40) * 1000
bins = collections.defaultdict(lambda: {"dmg": collections.Counter(), "heal": 0, "fw": set(), "pos": None, "hp": None, "cast": collections.Counter()})
with gzip.open(sys.argv[1], "rt") as fh:
    for l in fh:
        p = l.rstrip("\n").split("\t")
        if len(p) < 8: continue
        t = int(p[0])
        if t < death - win or t > death + 500: continue
        b = bins[int((t - (death - win)) // 5000)]
        if p[1] == "damage" and p[3] == "1116":
            b["dmg"][p[5]] += int(p[6] or 0)
            if p[5] == "36841": b["fw"].add(p[2])
        elif p[1] == "state" and p[3] == "1116" and p[7].startswith("heal:"):
            b["heal"] += int(p[6] or 0)
        elif p[1] == "state" and p[2] == "1116" and p[7].startswith("pos:"):
            b["pos"] = p[7][4:]
        elif p[1] == "state" and p[2] == "1116" and p[7].startswith("resource:"):
            b["hp"] = p[7].split()[0]
        elif p[1] == "spell" and p[2] == "1116":
            b["cast"][p[4]] += 1
for k in sorted(bins):
    b = bins[k]
    print(f"{(death - win + k*5000)/1000:.0f}s dmg={dict(b['dmg'])} heal={b['heal']} fw={len(b['fw'])} pos={b['pos']} {b['hp']} casts={dict(b['cast'])}")
