"""Tribunal adds per creature: first hit (who, when), when it first hit the tank, damage to non-tanks before that.
usage: protectors.py <realm dirs>  (tank = lowest member id of the run, the roster's first slot)"""
import gzip, sys, collections
ENTRIES = {27983: "protector", 27984: "stormcaller", 27985: "custodian"}
tot = collections.Counter(); hist = collections.Counter()
for d in sys.argv[1:]:
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt")]
    members = sorted({int(r[3]) for r in rows if r[1] == "damage" and r[3].isdigit() and 1000 <= int(r[3]) < 1200} |
                     {int(r[2]) for r in rows if r[1] == "state" and r[2].isdigit() and 1000 <= int(r[2]) < 1200})
    tank = members[0]
    adds = {}
    for r in rows:
        if r[1] != "damage" or not r[5].isdigit() or int(r[5]) not in ENTRIES or not r[3].isdigit():
            continue
        src, dst, t, amt = r[2], int(r[3]), int(r[0]) / 1000, int(r[6] or 0)
        a = adds.setdefault(src, dict(kind=ENTRIES[int(r[5])], first=t, first_dst=dst, tank_at=None, nt=0, nt_targeted=0))
        if dst == tank and a["tank_at"] is None:
            a["tank_at"] = t
        if dst != tank and a["tank_at"] is None:
            a["nt"] += amt
    for src, a in adds.items():
        k = a["kind"]
        tot[k, "n"] += 1
        tot[k, "first_nontank"] += a["first_dst"] != tank
        lag = (a["tank_at"] - a["first"]) if a["tank_at"] else None
        tot[k, "nt_dmg"] += a["nt"]
        if a["first_dst"] != tank:
            b = "never" if lag is None else "<1" if lag < 1 else "<3" if lag < 3 else "<6" if lag < 6 else ">=6"
            hist[k, b] += 1
for k in ENTRIES.values():
    n = tot[k, "n"]
    if not n: continue
    print(f"{k}: {n} adds, first hit a non-tank {tot[k,'first_nontank']} ({100*tot[k,'first_nontank']//n}%), "
          f"damage to non-tanks before the tank {tot[k,'nt_dmg']//1000}k; lag to tank when first hit a non-tank: "
          + " ".join(f"{b}={hist[k,b]}" for b in ("<1", "<3", "<6", ">=6", "never")))
